"""Próby recenzenta: uruchamiać wyłącznie na odtworzonej kopii RKD w /private/tmp."""
import ast
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from decimal import Decimal
from fractions import Fraction
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(sys.argv.pop(1)).resolve()
assert str(ROOT).startswith('/private/tmp/'), ROOT
sys.path.insert(0, str(ROOT / 'src'))
from rkd.application import geometry_report as app
from rkd.adapters.production import geometry_csv as writer
from rkd.adapters.inputs.geometry_json import parse_geometry_input
from rkd.core.construction import calculate_geometry

CONTRACT = subprocess.check_output(['git', '-C', '/Users/michal/PycharmProjects/iso-template-agent', 'show',
 '16ec55e643b784c43407ec7ea0b854535b218734:reference/process-modeling/rkd-geometry-contract.md']).decode()
EXPECTED = []
for line in CONTRACT.splitlines():
 if line.startswith('| ') and len(line.split('|')) == 9:
  fields = [s.strip() for s in line.split('|')[1:-1]]
  if fields[4].isdigit() and fields[5] in ('length','from_bottom','from_front'):
   EXPECTED.append(fields)
assert len(EXPECTED) == 13
RAW = (ROOT / 'examples/geometry-001.json').read_bytes()

def arithmetic(text):
 def node(n):
  if isinstance(n, ast.Constant): return Fraction(str(n.value))
  if isinstance(n, ast.BinOp):
   a,b=node(n.left),node(n.right)
   if isinstance(n.op,ast.Add):return a+b
   if isinstance(n.op,ast.Sub):return a-b
   if isinstance(n.op,ast.Mult):return a*b
  raise AssertionError(ast.dump(n))
 return node(ast.parse(text,mode='eval').body)

class ReviewTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(prefix='rkd-review-case-',dir='/private/tmp');self.addCleanup(self.tmp.cleanup)
  self.path=Path(self.tmp.name);self.source=self.path/'input.json';self.source.write_bytes(RAW)
 def cli(self, target, raw=RAW):
  self.source.write_bytes(raw)
  cmd=[sys.executable,'-B','-m','rkd','geometry-report','--input',str(self.source),'--output',str(target)]
  result=subprocess.run(cmd,cwd=ROOT,env=dict(os.environ,PYTHONPATH=str(ROOT/'src')),capture_output=True,text=True)
  self.assertEqual(self.source.read_bytes(),raw)
  return result
 def invoke(self, target):
  out,err=io.StringIO(),io.StringIO()
  status=app.main(['geometry-report','--input',str(self.source),'--output',str(target)],stdout=out,stderr=err)
  return status,out.getvalue(),err.getvalue()
 def test_01_complete_csv_against_pinned_contract(self):
  target=self.path/'report.csv'; r=self.cli(target);self.assertEqual(r.returncode,0,r.stderr)
  data=target.read_bytes();self.assertNotIn(b'\r',data);self.assertFalse(data.startswith(b'\xef\xbb\xbf'))
  rows=list(csv.DictReader(io.StringIO(data.decode())))
  self.assertEqual(len(rows),13)
  for row,expected in zip(rows,EXPECTED):
   q,label,kind,formula,value,basis,dec=expected
   self.assertEqual([row[k] for k in ('quantity_id','label','kind','value','basis','source_decisions')],[q,label,kind,value,basis,dec])
   self.assertEqual((row['case_id'],row['scope'],row['unit']),('001','geometry_only_not_for_production','mm'))
   if kind=='calculated':self.assertEqual(arithmetic(row['expression']),Fraction(value))
   else:self.assertEqual(row['expression'],'input:'+q)
  self.assertIn('input_sha256='+hashlib.sha256(RAW).hexdigest(),r.stdout)
  self.assertIn('output_sha256='+hashlib.sha256(data).hexdigest(),r.stdout)
  self.assertIn('Raport geometrii 001. Wynik częściowy — nie do produkcji',r.stdout)
  recorded=Path('/Users/michal/PycharmProjects/rkd/evidence/geometry-001/report-001.csv').read_bytes()
  self.assertEqual(data,recorded)
 def test_02_equivalent_decimal_forms(self):
  baseline=None
  variants=[b'6E+2',b'600.'+b'0'*70,b'0.6e3',b'60000e-2']
  for i,value in enumerate(variants):
   with self.subTest(value=value):
    raw=RAW.replace(b'"cabinet_width": 600',b'"cabinet_width": '+value)
    target=self.path/f'report-{i}.csv';r=self.cli(target,raw)
    self.assertEqual(r.returncode,0,r.stderr); data=target.read_bytes()
    if baseline is None:baseline=data
    self.assertEqual(data,baseline)
    self.assertIn(hashlib.sha256(raw).hexdigest(),r.stdout)
    self.assertIn(hashlib.sha256(data).hexdigest(),r.stdout)
 def test_03_decimal_differences_rejected_without_rounding(self):
  for value in [b'600.'+b'0'*69+b'1',b'599.'+b'9'*70,b'6.00000000000000000000000000001e2',b'1e-1000000']:
   with self.subTest(value=value):
    r=self.cli(self.path/'out.csv',RAW.replace(b'"cabinet_width": 600',b'"cabinet_width": '+value))
    self.assertEqual(r.returncode,2,r.stderr);self.assertTrue(r.stderr.startswith('unsupported_case: $.dimensions.cabinet_width:'));self.assertFalse((self.path/'out.csv').exists())
 def test_04_error_precedence(self):
  cases=[('cm',None,'invalid_type: $.dimensions.cabinet_width:'),('cm',-1,'unsupported_case: $.unit:'),('mm',-1,'invalid_value: $.dimensions.cabinet_width:')]
  for unit,value,expected in cases:
   data=json.loads(RAW);data['unit']=unit;data['dimensions']['cabinet_width']=value
   r=self.cli(self.path/'out.csv',json.dumps(data).encode());self.assertEqual(r.returncode,2,r.stderr);self.assertTrue(r.stderr.startswith(expected));self.assertEqual(r.stdout,'')
  r=self.cli(self.path/'out.csv',b'{"dimensions": [{"x":1,"x":2}],}')
  self.assertEqual(r.returncode,2);self.assertTrue(r.stderr.startswith('invalid_json:'))
 def test_05_symlinks_and_hardlink(self):
  missing=self.path/'missing';existing=self.path/'existing';existing.write_bytes(b'foreign')
  for i,source in enumerate((missing,existing,self.source)):
   target=self.path/f'symlink-{i}';target.symlink_to(source)
   r=self.cli(target);self.assertEqual(r.returncode,3,r.stderr);self.assertTrue(r.stderr.startswith('output_exists:'));self.assertTrue(target.is_symlink())
  target=self.path/'hardlink';os.link(self.source,target);r=self.cli(target)
  self.assertEqual(r.returncode,3);self.assertTrue(r.stderr.startswith('output_exists:'));self.assertEqual(target.read_bytes(),RAW)
  self.assertEqual(existing.read_bytes(),b'foreign');self.assertFalse(missing.exists())
 def test_06_two_processes_one_target(self):
  target=self.path/'race.csv'
  cmd=[sys.executable,'-B','-m','rkd','geometry-report','--input',str(self.source),'--output',str(target)]
  processes=[subprocess.Popen(cmd,cwd=ROOT,env=dict(os.environ,PYTHONPATH=str(ROOT/'src')),stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True) for _ in range(2)]
  results=[(p,*p.communicate(timeout=10)) for p in processes]
  self.assertEqual(sorted(p.returncode for p,_,_ in results),[0,3])
  for p,out,err in results:
   if p.returncode==3:self.assertTrue(err.startswith('output_exists:'));self.assertEqual(out,'')
   else:self.assertIn(hashlib.sha256(target.read_bytes()).hexdigest(),out)
  self.assertEqual(target.read_bytes(),Path('/Users/michal/PycharmProjects/rkd/evidence/geometry-001/report-001.csv').read_bytes())
  self.assertEqual({p.name for p in self.path.iterdir()},{'input.json','race.csv'})
 def test_07_write_fsync_link_failures(self):
  def partial(stream,payload):stream.write(payload[:31]);raise OSError('review partial failure')
  for name,owner,method,effect in [('partial',writer,'_write_payload',partial),('fsync',writer.os,'fsync',OSError('review fsync failure')),('link',writer.os,'link',OSError('review link failure'))]:
   with self.subTest(failure=name):
    target=self.path/(name+'.csv')
    with patch.object(owner,method,side_effect=effect):status,out,err=self.invoke(target)
    self.assertEqual(status,3,err);self.assertTrue(err.startswith('output_io:'));self.assertEqual(out,'');self.assertFalse(target.exists())
    self.assertEqual({p.name for p in self.path.iterdir()},{'input.json'})
 def test_08_additional_synthetic_dimensions(self):
  nominal=parse_geometry_input(RAW); base={r[0]:Decimal(r[4]) for r in EXPECTED}
  changes=[('panel_thickness','19',{'internal_width':562,'back_width':578,'back_bottom':10,'back_height':988}),
   ('back_thickness','2.5',{'back_thickness':Decimal('2.5'),'back_rear':Decimal('302.5'),'back_rear_clearance':Decimal('1.5')}),
   ('cabinet_depth','321',{'back_front':301,'back_rear':304,'groove_front':301,'groove_rear':305,'top_back_gap':2}),
   ('groove_width','5',{'groove_rear':305,'back_rear_clearance':2}),
   ('back_top_clearance','3',{'back_top':997,'back_height':988})]
  for field,value,changed in changes:
   with self.subTest(field=field):
    expected=base|changed;rows=calculate_geometry(replace(nominal,**{field:Decimal(value)}))
    self.assertEqual({r.quantity_id:r.value for r in rows},expected)
    for row in rows:
     if row.kind=='calculated':self.assertEqual(arithmetic(row.expression),Fraction(row.value))

if __name__=='__main__':unittest.main(verbosity=2)
