# Kontrakt raportu geometrii 001 — v0.3

2026-11-09 · A-30 · **przygotowana zmiana do realizacji, kod jeszcze według v0.2**.

Michał chce zadawać odstęp między wieńcem górnym a HDF i obliczać głębokość wieńca. Polecenie „Dalej” zleca przygotowanie tej zmiany kontraktu i kryteriów. Nie jest odbiorem produktu ani zleceniem implementacji w drugim repozytorium. Źródło zamiaru: [analiza §11](rkd-construction-reading.md#11-kierunek-zmiany-zadany-odstęp-obliczana-głębokość-wieńca).

## 1. Obowiązywanie i granica zmiany

Wersja0.3 składa się z niniejszej zmiany i niezmienionych postanowień [kontraktu v0.2](rkd-geometry-contract.md) na commicie `16ec55e643b784c43407ec7ea0b854535b218734`, SHA-256 `153f3ef80c35d8a449a1a9d3d93af3b00f8466a54f9321ddb9fb8e892704cdfc`. W punktach jawnie zastąpionych poniżej pierwszeństwo ma v0.3. G01–G06 i T01–T13 oznaczają te same reguły i przypadki, z rewizją wskazaną w tym pliku; nowe przypadki mają T14/T15. Historia i dawne statusy §8–9 v0.2 nie są bieżącym stanem v0.3.

Źródło domenowe nadal stanowią DEC-54–62 w [RKD-wymagania.md](../../../rkd/RKD-wymagania.md), SHA-256 `50b0a82ae59993939017e888452a2ddf6599de0ae87eb132c875980734efee8e`. DEC-60 określa nominalne299 i odstęp1; zmieniamy kierunek wyliczania, nie nominalną konstrukcję. Przed realizacją ponownie sprawdzić źródło. Żaden kontrakt techniczny nie nadpisuje DEC.

**Nadal tylko przypadek001:** dokładny JSON → czyste obliczenia → 13 wierszy CSV → odczyt operatora. Bez innych szafek, wymiarów cięcia, GUI, pełnej listy części, obróbek i sprawdzania drogi montażu. Pozostałe wyłączenia §1 v0.2 zachowane. 299 opisuje gotowy element, nie formatkę przed oklejeniem.

**Stan:** v0.2 ma implementację i pozytywny odrębny przegląd, lecz nie ma odbioru T12. v0.3 nie ma jeszcze implementacji, wyników TDD, przeglądu produktu ani odbioru. Stare dowody pozostają ważnym opisem starej wersji; nie pokrywają zmienionych zależności.

## 2. G01 — wejście i nazwa parametru

**Odstęp wieńca górnego od HDF** (`top_back_gap`, symbol `q`): odległość w kierunku przód–tył między tylną wąską powierzchnią gotowego górnego wieńca a powierzchnią HDF skierowaną do wnętrza szafki. Nominalnie1 mm. To osobny parametr od luzu HDF w rowku, bocznych luzów osadzenia i odległości górnej krawędzi HDF od góry korpusu.

Wieniec jest licowany przednią krawędzią z przednią płaszczyzną korpusu. Dlatego głębokość wieńca można odjąć bez dodatkowego przesunięcia od położenia HDF. Ta reguła nie jest automatycznie właściwa dla wieńca cofniętego od przodu ani innych typów konstrukcji.

Kompletne nominalne wejście v0.3:

```json
{
  "schema_version": 2,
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
    "top_back_gap": 1
  }
}
```

Zastąpiono wyłącznie `top_panel_depth` przez `top_back_gap` w 12 polach wymiarów oraz wersję schematu1 przez2. `profile_id` identyfikuje tę samą konstrukcję; rewizję interfejsu rozróżnia `schema_version`. W polu wymiarów nie ma `top_panel_depth`: nie utrzymujemy dwóch niezależnych źródeł tej samej zależności i nie dopisujemy domyślnego odstępu.

Zasady liczb z G01 v0.2 pozostają: dodatnie skończone liczby JSON bez przejścia przez float, dokładne porównanie z nominalnym przypadkiem, brak korekt wejścia. `2.0` jest całkowitą wartością wersji2; `true`, napis i2.5 nie są prawidłowym typem wersji. Odstęp0 daje `invalid_value`, inny dodatni odstęp niż1 daje `unsupported_case`. To granica wejścia pilota, nie twierdzenie, że styk lub inny odstęp jest zawsze błędem konstrukcyjnym.

## 3. G02–G03 — obliczenie i raport

`top_panel_depth = D − o − q = 320 − 20 − 1 = 299`.

Zastępujemy ostatnie dwa wiersze tabeli G02; pozostałe11 wierszy, ich kolejność, wartości, etykiety, bazy i źródła pozostają dokładnie według v0.2. Łącznie nadal13 wierszy, te same kolumny CSV, `scope` i ograniczenie znaczenia raportu.

| quantity_id | Etykieta | kind | Wzór | Oczekiwane mm | basis | source_decisions |
| --- | --- | --- | --- | --- | --- | --- |
| top_panel_depth | Gotowa głębokość wieńca górnego | calculated | D − o − q | 299 | length | DEC-54;DEC-58;DEC-60 |
| top_back_gap | Odstęp wieńca górnego od HDF | given | q | 1 | length | DEC-60 |

`expression` dla tych wierszy ma odpowiednio podstawienie `320 - 20 - 1` oraz `input:top_back_gap`, z dopuszczalnymi białymi znakami jak w G03. Nie wolno pozostawić starego `kind` ani starego wyrażenia przy prawidłowej liczbie. Grubość HDF nadal jest daną zadaną. Nie dodajemy osobnych wierszy W/H/D; wejście i podstawienia zachowują kontekst.

Dotychczasowe zależności kontrolne obowiązują. Szczególnie: głębokość wieńca + odstęp = położenie wewnętrznej powierzchni HDF od przodu. Jest to kontrola spójności, nie niezależny dowód poprawności wzoru.

G03 zachowuje deterministyczny zapis. Równoważne wejścia **wersji2** dają identyczny CSV; CSV v0.2 i v0.3 różnią się metadanymi dwóch pozycji mimo tych samych13 wartości liczbowych. Nie dodajemy kolumny wersji do CSV w tym kroku; odtworzenie wersji wiąże konkretny kontrakt, kod, wejście i wykonanie według G05 oraz §6 poniżej.

## 4. G04–G05 — wersje i odmowy

Implementacja v0.3 obsługuje wyłącznie schemat2. Nie dodajemy równoległego silnika wersji1 ani automatycznej migracji. Stare dane i wykonanie pozostają odtwarzalne historycznie, a nowa próba używa nowego pliku wejścia i wyjścia.

Uściślenie kolejności potrzebne do jednoznacznego odrzucenia starego pliku:

1. Argumenty CLI → odczyt → parsowanie JSON, w tym wykrycie duplikatów i niedozwolonych stałych, zgodnie z G04 v0.2.
2. Struktura głównego obiektu: wymagane i dozwolone klucze główne, `dimensions` musi być obiektem. Następnie typ `schema_version`: skończona całkowita liczba, nie bool.
3. Wersja inna niż2 → `unsupported_schema`, wskazanie `$.schema_version`, kod2; **przed** sprawdzaniem zestawu pól wewnątrz `dimensions`. Dlatego prawidłowy historyczny plik wersji1 nie daje mylącego komunikatu o braku nowego parametru.
4. Dla wersji2: komplet12 pól wymiarów (braki przed nieznanymi polami), typy wymiarów i pozostałych metadanych → zgodność wartości metadanych → dodatniość/skończoność wszystkich wymiarów → dokładna zgodność001 → zapis. Kolejność błędów wewnątrz tej samej grupy nie jest kontraktem.

Są to wyłącznie doprecyzowania rozpoznania wersji i jej struktury. Pozostałe kody/statusy, polskie komunikaty, ochrona plików, pierwszeństwo błędów argumentów, rzeczywiste SHA-256 i komunikat sukcesu G05 pozostają. Żadna odmowa nie zapisuje nowego CSV ani nie wskazuje starego jako wynik nowej próby.

| Wejście | Oczekiwany wynik |
| --- | --- |
| Kompletny stary plik: schema_version1, top_panel_depth299 | `unsupported_schema`, kod2, bez raportu; nie konwertować |
| Nominalna struktura wersji2, ale schema_version3 | `unsupported_schema`, kod2 |
| Wersja2; brak q, zamiast niego stary top_panel_depth | `missing_field` dla `$.dimensions.top_back_gap`, kod2 |
| Wersja2; q obecne oraz stary top_panel_depth, niezależnie czy zgodny299 czy sprzeczny300 | `unknown_field` dla `$.dimensions.top_panel_depth`, kod2; nie wybierać jednej wartości |
| Wersja2; q=1.00000000000000000000000000001 | `unsupported_case`, kod2; bez wcześniejszego zaokrąglenia do1 |

## 5. Kryteria testów i odbioru

Wszystkie poniższe wyniki dotyczą **oczekiwań v0.3**, nie wykonanych testów. Zachowujemy sens kontroli R1–R5 z historycznej recenzji, aktualizując zmienione zależności.

| Przypadek | Zmiana oczekiwań względem v0.2 / zakres regresji |
| --- | --- |
| T01 | Nowe wejście i dwa wiersze §3, 13 nominalnych wartości bez zmian; pełny CLI, rodzaje, źródła, wyrażenia, oba rzeczywiste skróty i komunikat sukcesu |
| T02–T04 | Stosować nowy zestaw12 pól. Brak q nie uruchamia wartości domyślnej; zachować odmowy typów/duplikatów/nieznanych pól/NaN |
| T05 | Nieobsługiwana wersja to3; true nadal invalid_type, pozostałe błędne metadane bez zmian. Dodać dodatnią próbę schema_version2.0 i ujemne dla napisu oraz2.5 |
| T06 | Zamiast dawnego zmienionego wejścia „wieniec300” sprawdzać q=2; zachować wszystkie odmowy dla innych wymiarów, w tym długi literal W. Dodać długi literal q z §4; 0 i liczby ujemne → invalid_value |
| T07–T10 | Równoważne pliki wersji2, rzeczywiste hashe każdego wykonania, ochrona celu, nieudany zapis i starego wyniku jak dotąd |
| T11 | Syntetyczne próby czystego obliczenia według tabeli niżej; nie rozszerzają wejścia publicznego |
| T12 | Operator odczytuje rzeczywisty nowy raport: rozróżnia zadany odstęp1 od obliczonej głębokości299, wyjaśnia związek320−20−1 i rozpoznaje częściowość. Zapisać jego faktyczne słowa i wcześniejszą pomoc A-29; nie nazywać próby samodzielną bez podpowiedzi. Odbiór użyteczności osobno |
| T13 | Pierwszeństwo brakujących/nieznanych argumentów przed odczytem, jak dotąd |
| T14 — granica wersji | Osobne próby starego pełnego pliku1, wersji2 ze starym polem zamiast q oraz obu pól naraz (zgodnych i sprzecznych). Dokładne odmowy §4; stare wejście/istniejący raport pozostają bajtowo nietknięte |
| T15 — czułość nowego parametru | Dla publicznego wejścia q=2 i długi literal q odmowa; dla czystej funkcji q=2 zgodne zmiany z tabeli. Test wykrywa implementację ignorującą q przy liczeniu wieńca lub wypisującą stałe q=1 |

### T11 — literalne oczekiwania przed implementacją

W każdym wariancie zmieniamy jedną wielkość wejściową. Wszystkie niewymienione z13 pozycji pozostają nominalne; to także wymaga asercji, nie tylko porównania zmienionej pozycji.

| Zmiana | Oczekiwane zmienione wyniki |
| --- | --- |
| W=602 | internal_width566; back_width582 |
| H=1001 | back_top999; back_height990 |
| o=21 | back_front299; back_rear302; groove_front299; groove_rear303; **top_panel_depth298**; odstęp pozostaje1 |
| gb=8 | back_bottom10; back_height988; back_width nadal580 |
| cs=2 | back_width578; pionowe osadzenie bez zmian |
| q=2 | **top_panel_depth298; top_back_gap2**; HDF i rowki bez zmian |

Wariant o=21 **zastępuje** stare oczekiwanie q=0 przy stałym wieńcu299. Nie wolno jednocześnie wymagać obu kierunków obliczeń w jednej wersji testów.

### Czułość na celowe usterki, do wykonania na kopii

Zachować cztery dotychczasowe mutacje rachunku HDF: pominięcie−2cs; wysokośćH−ct; zamiana gs/gb; zastąpienie−2cs przez−ct. Każdą musi wykryć odpowiedni test nominalny lub syntetyczny.

Zmienić dawną próbę stałego q=1: w v0.3 dodatkowe q=2 ma ją wykryć w wierszu odstępu. Dodać sprawdzenie błędnej stałej głębokości299 (wykrywa o=21 lub q=2) oraz pominięcia q we wzorze D−o (nominalnie błędne300). Razem **7 izolowanych mutacji**, każda ma porażkę właściwej asercji, z zieloną bazą kopii. Nie jest wymagany framework mutacyjny.

### G06 — zakończenie zmiany produktu, dopiero po realizacji

G01–G05 w wersji0.3 mają wyniki T01–T11 oraz T13–T15, czułość siedmiu mutacji i odpowiednią regresję. Istnieje odtwarzalny raport z nowej wersji kodu i wejścia. Wykryte problemy są rozliczone. T12 i jawny odbiór Michała dotyczą tej konkretnej nowej wersji. Dawny odczyt lub samo potwierdzenie rachunku nie zastępuje T12. Do tego czasu stan najwyżej „gotowe technicznie, czeka na odbiór”.

## 6. Wykonanie po przekazaniu do RKD i ochrona historii

To gotowa kolejność proponowanego wykonania, nie drugi aktywny plan implementacji w laboratorium:

1. Wykonawca RKD odczytuje własną kartę i upoważnienie do realizacji v0.3, sprawdza hashe podstaw i cudze zmiany. Dopisuje zmianę do istniejącej karty; nie rozpoczyna konkurencyjnego przyrostu. Stara karta wskazuje obecnie zakończoną technicznie realizację v0.2 — samo jej odczytanie nie zleca v0.3.
2. TDD: nowy fixture np. `examples/geometry-001-v2.json`, literalne oczekiwania T01/T11/T15, zapis RED → minimalna zmiana core → GREEN. Potem RED odmów nowego formatu T14/T05/T06 i integracji → adapter i raport → GREEN. Chronologię dopasować do zależności kodu, zachować dowody prawdziwego RED, nie wymuszać kolejności rodzącej przypadkowe awarie importu.
3. Regresja raportu i istniejącego strażnika według aktualnego RKD. Uruchomić mutacje na kopii; nie traktować starych logów jako wyniku nowego kodu.
4. Nowe dane/dowody np. `evidence/geometry-001-v2/`: wejście, CSV, polecenia, logi, identyfikacja badanej wersji, mapowanie przypadków na testy, ograniczenia. Zachować wcześniejszy `evidence/geometry-001/`, stary fixture i przegląd jako historię. Nie nadpisywać starego CSV ani logów. Przy następnym odtworzeniu starej wersji używać jej kodu/patcha i wejścia, nie nowego CLI.
5. Ocena poprawności zmiany i odczyt operatora po przedstawieniu rzeczywistego rezultatu. Uwzględnić zmianę `kind`/wyrażeń, stare odmowy, wrażliwość wzoru i dowody. Decyzja o konkretnym odrębnym przeglądzie przy przekazaniu; nie przypisywać go jako wykonanego.

Nie dodajemy równoległej implementacji w iso-template-agent ani narzędzia migracji danych. Tutaj kontrakt i obserwacja procesu; w RKD kod, testy i ich dowody. Commit/push nie są zlecone. Źródła chronione i DEC bez zmian.

## 7. Decyzje techniczne autora i stan sprawdzenia

Decyzje agenta, 2026-11-09:

- Zmianę utrwalam jako jeden dokument różnic do przypiętej v0.2; unikamy nadpisania historii i kopiowania niezmienionych reguł. To kompletna podstawa v0.3 tylko **razem** ze wskazaną v0.2.
- Schema2, dotychczasowy profile_id i ponowne użycie `top_back_gap`: zmienia się kierunek danych, nie tożsamość konstrukcji i wielkości fizycznej.
- Odrzucenie schematu1 przed sprawdzaniem nowych pól dimensions zapobiega fałszywej sugestii, że stary plik jest tylko niekompletnym nowym plikiem.
- Bez migratora i obsługi dwóch wersji w nowym CLI: jeden ograniczony pilot nie uzasadnia tego kosztu. Odtwarzanie historii zapewniają stare źródła i dowody.

Przygotowanie tego kontraktu nie uruchamia testów nowego produktu. Wyniki kontroli dokumentacyjnej i rachunku zapisano w A-30 / rejestrze wykonania §8.8 [mapy](coverage-map.md#88-rejestr-zmian-i-wykonania).


Kontrola autora 2026-11-09: SHA-256 bazy v0.2 i wymagań RKD zgodne z §1; parsowanie JSON potwierdziło5 kluczy głównych,12 wymiarów, dokładnie jedną wymianę pola i schema2. Rachunek dziesiętny:13/13 nominalnych wyników oraz6/6 wariantów, każdy porównany we wszystkich13 pozycjach. Długi literal q pozostaje różny od1 w Decimal, a float gubi różnicę. Cztery lokalne cele linków istnieją, bloki kodu zamknięte; poprawiono kotwicę do rejestru. Kontrola odmów i mapowania T jest przeglądem statycznym autora; nie uruchomiono produktu v0.3, testów T01–T15 ani mutacji. Bez odrębnej recenzji i odbioru.

Kontrole zapisu po przygotowaniu pakietu: `make check` — 0 błędów, 2 istniejące ostrzeżenia W1 (MIG-01/MIG-02); `git diff --check` — bez błędów. Bez commita i zmian w RKD.
