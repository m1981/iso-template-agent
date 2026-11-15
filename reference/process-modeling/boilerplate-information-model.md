# Model informacji i źródeł pierwszej dostawy boilerplate’u

2026-11-10 · A-43 · **wersja 2** etapu 2 z [§11.2 przekazania](process-tool-handoff.md#112-zależności-i-wyniki-etapów). **Model logiczny: znaczenie informacji, źródła, relacje i stany. Nie format plików, schemat danych, reguły walidatora ani implementacja.** v2 koryguje v1 według [recenzji A-42](boilerplate-information-model-review.md) (M1–M4); rozliczenie w §7. v1 (A-41): SHA-256 `a03a7830051e53fcbf5ba928a293b19bdede4d272e0d0ba90a4e3d90a76eac73`, zachowana w [migawce](evidence/boilerplate-information-model-v1.md).

Podstawa: [karta pierwszej dostawy v2](boilerplate-first-delivery-card.md), SHA-256 `24cf42338ccefb0cd73fe4ea69e1e4acda872404af0ba304074ad7bc208e00e0`, przyjęta jako podstawa dalszego projektowania ([zapis decyzji](../../project/decisions.md#decyzja-przyjęcia-karty-pierwszej-dostawy-boilerplateu--2026-11-10)). Pojęcia i klucze w nawiasach pochodzą ze [słownika §12.2](process-tool-handoff.md#122-węzły--wspólny-słownik-do-obu-map). Nie tworzę nowego słownika ani schematu identyfikatorów.

**Podział dokumentów:**
- karta określa zakres, gwarancję i scenariusze przyjęte jako kryteria;
- ten model określa znaczenie informacji;
- reguły operacyjne są w [projekcie kontraktu etapu 3](boilerplate-control-contract.md).

Model nie powtarza reguł karty ani kontraktu, tylko do nich odsyła.

## 1. Osie opisu

Każdą informację opisują trzy osobne osie, zamiast jednej „klasy mocy” z v1 ([§12.6 przekazania](process-tool-handoff.md#126-wspólne-reguły-interpretacji-i-granice-mechanizacji)):

| Oś | Pytanie | Wartości |
| --- | --- | --- |
| **Rola informacji** | Czym ta informacja jest? | **treść normatywna** (co ma obowiązywać), **plan** (zamiar), **zapis zdarzenia** (co się wydarzyło; nie edytujemy, najwyżej dopisujemy nowy zapis), **odniesienie** (wskazuje inną informację lub jej rewizję), **prezentacja** (pokazuje inne źródła, bez własnych faktów), **narzędzie** |
| **Stan** | Na jakim etapie jest ten konkretny rekord? | Tylko jeśli rodzaj go ma; wartości są właściwe dla danego wiersza §3 |
| **Obowiązywanie** | Czy i od kiedy to wiąże? | Tylko treść normatywna i zlecenie; reguła w §2 |

**Nośnik to nie rola.** Każda trwała informacja leży w jakimś pliku, czyli produkcie pracy (WP). Dokument wymagań jest produktem pracy, a wymaganie w nim to treść normatywna. Nie klasyfikujemy tego samego elementu do dwóch sprzecznych kategorii.

## 2. Decyzja, przyjęcie i obowiązywanie

**Sprawa do decyzji i rozstrzygnięcie to różne informacje.** Mogą jednak leżeć w jednym wpisie rejestru.

- **Sprawa do decyzji** (pytanie agenta). Zawiera: przedmiot i jego rewizję, co blokuje, propozycję. Stan `open` albo `closed`. Zamyka ją rozstrzygnięcie albo wycofanie pytania.
- **Rozstrzygnięcie operatora.** Zapis zdarzenia: cytat operatora, data, przedmiot i rewizja, **rodzaj** (`accept`, `reject`, `defer` albo wybór wariantu) oraz zakres. Nie ma stanu; nie edytujemy go.

**Wyprowadzenie statusu treści normatywnej.** To reguła znaczenia: stosuje ją operator lub agent przy odczycie. Nie jest zleceniem automatycznego silnika zgód.

1. Rewizja jest **przyjęta**, jeśli istnieje rozstrzygnięcie rodzaju `accept` wskazujące tę rewizję. `reject` i `defer` nigdy nie nadają przyjęcia.
2. Rewizja **obowiązuje teraz**, jeśli jest przyjęta i nie zastąpiło jej późniejsze przyjęcie innej rewizji tego samego przedmiotu ani wycofanie przez operatora.
3. Przyjęcie zastąpionej rewizji pozostaje faktem historycznym. Nie zmienia się ani nie znika.

| Przebieg (polityka P0 obowiązuje) | P0 | P1 |
| --- | --- | --- |
| Operator: `reject` dla P1 | przyjęta, obowiązuje | nieprzyjęta |
| Operator: `accept` dla P1 | przyjęta historycznie, nie obowiązuje | przyjęta, obowiązuje |
| Później `accept` dla P2 | przyjęta historycznie | przyjęta historycznie, nie obowiązuje |

**Zlecenie** jest zapisem zdarzenia (cytat i źródło upoważnienia) i nie zmienia się. Bieżący stan jego zastosowania to osobna informacja:

| Stan | Kto i na jakiej podstawie |
| --- | --- |
| `active` | od zapisu zlecenia |
| `completed` | agent, gdy zakończył pracę i złożył meldunek. **To nie odbiór** |
| `superseded` | gdy operator wydał nowe zlecenie, które je zastępuje. Nowe zlecenie wskazuje stare, a treść starego zostaje |
| `withdrawn` | tylko na słowo operatora |

Odbiór wyniku pracy to osobne rozstrzygnięcie operatora rodzaju `accept`, którego przedmiotem jest ten wynik.

## 3. Rodzaje informacji

Kolumna „Właściciel” podaje, kto zapisuje i kto zatwierdza. Wiersze nie oznaczają osobnych encji, plików ani rejestrów. Specjalizacje są wskazane jawnie.

| Rodzaj (klucz) | Rola | Cel | Zakres | Źródło kanoniczne | Właściciel | Stan | Obowiązywanie | Relacje |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Cel i zakres projektu** (C, J) | treść normatywna | Po co jest projekt i czego dotyczy | projekt | jeden dokument projektu | agent redaguje; operator przyjmuje | — | wg §2 | ← rozstrzygnięcie wskazuje rewizję |
| **Zlecenie** (M) | zapis zdarzenia | Co agent ma zrobić i w jakich granicach | jedna praca: zadanie albo pakiet | wpis w rejestrze decyzji i zleceń | agent zapisuje słowa operatora | stan zastosowania wg §2 | upoważnia, gdy `active` | → projekt; → zastępowane zlecenie |
| **Sprawa do decyzji i rozstrzygnięcie** (DEC) | sprawa: plan; rozstrzygnięcie: zapis zdarzenia | Pytanie agenta i odpowiedź operatora | jeden przedmiot w jednej rewizji | wpis w tym samym rejestrze | agent zapisuje; operator rozstrzyga | sprawa: `open`/`closed`; rozstrzygnięcie: brak | rozstrzygnięcie nadaje przyjęcie wg §2 | → przedmiot i rewizja; rozstrzygnięcie → sprawa |
| **Plan i zadanie** (I, T) | plan | Zamierzone prace, kolejność, następny krok | projekt | jeden plan projektu | agent w mandacie; zmiana zakresu lub kolejności wymaga rozstrzygnięcia | zadanie: `planned`, `in_progress`, `blocked`, `completed`. To deklaracja agenta, nie dowód | — | zadanie → zlecenie; `blocked` → przyczyna |
| **Wymaganie i kryterium** (W) | treść normatywna | Oczekiwana właściwość i sposób oceny | produkt | specyfikacja projektu | agent redaguje; przyjęcie i zmiana przyjętego → operator (karta Z5b, S2.7) | — | wg §2 | → cel; ← rozstrzygnięcie |
| **Produkt pracy** (WP) | nośnik, nie rola | Plik zawierający kod, dokument lub dane | projekt albo pakiet | plik w miejscu dozwolonym przez obowiązującą politykę | agent | — | — | rodzaj i zakres ze ścieżki albo deklaracji (karta §4.1); → pakiet przez położenie albo deklarację |
| **Wynik sprawdzenia** (RUN, EV) | zapis zdarzenia | Co sprawdzono, na jakiej podstawie, z jakim wynikiem | jedno wykonanie | zapisy wykonania | agent lub narzędzie | wynik `pass`, `fail`, `inconclusive`; awaria wykonania osobno (A-19) | — | → zadanie albo pakiet; → badane rewizje i kryterium |
| **Wynik kontroli miejsc** — specjalizacja wyniku sprawdzenia | zapis zdarzenia | Co pokazał walidator albo że go nie uruchomiono | jedno uruchomienie na stanie katalogu roboczego | **zapisy wykonania** (decyzja „zapis kontroli”, przyjęta) | agent zapisuje; walidator tylko wypisuje wynik | wynik `pass`, `fail`, `incomplete`, `error` albo „nie uruchomiono” | — | → podstawa polityki; → stan kandydata; → wersja walidatora; → zlecenie |
| **Polityka artefaktów** (POL z TYPE) | treść normatywna | Rodzaje, reguły ścieżek, źródła kanoniczne, pakiety, wyjątki | projekt | jeden plik polityki. Jego bieżąca treść to **kandydat** | agent proponuje; operator przyjmuje | — | wg §2; rewizja obowiązująca to **podstawa** | — |
| **Podstawa polityki** (BASE) | odniesienie | Która przyjęta rewizja polityki służy do kontroli | projekt | jedno odniesienie do niezmiennej rewizji | agent zapisuje po rozstrzygnięciu `accept` | brak odniesienia = `POLICY_BASIS_MISSING` | wskazuje, nie ustanawia. Musi wskazywać rewizję obowiązującą wg §2; walidator tego nie sprawdza | → rewizja polityki; → rozstrzygnięcie |
| **Instrukcja agenta i kolejność startu** (REG; Z4, Z5) | treść normatywna | Gdzie zapisywać, autonomia i eskalacja, meldunek, start | projekt | jeden plik instrukcji, dostarczany przez boilerplate | boilerplate dostarcza; zmiana w projekcie → operator | — | wg §2 | → polityka (odsyła, nie powtarza) |
| **Walidator** (K) | narzędzie | Sprawdzenie jawnych warunków miejsc | wersja boilerplate’u | kod boilerplate’u | produkt boilerplate’u, nie projektu | wersja | — | uruchomienie daje wynik kontroli miejsc |
| **Pakiet próby** (X) | opis: zapis zdarzenia (cel, rodzaj, zlecenie) i plan (stan) | Granica eksperymentu, demo lub lekcji | jeden pakiet | jeden opis w katalogu pakietu | agent | `open`, `closed` (deklaracja agenta); wniosek jest propozycją | wniosek wiąże dopiero po przyjęciu wg §2, gdy zmienia ustalenie | → zlecenie; ← produkty pracy |
| **Punkt wznowienia** | odniesienie | Wejście dla nowej sesji | projekt | jedno miejsce | agent na końcu pracy | — | — | → aktywne zlecenie; → bieżące zadania; → otwarte sprawy; → ostatni wynik kontroli miejsc |
| **Meldunek zakończenia** | prezentacja | Pokazanie operatorowi wyniku pracy i kontroli | jedna praca | brak: to wiadomość, nie źródło | agent | — | — | → zapis wyniku kontroli miejsc; → zlecenie |

**Specjalizacje i prezentacje.**
- Wynik kontroli miejsc jest wynikiem sprawdzenia.
- Tekst wypisany przez walidator i meldunek są prezentacjami tego zapisu.
- Kandydat i podstawa to role rewizji tej samej polityki.
- Sprawa do decyzji i rozstrzygnięcie mogą leżeć w jednym wpisie.

## 4. Jedno źródło i przejście scenariuszy

| Możliwy duplikat lub luka | Rozstrzygnięcie |
| --- | --- |
| Zlecenie streszczone w punkcie wznowienia | Punkt wznowienia tylko odsyła. Aktywność wynika ze stanu zlecenia (S3.2) |
| Reguły miejsc w instrukcji i w polityce | Instrukcja odsyła do polityki |
| Stan zadania i wynik sprawdzenia | Różne pytania: deklaracja agenta kontra fakt sprawdzenia. `completed` nie oznacza `pass` |
| Wynik kontroli tylko w rozmowie (luka v1) | Zapis w zapisach wykonania, a meldunek go pokazuje (§3, decyzja §5) |
| Karta, model i kontrakt | Karta: zakres i kryteria. Model: znaczenie. Kontrakt: reguły operacyjne. Przy sprzeczności obowiązuje przyjęta karta, dopóki operator nie rozstrzygnie inaczej |

„Nie znalazłem dwóch źródeł” to wynik przeglądu tej tabeli, nie dowód kompletności modelu.

| Scenariusze karty | Rodzaje informacji |
| --- | --- |
| S1.1–S1.6 | zlecenie, plan, produkt pracy, wynik sprawdzenia, polityka, podstawa, wynik kontroli miejsc |
| S2.1–S2.7 | pakiet, zlecenie, produkt pracy, wymaganie, sprawa i rozstrzygnięcie, instrukcja. S2.3 nie ma danych wskazujących pakiet, więc model nie zawiera informacji do wykrycia; to jawna granica |
| S3.1–S3.4 | punkt wznowienia, zlecenie, sprawa, plan, cel, wynik kontroli miejsc, meldunek. Nowa sesja odczytuje ostatnią kontrolę z repozytorium, bez historii rozmowy |
| S4.1–S4.5 | polityka (kandydat i podstawa), rozstrzygnięcie, wynik kontroli miejsc. Granica wersji P0/P1 wg §2 |

## 5. „Widok stanu” w karcie — interpretacja do decyzji

**Obserwacja:** karta §6 ma wiersz „Wynik walidacji, widok stanu | generowane | narzędzie”. Zakres Z1–Z5 nie zawiera generatora widoku stanu. Karta Z4 i §6 wskazują, że punkt wznowienia utrzymuje agent, więc nie jest generowany.

**Proponowana interpretacja** [P, objaśnienie]: „widok stanu” w pierwszej dostawie oznacza tekstowy wynik walidatora (stan miejsc i polityki) oraz punkt wznowienia (stan pracy, utrzymywany przez agenta). Nie powstaje osobny generator mapy ani raportu stanu.

**Wpływ:**
- Z1–Z5 i S1–S4 pozostają bez zmian;
- kontrakt nie zawiera reguł generatora;
- jeśli operator rozumiał §6 jako zapowiedź generowanego widoku pracy, ta interpretacja zawęża przyjętą kartę.

Nie umiem rozstrzygnąć tego z samego tekstu, dlatego to **decyzja operatora** (decyzja „widok stanu” w [rejestrze](../../project/decisions.md#doprecyzowanie-karty-boilerplateu-widok-stanu-i-zapis-kontroli--2026-11-15)). Do czasu decyzji kontrakt nie ustanawia wyłączenia.

**Trwały zapis wyniku kontroli** (§3) także wykracza poza dosłowny tekst karty. Karta w §6 nazywa wynik walidacji „generowanym”, a Z5c wymaga tylko meldunku. Zapis dodaje agentowi obowiązek i zmienia kryteria. Dlatego to **decyzja operatora** (decyzja „zapis kontroli” w tym samym miejscu). Do czasu decyzji reguły kontraktu, które od niej zależą, są oznaczone jako warunkowe.

**Stan decyzji (2026-11-15):** obie decyzje przyjęte przez Michała („d1-d2 tak”); zapis w rejestrze.

## 6. Granica wersji

Wynik kontroli miejsc przy podstawie P0 opisuje tylko P0. Po przyjęciu P1 i zapisie nowej podstawy stary wynik pozostaje faktem o P0 i nie zalicza P1. Tak samo wynik sprawdzenia zadania wskazuje badaną rewizję wymagania. W tej dostawie to zasada odczytu, a nie funkcja walidatora (P3 jest poza zakresem, karta §7).

## 7. Rozliczenie recenzji A-42 (v1 → v2)

| Uwaga | Co zmieniono | Gdzie |
| --- | --- | --- |
| **M1** — rozstrzygnięcie a przyjęcie | Sprawa do decyzji oddzielona od rozstrzygnięcia; rodzaj rozstrzygnięcia; przyjęcie tylko przez `accept`; obowiązywanie odróżnione od historycznego przyjęcia; przebieg odmowy, przyjęcia i zastąpienia. Stan zlecenia: `completed` nadaje agent i nie jest odbiorem; zastąpienie zachowuje treść | §2, §3 |
| **M2** — trwały zapis wyniku kontroli | Wynik kontroli miejsc jako specjalizacja wyniku sprawdzenia w zapisach wykonania. Meldunek i wypisany tekst to prezentacje. Zmiana zakresu przedstawiona do decyzji „zapis kontroli”; szczegóły w kontrakcie jako reguły warunkowe | §3, §4, §5 |
| **M3** — mieszające się klasy | Trzy osie: rola, stan, obowiązywanie. Produkt pracy jako nośnik, nie rola. Jawne specjalizacje i prezentacje | §1, §3 |
| **M4** — „widok stanu” | Interpretacja z wpływem na Z1–Z5 i S1–S4, przedstawiona do decyzji „widok stanu”. Usunięto z v1 polecenie zapisania wyłączenia | §5 |
| Lista spraw dla etapu 3 z v1 §6 | Przeniesiona do rozliczenia w kontrakcie, bez powtarzania tutaj | [kontrakt §6](boilerplate-control-contract.md#6-rozliczenie-spraw-przekazanych-do-etapu-3) |

Przegląd autora wobec karty v2, słownika §12.2, A-19 §4 i recenzji A-38, A-40 i A-42. Nie wykonano niezależnej recenzji v2, implementacji ani testów. Kontrole zapisu: Z-131.
