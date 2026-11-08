# Kontrakt raportu geometrii 001

Wersja: 0.2 · 2026-11-08 · A-26. **Zakres wybrany przez Michała; kontrakt opracowany do przeglądu przed implementacją.** Zlecenie: „d1 tak wykonaj zgodnie z najpszymi praktyakmi inzynierskimi”, jako odpowiedź na wybór raportu geometrii i przygotowanie kontraktu. To nie zlecenie kodowania, zmiany DEC, wydania ani odbiór.

## 1. Cel, źródła i granica

Operator uruchamia raport dla jawnego pliku przypadku 001 i widzi razem światło korpusu, geometrię HDF i rowka oraz przerwę przy wieńcu. W/H/D korpusu pozostają jawne w wejściu i podstawieniach do wzorów; nie mają osobnych wierszy raportu. Może odróżnić dane zadane od wyniku obliczeń, wskazać ich podstawę i zauważyć niespójność zamiast poprawiać pojedynczą liczbę.

Podstawa domenowa: [RKD-wymagania.md, DEC-54–62](../../../rkd/RKD-wymagania.md), odczyt z RKD HEAD `b1907e05beff06b0bc26ccd9f9c87f572eeb3058`; SHA-256 pliku `50b0a82ae59993939017e888452a2ddf6599de0ae87eb132c875980734efee8e`. Źródła mocy i odłożone sprawy: [rozpoznanie §6–7](rkd-reconnaissance.md). Przed implementacją porównać przywołane DEC z aktualnym RKD, a różnicę rozliczyć; sam nowszy commit nie oznacza zmiany reguły.

**Zakres:** plik parametrów → weryfikacja wejścia → obliczenie S3 → raport CSV → odczyt operatora. Jeden przypadek, jeden profil, jedna jednostka. Nie jest to konfigurator dowolnych szafek.

**Poza tym przyrostem:** cięcie po odjęciu obrzeży, pełna lista części, otwory/wycięcia i kompletna obróbka, fronty, półki, mocowania, wycena, GUI i CNC. Nie usuwamy ich z RKD. Raport nie jest wzorcem Blum/Rozpis, listą do zamówienia ani potwierdzeniem nośności. Nie zmienia DEC-37, DEC-45 ani pełnego odbioru przyrostu 1.

**Moc zapisów:** DEC pozostają wymaganiami produktu. Pola JSON, format CSV, błędy i podział techniczny poniżej są decyzjami projektowymi agenta dla tego kontraktu, nie wymaganiami ISO. Włączenie kontraktu do podstaw realizacji RKD wymaga przekazania z mandatem U; samo skopiowanie pliku nie nadaje mu pierwszeństwa nad DEC.

## 2. Wejście i znaczenie danych — G01

Format techniczny: jeden obiekt JSON UTF-8. Dokładnie klucze pokazane poniżej; wszystkie obowiązkowe, również wewnątrz `dimensions`. Nieznane lub powtórzone klucze są błędem. Brak domyślnych wartości i dziedziczenia ustawień. Dopuszczalna kolejność kluczy i białe znaki nie zmieniają znaczenia.

```json
{
  "schema_version": 1,
  "case_id": "001",
  "profile_id": "upper-001-dec54-62",
  "unit": "mm",
  "dimensions": {
    "cabinet_width": 600,
    "cabinet_height": 1000,
    "cabinet_depth": 320,
    "panel_thickness": 18,
    "back_thickness": 3,
    "side_groove_depth": 9,
    "bottom_groove_depth": 9,
    "back_side_clearance": 1,
    "back_top_clearance": 2,
    "back_front_offset_from_rear": 20,
    "groove_width": 4,
    "top_panel_depth": 299
  }
}
```

Wymiary to skończone dodatnie liczby dziesiętne JSON, nie napisy ani wartości logiczne. `NaN`/`Infinity`, `null`, tablice i brak klucza są niedopuszczalne. `schema_version` jest liczbą całkowitą 1 (nie `true`); pozostałe metadane są dokładnie podanymi napisami. Odczyt zachowuje wartości dziesiętne bez konwersji przez binarny `float`. Liczbowo `600.0` i `600` znaczą to samo.

**Obsługiwana podstawa:** wartości wszystkich 12 wymiarów muszą być równe wartościom przypadku powyżej. Inna wartość daje `unsupported_case`, a nie wynik opisany jako 001. To świadome ograniczenie pilota do wybranego przypadku, nie twierdzenie, że inna szafka jest błędna. Rozszerzenie obsługiwanych danych wymaga osobnej podstawy; nie dostrajamy tolerancji, aby przyjąć inne wejście.

| Pole / symbol we wzorach | Znaczenie i baza | DEC |
| --- | --- | --- |
| cabinet_width / W, cabinet_height / H, cabinet_depth / D | Zewnętrzne gotowe wymiary korpusu bez frontów i wystających okuć; odpowiednio szerokość, wysokość, głębokość | 54 |
| panel_thickness / t | Grubość boków i dolnego wieńca w tym profilu | 55, 59 |
| back_thickness / b | Grubość nominalna HDF | 57 |
| side_groove_depth / gs | Wybranie od wewnętrznej powierzchni każdego boku | 57 |
| bottom_groove_depth / gb | Wybranie od górnej powierzchni dolnego wieńca | 59 |
| back_side_clearance / cs | Luz HDF do dna bocznego osadzenia, na każdą stronę | 57 |
| back_top_clearance / ct | Odległość górnej krawędzi HDF poniżej góry korpusu | 59 |
| back_front_offset_from_rear / o | Od tylnej krawędzi gotowego korpusu do powierzchni HDF widocznej wewnątrz, w kierunku frontu | 58 |
| groove_width / g | Szerokość rowka w bokach i dolnym wieńcu | 61 |
| top_panel_depth / p | Gotowa głębokość wieńca licowanego przodem z korpusem | 60 |

Profil ustala: pełne boki, wieńce między bokami; dolny wieniec licowany spodem; HDF oparte o dno dolnego rowka, bazowane na przedniej ścianie rowka, luz grubości za HDF. Nie są to wybieralne warianty. Nie dodajemy domyślnego sposobu mocowania ani tolerancji produkcyjnej.

Bazy raportu: `from_bottom` oznacza odległość w górę od spodu korpusu; `from_front` oznacza odległość w głąb od przedniej płaszczyzny korpusu. Długości nie są współrzędnymi. Nie definiujemy lokalnych osi części dla CNC, bo ten zakres ich nie używa.

## 3. Obliczenia i oczekiwania — G02

Poniższa tabela jest kompletną listą 13 pozycji raportu i kolejnością wierszy. `given` oznacza wartość wejściową; `calculated` oznacza wynik obliczenia z odczytanego wejścia. Nazwa pola identyfikuje informację niezależnie od etykiety polskiej. Wartości oczekiwane ustalono przed kodem z DEC i rachunku; nie wolno generować ich z przyszłej implementacji.

| quantity_id | Etykieta | kind | Wzór | Oczekiwane mm | basis | source_decisions |
| --- | --- | --- | --- | --- | --- | --- |
| internal_width | Światło między bokami | calculated | W − 2t | 564 | length | DEC-54;DEC-55 |
| back_width | Szerokość HDF przed wycięciami | calculated | W − 2t + 2gs − 2cs | 580 | length | DEC-54;DEC-55;DEC-57 |
| back_height | Wysokość HDF przed wycięciami | calculated | (H − ct) − (t − gb) | 989 | length | DEC-54;DEC-59 |
| back_thickness | Grubość HDF | given | b | 3 | length | DEC-57 |
| back_bottom | Dolna krawędź HDF | calculated | t − gb | 9 | from_bottom | DEC-59 |
| back_top | Górna krawędź HDF | calculated | H − ct | 998 | from_bottom | DEC-54;DEC-59 |
| back_front | Przednia powierzchnia HDF | calculated | D − o | 300 | from_front | DEC-54;DEC-58 |
| back_rear | Tylna powierzchnia HDF | calculated | D − o + b | 303 | from_front | DEC-54;DEC-57;DEC-58 |
| groove_front | Przednia ściana rowka | calculated | D − o | 300 | from_front | DEC-54;DEC-58;DEC-62 |
| groove_rear | Tylna ściana rowka | calculated | D − o + g | 304 | from_front | DEC-54;DEC-58;DEC-61;DEC-62 |
| back_rear_clearance | Luz za HDF w rowku | calculated | g − b | 1 | length | DEC-57;DEC-61;DEC-62 |
| top_panel_depth | Gotowa głębokość wieńca górnego | given | p | 299 | length | DEC-60 |
| top_back_gap | Przerwa między wieńcem a HDF | calculated | D − o − p | 1 | length | DEC-54;DEC-58;DEC-60 |

Zależności kontrolne: wysokość HDF = górna − dolna krawędź; grubość HDF = tylna − przednia powierzchnia; szerokość rowka = tylna − przednia ściana; przednia ściana rowka = przednia powierzchnia HDF; przerwa = przednia powierzchnia HDF − głębokość wieńca. Kontrole wzajemnej zgodności są pomocnicze: dwie jednakowo błędne liczby mogą spełniać zależność. Dlatego obowiązują także oczekiwania liczbowe i przegląd baz.

## 4. Wynik i zachowanie polecenia — G03–G05

Proponowany interfejs lokalny: `rkd geometry-report --input <plik.json> --output <nowy-plik.csv>`. Nazwa uruchamiacza/modułu Python może zostać dostosowana do RKD; semantyka argumentów i wyników pozostaje poniższa. Nie projektujemy serwera.

**G03 — CSV:** UTF-8 bez BOM, przecinek, nagłówek, zakończenia wierszy LF, prawidłowe cytowanie pól. Dokładnie następujące kolumny:

```csv
case_id,scope,quantity_id,label,kind,value,unit,basis,expression,source_decisions
```

Wszystkie 13 wierszy: `case_id=001`, `scope=geometry_only_not_for_production`, `unit=mm`. Pozostałe wartości i kolejność z §3. `expression` zawiera wzór z podstawionymi liczbami, np. `600 - 2 * 18`, a dla `given` napis `input:top_panel_depth` lub `input:back_thickness`. Operatory ASCII, kropka dziesiętna. Nie wymagamy jednej postaci białych znaków wzoru; musi on odzwierciedlać wskazaną zależność i rzeczywiste liczby, nie fikcyjny tekst. `value` to dziesiętny zapis bez wykładnika i zbędnych zer po kropce (np. `564`, nie `564.0`), bez zaokrąglania wyniku. Brak daty i losowych ID w CSV umożliwia identyczny plik przy powtórzeniu.

**G04 — błędy:** status procesu 0 tylko po pełnym zapisaniu wyniku; 2 dla błędnego/nieobsługiwanego wejścia lub argumentów; 3 dla problemu odczytu/zapisu. Komunikat na stderr: kod błędu, pole/ścieżka oraz przyczyna po polsku. Minimalne kody: `invalid_arguments`, `invalid_json`, `missing_field`, `unknown_field`, `duplicate_field`, `invalid_type`, `invalid_value`, `unsupported_schema`, `unsupported_case`, `input_io`, `output_exists`, `output_io`. Nie wymaga się zbierania wszystkich błędów; pierwszeństwo: argumenty polecenia → odczyt → parsowanie → struktura/typy → wartości metadanych → zgodność przypadku → zapis. Kolejność błędów w tej samej grupie nie jest kontraktem. Brak wymaganego argumentu (w tym jego wartości) lub nieznana opcja: `invalid_arguments`, status 2, wskazanie argumentu i przyczyna po polsku; bez odczytu wejścia i bez zapisu wyniku.

**G05 — zachowanie plików i identyfikacja próby:** plik wejściowy pozostaje nietknięty. Nie nadpisujemy istniejącego celu, także gdy wejście i wyjście wskazują ten sam plik; `output_exists`, status 3. Nieprawidłowe wejście nie tworzy wyniku. Nieudany zapis nie zostawia częściowego nowego CSV pod docelową nazwą. Równoległy konflikt o cel nie może nadpisać pliku drugiej próby. Sposób realizacji bez nadpisania dobiera wykonawca do lokalnego systemu plików; nie zakładamy, że zwykłe sprawdzenie `exists()` przed zapisem daje tę gwarancję.

Po sukcesie stdout wskazuje docelowy plik, SHA-256 odczytanych bajtów wejścia i zapisanych bajtów CSV oraz komunikat: „Raport geometrii 001. Wynik częściowy — nie do produkcji”. Sumę wejścia liczymy z tych samych bajtów, z których zbudowano dane obliczeń, nie z ponownego otwarcia pliku. Wynik tej próby rozpoznajemy po tym komunikacie, kodzie zakończenia i wskazanym nowym pliku. Dawny raport nie zmienia statusu po nieudanej kolejnej próbie. Sumy wspierają identyfikację, nie są dowodem tożsamości autora ani aktualności DEC. Nie budujemy manifestów wejść ani systemu zgód.

## 5. Przypadki sprawdzenia przed implementacją

Wszystkie poniższe testy produktu mają teraz status **nieuruchomione — brak implementacji**. Zapisy `pass` z przeglądu dokumentu nie mogą ich zastąpić.

| ID | Wejście / zdarzenie | Oczekiwanie i reguła |
| --- | --- | --- |
| T01 | Dokładny JSON §2 | 13 pozycji §3, właściwe bazy, rodzaje i źródła; pełny odczyt → S3 → CSV, kod 0. Stdout wskazuje właściwą ścieżkę wyniku, oba SHA-256 równe skrótom wyliczonym w teście niezależnie od funkcji produktu z rzeczywistych bajtów wejścia/CSV oraz zawiera dokładny komunikat G05 o częściowości (G01–05) |
| T02 | Każde z 12 pól wymiarów usunięte, osobne próby; osobno każde pole metadanych | `missing_field`, ścieżka brakującego pola, kod 2, bez raportu (G01/04/05) |
| T03 | Wymiar: `null`, `true`, napis, tablica; `dimensions` jako lista; nieobiektowy dokument | `invalid_type`, kod 2, brak raportu; żadnych konwersji domyślnych (G01/04) |
| T04 | Uszkodzony JSON; powtórzony `cabinet_width`; nieznany klucz również wewnątrz dimensions; NaN/Infinity | Odpowiednio `invalid_json`, `duplicate_field`, `unknown_field`, `invalid_json`; kod 2 (G01/04) |
| T05 | schema_version=2; schema_version=true; case_id inny; profile_id inny; unit=cm | Odpowiednio `unsupported_schema`, `invalid_type`, dla trzech ostatnich `unsupported_case`; kod 2 (G01/04) |
| T06 | Każdy wymiar osobno 0 lub ujemny; osobno dodatnia wartość różna od przypadku, w tym wieniec 300, offset 21 oraz cabinet_width=600.00000000000000000000000000001 | Dla 0/ujemnych `invalid_value`; dla innej dodatniej, również wskazanej liczby bliskiej 600, `unsupported_case`, kod 2 i brak raportu. Porównanie nie może wcześniej zaokrąglić ani znormalizować wartości do 600. Brak wyniku pod etykietą 001; brak korekty wejścia (G01/04/05) |
| T07 | To samo znaczenie JSON: inna kolejność, odstępy, 600.0 zamiast 600 | CSV bajtowo identyczny; sumy wejść mogą być różne, sumy wyników równe. Dla każdego wariantu osobno obie sumy ze stdout muszą odpowiadać niezależnie policzonym SHA-256 rzeczywistych bajtów jego wejścia i wyniku, jak w T01 (G01/03/05) |
| T08 | Istniejący cel, w tym plik wejściowy jako cel | `output_exists`, kod 3, istniejące bajty nietknięte (G05); test wejścia stosuje poprawny JSON |
| T09 | Brak pliku wejścia; błąd zapisu zasymulowany po rozpoczęciu zapisu; konflikt tworzenia celu | `input_io` lub `output_io` lub `output_exists` zgodnie z przyczyną, kod 3; bez fałszywego sukcesu i częściowego pliku docelowego, cudzy cel zachowany (G04/05) |
| T10 | Udany raport, potem nieudana próba z brakującym parametrem i nową ścieżką wyniku | Pierwszy plik zachowany, drugi nie powstaje; druga próba nie wskazuje starego jako nowy wynik (G04/05) |
| T11 | Syntetyczne testy samego obliczenia §6 | Zmiana jednego wejścia zmienia zależne wyniki zgodnie z rachunkiem; nie emitujemy raportu zaakceptowanego przypadku (G02) |
| T12 | Odczyt wyniku przez U | U wskazuje 299 jako wejście, 1 jako przerwę obliczoną z 300−299, rozpoznaje częściowość; zapis faktycznej odpowiedzi i ewentualnej niejasności. Odbiór pozostaje jawną decyzją U (G06) |
| T13 | Dwie osobne próby: brak --output; nieznana opcja --unexpected. Pozostałe argumenty poprawne składniowo, --input wskazuje nieistniejący plik, aby sprawdzić pierwszeństwo | `invalid_arguments`, kod 2; stderr wskazuje odpowiednio --output lub --unexpected i przyczynę po polsku. Bez odczytu wejścia/zapisu, bez komunikatu sukcesu. Nie `input_io` (G04/05) |

Testy pozytywne i negatywne dla danych mają odrębne oczekiwania; nie dopisujemy kryteriów po obserwacji błędnego wyniku. Dla `NaN`/`Infinity` adapter jawnie odmawia rozszerzeń dopuszczanych przez niektóre parsery.

## 6. Sprawdzenie wrażliwości obliczeń i granica niezależności

Sam wynik dla jednego wejścia nie odróżni obliczeń od wpisanej na stałe tabeli. Dlatego czyste obliczenie S3 badamy również na syntetycznych danych, omijając w teście jednostkowym ograniczenie adaptera do 001. To arytmetyczne próby funkcji, **nie zatwierdzone szafki ani dodatkowe wejścia polecenia użytkownika**. Pozostałe wartości są jak w §2:

| Zmieniona wielkość | Oczekiwane zmiany | Oczekiwane niezmienniki |
| --- | --- | --- |
| W=602 | internal_width=566; back_width=582 | Pozostałe pozycje bez zmian |
| H=1001 | back_top=999; back_height=990 | back_bottom=9 i pozostałe pozycje bez zmian |
| o=21 | back_front=299, back_rear=302, groove_front=299, groove_rear=303, top_back_gap=0 | top_panel_depth=299, back_rear_clearance=1; inne pozycje bez zmian |
| gb=8 | back_bottom=10; back_height=988 | back_width=580; pozostałe pozycje bez zmian |
| cs=2 | back_width=578 | back_bottom=9, back_top=998, back_height=989; pozostałe pozycje bez zmian |

Celowa usterka w przyszłej implementacji: pominięcie `−2cs`, użycie `H−ct` jako wysokości HDF lub stałe `top_back_gap=1` — każda powinna zostać wykryta przez odpowiednie oczekiwania T01/T11. Dodatkowo wariant gb=8 ma wykryć zamianę gs i gb: błędne back_width=578 zamiast 580 oraz back_bottom=9 zamiast 10. Wariant cs=2 ma wykryć zastąpienie `−2cs` przez `−ct`: błędne back_width=580 zamiast 578. Nie jest potrzebny framework mutacyjny; krótkie odwracalne próby na kopii wystarczą. To kontrola czułości małego zestawu, nie dowód kompletności testów.

Oczekiwania liczbowe i źródła zapisano przed kodem; nie wyliczać ich w teście przez wywołanie tej samej funkcji co produkt. Przegląd sprawdza interpretację baz wobec DEC, a testy wykonanie rachunku i obsługi plików. Nawet osobny agent recenzent może powtórzyć ten sam błąd; niezależna walidacja technologii i porównanie z przyjętymi eksportami pozostają niewykonane. Nie ustanawiamy nowego wymagania stałej recenzji każdej zmiany.

## 7. Realizacja techniczna i przekazanie

Decyzje techniczne agenta dla kontraktu: Python zgodnie ze szkieletem RKD, JSON/CSV i arytmetyka dziesiętna, biblioteka standardowa wystarcza; bez dodawania frameworka. Jawny mały model wejścia i wyniku (np. dataclasses), czyste funkcje obliczeń, adaptery plikowe, cienka koordynacja w `application/`. Nie tworzyć ogólnego silnika reguł, hierarchii klas na każdy wymiar, DSL ani generatora schematów. Wykonawca dobiera wersję Pythona do zastanego środowiska i podaje sprawdzone polecenie uruchomienia.

Wzór §3 i dane §2 są jedynymi definicjami tego kontraktu; nie utrzymywać drugiej tabeli normatywnej w osobnym pliku. Przyszłe fixture'y testowe są ich kontrolowaną realizacją. Identyfikatory G01–G06/T01–T13 są lokalne temu dokumentowi, nie zmieniają schematu ID szablonu.

Proponowana kolejność po osobnym zleceniu realizacji (nie drugi aktywny plan RKD):

1. **Przekazanie:** wykonawca RKD porównuje DEC i lokalne instrukcje z kontraktem. Brak sprzeczności oraz jawny mandat do zmian są warunkiem kodowania. Umieszczenie tego zakresu w istniejącym planie/karcie RKD nie może rozpocząć równoległego przyrostu ani zamknąć OQ-16 dla całej szafki.
2. **TDD rachunku:** fixture wejścia i literalne oczekiwania, RED dla T01/T11 na poziomie core, minimalna implementacja, GREEN i porządkowanie bez zmiany zachowania. Dowód RED musi być porażką właściwej asercji lub brakiem planowanej funkcji, nie przypadkowym błędem środowiska; zapisać przyczynę.
3. **TDD adapterów i integracji:** T02–T10 i T13, potem uruchomienie pełnej drogi T01/T07; sprawdzenie czułości z §6, regresja odpowiednia do zmienionego kodu. Wyniki/logi w RKD ze wskazaniem wersji kodu i danych; bez zależności od zachowania katalogu tymczasowego.
4. **Odczyt operatora:** rzeczywisty raport, testy i jawne ograniczenia; T12 i osobna decyzja Michała. Agent nie wpisuje odbioru sam. Zapis wykonania nie zamienia się w odbiór całej szafki.

**G06 — zakończenie przyrostu:** G01–G05 mają wyniki odpowiednich T01–T11 i T13, rzeczywiste uruchomienie jest odtwarzalne, rozliczono wykryte usterki, operator otrzymał raport i podjął jawną decyzję dotyczącą użyteczności tego ograniczonego wyniku. Do tego czasu status najwyżej „gotowe technicznie, czeka na odbiór”.

Koszt pamięci: jedna karta/kontrakt, dane i testy oraz dowody uruchomienia w repo produktu. Odrębne rejestry OQ/DEC pozostają istniejące. Tutaj aktualizujemy ocenę pilota i odsyłacz, nie kopiujemy bieżącego stanu implementacji RKD. Ciągłość przy przekazaniu: zakres, źródła, stan wykonania, następny krok, blokady z właścicielem i ostatni dowód. Próba nowej sesji oraz zmiany wymagania należy do dalszej roadmapy, nie jest już wykonana przez przygotowanie tej karty.

## 8. Stan sprawdzenia kontraktu

Historyczny przegląd autora v0.1: zgodność pojęć z DEC-54–62, brak zależności od otwartych obrzeży/półek/kalkulacji, rozdzielenie wartości zadanych i obliczeń, przypadki odmowy i ochrona istniejących plików, ślad G→T. Bez osobnej recenzji i odbioru użytkowego.

Historyczna kontrola v0.1 wykonana 2026-11-08: standardową biblioteką Python odczytano blok JSON (5 kluczy głównych, 12 wymiarów) i tabelę wyników; przeliczono wyrażenia dziesiętnie i porównano z literalnymi oczekiwaniami. Wynik: 13/13 pozycji, 3/3 wariantów syntetycznych (każdy sprawdza wszystkie 13 pozycji), 5/5 zależności kontrolnych. Wszystkie 4 lokalne cele odnośników istnieją; kotwic nie sprawdzano. SHA-256 aktualnego pliku wymagań RKD zgodny z §1. Wynik i granice zapisano także w [A-26 / Z-97](coverage-map.md#87-zalecenia-i-punkt-wznowienia). Nie jest to TDD produktu; produkt nie został zaimplementowany. Poniższe sprawy pozostają otwarte:

- **Agent prowadzący / U, przed realizacją:** przegląd tego konkretnego kontraktu i zlecenie wykonawcy RKD; nie automatyczne przeniesienie praw z obecnej sesji.
- **Agent RKD / U, przed rozszerzeniem:** OQ-09/16/17/18, umocowanie późniejszych decyzji i wzorce pozostają według [rozpoznania §7](rkd-reconnaissance.md). Nie blokują wykonania niniejszego zadania dokumentacyjnego.


### Pakiet przeglądu v0.1 — zachowany historycznie

Przedmiot: `rkd-geometry-contract.md` v0.1, ograniczony raport geometrii 001. Michał wybrał zakres i zlecił przygotowanie kontraktu, nie implementację. Przeczytaj aktualne AGENTS/DEC-54–62 RKD i ten kontrakt. Tylko odczyt: bez poprawiania wymagań, wzorców, kodowania lub zmiany planu RKD.

Sprawdź: (1) czy każda baza i wzór zachowują sens DEC; (2) czy wejście 001, jego odmowy i syntetyczne testy nie mieszają zakresów; (3) czy przypadki T01–T12 wykrywają konkretne pomyłki oraz czy da się jednoznacznie zaimplementować interfejs; (4) czy wynik nie sugeruje kompletności szafki lub odbioru referencyjnego. Wskaż kontrprzykłady i ewentualny konflikt z bieżącą pracą RKD. Zwróć ustalenie → źródło → skutek → minimalną korektę; odróżnij błąd od preferencji i pytania do Michała. Nie oznaczaj kontraktu jako zatwierdzonego przez właściciela. Własna recenzja nie jest testem produktu ani gwarancją niezależności rozumowania.


## 9. Rozliczenie recenzji — v0.2, 2026-11-08

Źródło: przekazana przez U recenzja zaczynająca się „Wzory i bazy nominalnego przypadku 001 zachowują sens DEC-54–62”. Recenzowany plik v0.1 miał SHA-256 `5d9841656b7f5bd521c80abef4bb02b041f63bfc2426be79304ebc234f3f8900`; zgodność potwierdzono przed edycją. Recenzent ocenił statycznie geometrię i kontrprzykłady, bez testów produktu. Poniżej rozliczenie autora; recenzent nie potwierdził jeszcze poprawek v0.2.

| Ustalenie | Minimalna poprawka | Sprawdzenie / status autora |
| --- | --- | --- |
| R1 — równe gs/gb i 2cs/ct maskowały pomyłki baz | Dwa warianty T11: gb=8 i cs=2; wskazane błędne wzory w §6 | Wdrożone; rachunek 5/5 wariantów po 13 pozycji. Dwa błędne wzory dają te same wyniki dla 4 dawnych wejść (nominalne + 3 warianty); nowe gb=8 i cs=2 je rozróżniają |
| R2 — konwersja float mogła przepuścić inne wejście | Dokładny literal 600.00000000000000000000000000001 w T06, odmowa przed utratą precyzji; 600.0 pozostaje pozytywnym T07 | Wdrożone; odczyt JSON w Pythonie przez float daje 600.0, przez Decimal zachowuje różnicę. 600.0 pozostaje równe 600. To kwalifikacja danych, nie tolerancja CNC |
| R3 — stały fałszywy hash mógł przejść porównanie równości | T01 sprawdza ścieżkę, oba skróty z faktycznych bajtów i komunikat G05; T07 każdą parę skrótów osobno | Wdrożone; jawne asercje na wartości, nie wyłącznie wzajemne relacje |
| R4 — brak diagnostyki błędów argumentów | G04: invalid_arguments przed odczytem; T13: brak --output i nieznana opcja | Wdrożone; nowe ID, nie zmiana znaczenia T12 odbioru |
| R5 — opis obiecywał osobne wymiary korpusu | Cel nazywa światło korpusu, geometrię HDF/rowka i przerwę; opisuje miejsce W/H/D | Wdrożone; bez dodatkowych wierszy CSV |

Zakres wpływu: diagnostyka argumentów oraz uszczegółowienie sprawdzeń i opisu. Bez zmiany geometrii, nominalnych danych, kolumn CSV, 13 pozycji wyniku, decyzji stolarskich i zasad odbioru. Obecnie jest pięć wariantów syntetycznych; dawne wyniki 3/3 w §8 pozostają historyczne. Testy produktu T01–T13 nadal nieuruchomione. Nie przyjmujemy recenzji jako zgody na implementację ani odbioru.


Kontrole v0.2 wykonane: ponowne parsowanie JSON i rachunek 13/13 wyników nominalnych, 5/5 wariantów po 13 pozycji, odtworzenie kontrprzykładów R1/R2 powyżej; T01–T13 unikalne i bez przenumerowania. Przegląd zapisu R3–R5 potwierdza wymagane asercje T01/T07, pierwszeństwo argumentów w G04/T13 i zgodny cel. Cztery lokalne cele odnośników istnieją (bez kontroli kotwic); make check 0 błędów, wcześniejsze W1 MIG-01/02; git diff --check bez błędów. R3/R4 są doprecyzowaniem przyszłych testów, nie uruchomieniem CLI. Brak ponownego potwierdzenia v0.2 przez recenzenta; implementacja i odbiór nadal niezlecone/niewykonane.
