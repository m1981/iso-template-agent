# Odrębny przegląd raportu geometrii RKD 001

2026-11-09. **Wynik: PASS w zakresie technicznym przypiętej wersji; brak wykrytych blokerów.** Można przekazać tę wersję do T12. G06 nie jest zamknięte: rzeczywisty odczyt i jawny odbiór użyteczności pozostają wyłącznie decyzją Michała.

[M] Odtworzono 23/23 metody testów raportu, 19/19 testów strażnika, 5/5 wymaganych mutacji i CLI. Osiem własnych grup prób recenzenta zakończyło się PASS. Wynik CSV jest bajtowo identyczny z dostawą. Ocena nie wynika wyłącznie z liczby zielonych testów: obejmuje odczyt DEC-54–62, przypiętego kontraktu, całego kodu raportu, testów i mechanizmu mutacji oraz własne kontrprzykłady zapisane przed czytaniem kodu.

## Przedmiot i granice

- Podstawa wykonania: decyzja uruchomienia pilota z 2026-11-08 w [rejestrze](../../../project/decisions.md#decyzja-uruchomienia-pilota-rkd--2026-11-08). Przegląd nie rozszerza mandatu.
- Kontrakt v0.2: commit `16ec55e643b784c43407ec7ea0b854535b218734`, SHA-256 `153f3ef80c35d8a449a1a9d3d93af3b00f8466a54f9321ddb9fb8e892704cdfc`.
- Baza RKD: `b1907e05beff06b0bc26ccd9f9c87f572eeb3058`.
- `source-version.txt`: SHA-256 `63e86b9dac09532fd4d70ffeae5acef0c64b19baf56fcd583956b0aa2675d196`.
- `implementation.patch`: SHA-256 `27cac2b64e88d9981164405bbcd9b4ff1cfa93ba9aa35acf69c1e24690886e13`.
- Wymagania RKD: SHA-256 `50b0a82ae59993939017e888452a2ddf6599de0ae87eb132c875980734efee8e`, zgodne z podstawą kontraktu.
- [M] 42/42 wpisy SHA-256 manifestu zgadzały się z plikami dostawy. `git archive` bazowego commita i patch odtworzyły 11/11 plików kodu/testów/danych/narzędzia bajtowo identycznie. [Dowód](identity-and-reconstruction.txt), [porównanie patcha](tdd-and-patch-check.txt).

Wszystkie uruchomienia produktu i testów wykonano na kopii `/private/tmp/rkd-geometry-review-20261109`, Python 3.14.6, macOS. Testy strażnika tworzyły własne jednorazowe repozytoria. Nie zmieniano plików RKD ani jego indeksu, DEC, wzorców ani planów. Zapis recenzji znajduje się wyłącznie w niniejszym katalogu; nie wykonano commita ani pushu.

Recenzent pracował w osobnym zadaniu, z tymi samymi źródłami i narzędziami. Osobna sesja nie gwarantuje niezależności rozumowania. Przygotowanie własnych prób przed kodem ogranicza powtarzanie założeń autora, lecz go nie wyklucza.

## Ustalenia i kontrprzykłady

Brak ustaleń wymagających poprawki przed T12. Poniższe wyniki opisują konkretną podstawę pozytywnej oceny, a nie zapewnienie o braku wszystkich możliwych usterek. `[M]` oznacza obserwację/sprawdzenie; `[I]` — interpretację granicy dowodu.

| Ustalenie | Plik i wiersze przypiętej wersji | Kontrprzykład / sprawdzenie | Skutek | Minimalna poprawka / rozstrzygnięcie |
| --- | --- | --- | --- | --- |
| [M] Wzory i bazy zachowują DEC-54–62 | `src/rkd/core/construction.py:7–42`; `RKD-wymagania.md:63–71` | Niezależne porównanie wszystkich 13 wierszy z tabelą przypiętego kontraktu; gb=8 oddziela osadzenie dolne od bocznego, cs=2 oddziela luz boczny od górnego; dodatkowo t=19, b=2.5, D=321, g=5, ct=3 | Właściwe wyniki i niezmienniki; 299 pozostaje wartością zadaną, 1 wynikiem 320−20−299. Położenie od przodu i od spodu nie jest mylone z długością | Brak poprawki — odpuszczam, bo próby i odczyt nie wykazały rozbieżności |
| [M] Kwalifikacja nie traci cyfr przed porównaniem | `src/rkd/adapters/inputs/geometry_json.py:49–83`; `src/rkd/core/model.py:33–36` | 600 z 70 zerami po kropce oraz 6E+2/0.6e3/60000e-2 dają identyczny CSV. Liczba większa od 600 o 10^-70 i liczba mniejsza o 10^-70 są odrzucane; także 1e-1000000 | Decimal powstaje bez float; równość dotyczy wartości, nie zapisu; unsupported_case występuje przed obliczeniami i zapisem | Brak poprawki — odpuszczam, z potwierdzonym zakresem przypadku 001 |
| [M] Walidacja respektuje grupy pierwszeństwa | `src/rkd/adapters/inputs/geometry_json.py:49–82`; `src/rkd/application/geometry_report.py:15–49` | Zła jednostka i null wymiaru → invalid_type; zła jednostka i ujemny wymiar → unsupported_case jednostki; uszkodzona składnia z duplikatem → invalid_json; T13 brak argumentu/nieznana opcja przy nieistniejącym wejściu | Właściwe kody, pola, polskie przyczyny, status 2, brak sukcesu i wyniku; błędy argumentów poprzedzają odczyt | Brak poprawki — odpuszczam, bo sprawdzono wymagane rozdzielenie |
| [M] Publikacja chroni istniejące pliki i pełność CSV | `src/rkd/adapters/production/geometry_csv.py:31–55` | Istniejący plik, wejście jako cel, wiszący i zwykły symlink, hardlink; wymuszony zapis części bajtów i awarie fsync/link; wymuszony konflikt link w testach autora oraz dwa procesy CLI recenzenta | output_exists/3 zachowuje cudzy cel. Awarie przed publikacją dają output_io/3, bez celu i plików roboczych. W konflikcie jeden sukces i jedna odmowa, kompletny CSV | Brak poprawki — odpuszczam, bo zabezpieczenie obejmuje końcową publikację, nie tylko exists |
| [M] CSV i potwierdzenie odnoszą się do rzeczywistych bajtów | `src/rkd/adapters/production/geometry_csv.py:12–24`; `src/rkd/application/geometry_report.py:43–56` | Porównanie nagłówka, 13 pozycji, wartości, etykiet, rodzajów, baz i DEC; wyliczenie expression recenzenta przez Fraction; własne SHA-256, zapis bez BOM/CR; test autora ze zmianą pliku po odczycie | CSV zgadza się z kontraktem i dostawą; hash wejścia dotyczy danych użytych do obliczeń; informacja o częściowości nie ginie | Brak poprawki — odpuszczam, bo wynik i identyfikacja są zgodne |
| [I] RED jest zgodny z planowanym TDD, ale log nie dowodzi samodzielnie chronologii | `evidence/geometry-001/01-core-red.txt:1`; `03-report-red.txt:1`; `source-version.txt:1` | Pełne zestawienie przyczyn: 6 braków calculate_geometry; potem 158 braków modułu aplikacji, 2 modułu CSV i 9 asercji z brakiem __main__. Brak błędów zależności zewnętrznych | Spełniona dopuszczona postać RED: brak planowanego API. Końcowe testy i mutacje odtworzono; historyczne pisanie testów przed kodem pozostaje wsparte zapisami autora, nie obserwacją recenzenta | Nie wymaga poprawki produktu. Ograniczenie dowodu jawne — odpuszczam, bo kontrakt nie wymaga odtworzenia historycznej sesji |

## Ocena testów i arytmetyki

[M] Oczekiwania nominalne w `tests/core/test_geometry.py:14–28` są literalne i zgodne z kontraktem; nie pochodzą z funkcji produktu. T01 sprawdza pełne rekordy, nie tylko liczbę wierszy. T11 sprawdza cały słownik 13 wartości po każdej zmianie, więc obejmuje także niezmienniki. Pięć obowiązkowych mutacji kończy się porażką asercji bez błędów importu/środowiska. Narzędzie przed każdą mutacją wraca do oryginału i wymaga zielonej bazy. [Log recenzenta](mutations.txt).

[M] T02/T03/T06 wykonują osobne podpróby dla wszystkich wymaganych pól/wymiarów. T07 porównuje bajty oraz rzeczywiste SHA-256 każdego wejścia i wyjścia. T09 symuluje błąd po rozpoczęciu zapisu, a bariera w `test_geometry_report.py:232–248` wymusza spotkanie obu zapisów przy os.link. Własne dwa procesy uzupełniają ten test, lecz same nie gwarantowały jednoczesnego dojścia do link. Błędy danych w dużej części sprawdzane są przez `main`, natomiast nominalne wejście, warianty JSON i argumenty także przez rzeczywiste CLI; jest to adekwatne do cienkiego `__main__`.

[M] Adapter tworzy Decimal z oryginalnego tekstu liczby i porównuje przed rachunkiem. Formatowanie używa `format(value, 'f')`, nie `normalize`, więc nie zaokrągla długiego wejścia podczas prezentacji. Wzory operują na Decimal; zaakceptowany zestaw to małe liczby całkowite, dla których domyślny kontekst jest wystarczający. Zera końcowe w równoważnym zapisie nie zmieniają wyniku.

[I] `calculate_geometry` nie deklaruje własnego kontekstu precyzji. Ocena PASS nie oznacza dowodu dokładności dowolnych dziesiętnych liczb o dowolnej liczbie cyfr ani użycia z dowolnym kontekstem Decimal zmienionym przez inny program. Takie wejścia są odrzucane przez granicę tego CLI. Nie zgłaszam rozszerzenia arytmetyki ogólnej jako warunku odbioru pilota.

[I] Czułość pięciu mutantów nie obejmuje każdej możliwej pomyłki. Na przykład testy autora T11 porównują wartości, a nie expression dla wariantów syntetycznych; recenzja uzupełniła to dla własnych pięciu wariantów. Jest to ograniczenie zakresu testów, nie znaleziony błąd bieżącego raportu ani nowy wymóg. Nie ma sugestii, których wdrożenie byłoby potrzebne przed T12.

## Rozliczenie G/T

| Reguła / scenariusze | Dowód i ocena |
| --- | --- |
| G01; T02–T06 | Odtworzone odmowy braków, typów, nieznanych/duplikowanych pól, JSON, metadanych i wymiarów; własne granice Decimal — PASS |
| G02; T01/T11 | Odczyt DEC i wzorów, nominalne 13 pozycji, pięć wymaganych i pięć dodatkowych wariantów; mutacje 5/5 — PASS |
| G03; T01/T07 | Rzeczywisty CSV; sprawdzenie wszystkich rekordów i formatu; równoważne JSON, hashe i identyczność bajtowa — PASS |
| G04; T02–T06/T09/T10/T13 | Statusy, diagnostyka i pierwszeństwo; brak fałszywego sukcesu po odmowie — PASS |
| G05; T01/T07–T10/T13 | Zachowanie wejścia, celu, dowiązań, konfliktu, błędów zapisu, starego raportu i identyfikacji — PASS |
| G06; T12 | Techniczne przesłanki przeglądu spełnione; T12 i decyzja Michała **niewykonane**. Brak odbioru całej szafki/produkcji |

## Wykaz rzeczywistych uruchomień

| Uruchomienie na kopii | Wynik / trwały dowód |
| --- | --- |
| `git apply --check <implementation.patch>` i `git apply <implementation.patch>` na archiwum bazowego commita | Kody 0; [identyfikacja i odtworzenie](identity-and-reconstruction.txt), 11/11 plików identycznych w [porównaniu](tdd-and-patch-check.txt) |
| `PYTHONPATH=src python3 -B -m unittest discover -s tests/core -v` | Kod 0, 23 metody — [tests.txt](tests.txt) |
| `python3 -B -m unittest tools/guard_test.py -v` | Kod 0, 19 metod — [guard.txt](guard.txt) |
| `python3 -B tools/check_geometry_mutations.py` | Kod 0, zielona baza i pięć usterek wykrytych asercjami — [mutations.txt](mutations.txt) |
| `python3 -B reference/process-modeling/rkd-review/review_cases.py /private/tmp/rkd-geometry-review-20261109` z repo laboratorium | Kod 0, osiem grup własnych prób z podpróbami — [skrypt](review_cases.py), [log](own-cases.txt), [zamiar sprzed kodu](pre-code-cases.md) |
| `PYTHONPATH=src python3 -B -m rkd geometry-report --input examples/geometry-001.json --output reviewed-report.csv` | Kod 0, rzeczywisty CLI poza unittest — [log](cli.txt), [kopia otrzymanego CSV](reviewed-report.csv) |

CSV SHA-256: `43b07731cae7bfb6e380fc98ccc4e56b3ac3700bd572cb326560c5c1b4a6323f`. Wejście SHA-256: `e1cf217174e614dc36a5c8994f17c74e9b1b647ffa9b758ab7530b1d48c3096e`.

Nie ponawiano historycznego RED, nie przeprowadzono T12, nie sprawdzano zgodności ze wzorcami Blum/Rozpis, tolerancji wykonania, nośności, pełnego profilu, produkcji ani innych systemów plików/systemów operacyjnych. Log zachowania wcześniejszych zmian autora odczytano; jego historycznego snapshotu początku sesji nie odtworzono niezależnie. Recenzent zweryfikował bieżące hashe dostawy i nie pisał do RKD.

**Rozstrzygnięcie recenzenta tej wersji: gotowe technicznie do T12, bez wykrytych blokerów; nieodebrane przez operatora.** Następny krok prowadzącego: przekazać konkretny raport Michałowi, zapisać jego faktyczny odczyt i decyzję, bez przedstawiania niniejszego PASS jako G06 lub odbioru produkcji.
