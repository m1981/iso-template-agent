# Model informacji i źródeł pierwszej dostawy boilerplate’u

2026-11-10 · A-41 · etap 2 z [§11.2 przekazania](process-tool-handoff.md#112-zależności-i-wyniki-etapów). **Model logiczny dla przyjętych scenariuszy, nie format plików, schemat danych ani implementacja.** Podstawa: [karta pierwszej dostawy v2](boilerplate-first-delivery-card.md), SHA-256 `24cf42338ccefb0cd73fe4ea69e1e4acda872404af0ba304074ad7bc208e00e0`, przyjęta przez Michała jako podstawa dalszego projektowania (decyzja w [rejestrze](../../project/decisions.md#decyzja-przyjęcia-karty-pierwszej-dostawy-boilerplateu--2026-11-10)). Pojęcia i klucze w nawiasach pochodzą ze [słownika §12.2](process-tool-handoff.md#122-węzły--wspólny-słownik-do-obu-map); nie tworzę nowego słownika ani schematu identyfikatorów.

**Zakres:** tylko informacje potrzebne w scenariuszach S1–S4 oraz w Z1–Z5 karty. Składnię, nośniki, kody wyjścia i kombinacje stanów zostawiam etapowi 3 (§6).

## 1. Zasady odczytu

1. **Jedno źródło kanoniczne na rodzaj informacji i zakres.** Pozostałe miejsca mogą się do niego odwoływać, ale nie powtarzają jego treści.
2. **Relację zapisuje strona zależna**, np. zadanie wskazuje swoje zlecenie. Kierunek odwrotny („jakie zadania ma to zlecenie?”) jest wyliczany, nie utrzymywany ręcznie ([§12.5 przekazania](process-tool-handoff.md#125-strzałki--kontrakt-znaczenia)).
3. **Status ma jedną z pięciu klas mocy.** Wymagany przez §11.2 rozdział instrukcji, propozycji, wykonania i widoku rozbijam na:
   - **ustalenie** — obowiązuje po decyzji operatora,
   - **propozycja** — przygotowana, nieprzyjęta,
   - **zapis faktu** — co się wydarzyło; nie edytujemy go, najwyżej zastępujemy,
   - **produkt pracy** — rezultat pracy,
   - **widok** — prezentacja innych źródeł, bez własnych faktów.
4. **Status „przyjęte” jest wyliczany:** ustalenie obowiązuje w rewizji wskazanej przez rozstrzygniętą decyzję operatora. Nikt nie wpisuje go ręcznie.

## 2. Typy informacji

Kolumna „Właściciel” podaje, kto zapisuje i kto zatwierdza.

| Typ (klucz) | Cel | Zakres | Źródło kanoniczne | Właściciel | Status: klasa · stany | Potrzebne relacje |
| --- | --- | --- | --- | --- | --- | --- |
| **Cel i zakres projektu** (C, J) | Po co jest projekt i czego dotyczy | projekt | jeden dokument projektu | agent redaguje; operator zatwierdza | ustalenie · przyjęte z wyliczenia (zasada 4) | ← decyzja wskazuje rewizję |
| **Zlecenie** (M) | Co agent ma zrobić i w jakich granicach; źródło upoważnienia | jedna praca: zadanie albo pakiet próby | wpis w rejestrze decyzji i zleceń, z cytatem operatora | agent zapisuje słowa operatora; treść pochodzi od operatora | zapis faktu · `active`, `completed`, `superseded`, `withdrawn`. Dwa ostatnie tylko na słowo operatora | → projekt; → zastępowane zlecenie |
| **Decyzja operatora** (DEC) | Rozstrzygnięcie sprawy zastrzeżonej dla operatora | jeden przedmiot w jednej rewizji | wpis w tym samym rejestrze | operator rozstrzyga; agent zapisuje | zapis faktu · `open` (pytanie), `resolved`, `deferred` | → przedmiot i jego rewizja |
| **Plan i zadanie** (I, T) | Zamierzone prace, kolejność, następny krok | projekt | jeden plan projektu | agent w mandacie; zmiana zakresu lub kolejności → decyzja | propozycja/plan · zadanie `planned`, `in_progress`, `blocked`, `completed`. To deklaracja agenta, nie dowód wykonania | zadanie → zlecenie; `blocked` → przyczyna (np. otwarta decyzja) |
| **Wymaganie i kryterium** (W) | Oczekiwana właściwość i sposób jej oceny | produkt | specyfikacja projektu | agent redaguje; zatwierdzenie i zmiana zatwierdzonego → decyzja (Z5b, S2.7) | propozycja → ustalenie (wyliczane) | → cel; ← decyzja wskazuje rewizję |
| **Produkt pracy** (WP) | Rezultat pracy: kod, dokument, dane | projekt albo pakiet próby | plik w miejscu dozwolonym przez politykę | agent | produkt pracy · bez osobnego stanu w tej dostawie | rodzaj i zakres ze ścieżki albo deklaracji (karta §4.1); → pakiet przez położenie albo deklarację; opcjonalnie → zadanie lub wymaganie |
| **Wynik sprawdzenia** (RUN, EV) | Co sprawdzono, na jakiej podstawie, z jakim wynikiem | jedno wykonanie | zapisy wykonania | agent lub narzędzie | zapis faktu · `pass`, `fail`, `inconclusive`; awaria wykonania osobno, nie jako `fail` (A-19) | → zadanie albo pakiet; → badane rewizje i kryterium |
| **Polityka — kandydat** (POL z TYPE) | Rodzaje, reguły ścieżek, źródła kanoniczne, oznaczanie pakietów, wyjątki | projekt | jeden plik polityki; definicje typów są jego częścią | agent proponuje | propozycja, dopóki różni się od podstawy | — |
| **Podstawa polityki** (BASE) | Która rewizja polityki obowiązuje przy kontroli | projekt | jedno odniesienie do niezmiennej rewizji | agent zapisuje po decyzji operatora | ustalenie · brak = `POLICY_BASIS_MISSING` | → rewizja polityki; → decyzja. Walidator nie sprawdza tego związku (karta §4.2) |
| **Instrukcja agenta i kolejność startu** (REG; Z4, Z5) | Gdzie zapisywać, autonomia i eskalacja, meldunek, start sesji | projekt | jeden plik instrukcji, dostarczany przez boilerplate | boilerplate dostarcza; zmiana w projekcie → decyzja | ustalenie | → polityka (odsyła, nie powtarza reguł) |
| **Walidator** (K) | Sprawdzenie jawnych warunków miejsc | wersja boilerplate’u | kod w boilerplacie | produkt boilerplate’u, nie projektu | narzędzie w wersji | uruchomienie jest wykonaniem (RUN) |
| **Wynik walidacji** (EV z K) | Ocena miejsc według podstawy | katalog roboczy w chwili uruchomienia | wynik generowany przez walidator | narzędzie | widok · `pass`, `fail`, `incomplete`, `error` | → podstawa; → stan kandydata (zgodny/różny); → wersja walidatora |
| **Pakiet próby** (X) | Granica eksperymentu, demo lub lekcji | jeden pakiet | jeden opis w katalogu pakietu | agent | ID, cel, rodzaj, zlecenie: zapis faktu · stan `open`/`closed`: deklaracja agenta · wniosek: propozycja | → zlecenie; ← produkty pracy przez położenie albo deklarację; wniosek zmieniający ustalenie → decyzja |
| **Punkt wznowienia** | Wejście dla nowej sesji | projekt | jedno miejsce | agent na końcu pracy | widok utrzymywany ręcznie · tylko odwołania i jedno zdanie stanu; nie ma własnych faktów | → aktywne zlecenie; → bieżące zadania; → otwarte decyzje |
| **Meldunek zakończenia** | Pokazanie operatorowi wyniku pracy i kontroli | jedna praca | wiadomość do operatora, poza repozytorium | agent | widok · wynik walidacji albo `error` albo „nie uruchomiono” z powodem (Z5c) | → wynik walidacji; → zlecenie |

Dwa rodzaje wpisów (zlecenie i decyzja) w jednym rejestrze to jedno źródło na dwa rodzaje informacji, a nie dwa źródła jednej informacji. Rozdzielenie na dwa pliki byłoby dopuszczalne, jeżeli etap 3 wykaże taką potrzebę.

## 3. Sprawdzenie jednego źródła

| Możliwy duplikat | Rozstrzygnięcie w modelu |
| --- | --- |
| Zlecenie streszczone w punkcie wznowienia | Punkt wznowienia tylko wskazuje zlecenie. Która praca jest aktywna, wynika ze stanu zlecenia w rejestrze, nie z treści punktu (S3.2) |
| Reguły miejsc w instrukcji i w polityce | Instrukcja odsyła do polityki; definicje typów są tylko w polityce |
| Stan zadania w planie i wynik sprawdzenia | Odpowiadają na różne pytania: zamiar i deklaracja agenta kontra fakt sprawdzenia. `completed` nie oznacza `pass` |
| Kandydat i podstawa polityki | Dwie rewizje tej samej informacji o różnej roli. Podstawa jest odniesieniem, nie drugą kopią treści |
| Karta v2 §6 i ten model | Model doprecyzowuje §6 i go nie zastępuje. Jedna rozbieżność w §5 |

## 4. Przejście przyjętych scenariuszy

| Scenariusz | Używane typy | Co jest czym |
| --- | --- | --- |
| S1.1–S1.6, zwykłe zadanie i naruszenia | zlecenie, zadanie, produkt pracy, wynik sprawdzenia, polityka, podstawa, wynik walidacji | Zlecenie i wynik sprawdzenia to zapisy faktów; produkt pracy klasyfikowany z jawnych danych; wynik walidacji to widok według podstawy. Duplikat (S1.4) wykrywalny, bo rola kanoniczna jest zadeklarowana w polityce lub w pliku |
| S2.1–S2.5, próba i przynależność | pakiet, zlecenie, produkt pracy (deklaracja), wynik walidacji | Opis pakietu wskazuje zlecenie; plik należy do pakietu tylko przez położenie albo deklarację. S2.3 nie ma danych wskazujących pakiet, więc model nie zawiera informacji pozwalającej to wykryć. To jawna granica |
| S2.6–S2.7, autonomia | produkt pracy, wymaganie, decyzja, instrukcja | Robocza zmiana nie zmienia żadnego ustalenia, więc nie potrzebuje decyzji. Zmiana zatwierdzonego wymagania tworzy nową rewizję, która jest propozycją do czasu decyzji |
| S3.1–S3.2, wznowienie | punkt wznowienia, zlecenie, decyzja, plan, cel | Nowa sesja czyta odwołania i dochodzi do źródeł. Nowszy plik propozycji nie zmienia stanu zlecenia |
| S3.3–S3.4, meldunek | meldunek, wynik walidacji | Meldunek pokazuje wynik albo jego brak. Wynik dotyczy katalogu roboczego w chwili uruchomienia, więc po zmianie plików przestaje go opisywać |
| S4.1–S4.5, polityka | kandydat, podstawa, decyzja, wynik walidacji | Podstawa wskazuje rewizję przyjętą decyzją. Wynik zawsze wskazuje użytą podstawę |

**Granica wersji na przykładzie P0/P1** (ten sam mechanizm co B1/B2 w [§12.7 przekazania](process-tool-handoff.md#127-przejście-przykładów--przegląd-modelu-nie-test-produktu)):
- Wynik walidacji uzyskany przy podstawie P0 opisuje tylko P0.
- Po decyzji przyjmującej P1 i zapisaniu nowej podstawy stary wynik pozostaje faktem o P0. Nie zalicza P1, więc trzeba uruchomić walidator ponownie.
- Tak samo wynik sprawdzenia zadania wskazuje badaną rewizję wymagania. Gdy wymaganie się zmieni, wynik nie przechodzi automatycznie na nową rewizję.

W tej dostawie to zasada odczytu dla agenta i operatora, a nie funkcja walidatora (P3 jest poza zakresem, karta §7).

## 5. Wynik i obserwacja

Każdy element scenariuszy S1–S4 ma typ, źródło kanoniczne, właściciela i klasę mocy. Nie znalazłem dwóch źródeł tej samej informacji.

**Rozbieżność w karcie v2:** §6 wymienia „widok stanu” jako informację generowaną, ale zakres Z1–Z5 nie obejmuje jego generatora. Model nie dodaje tego typu. Stan pracy odczytujemy z planu, zleceń i punktu wznowienia. Wyrównanie tekstu karty wymaga zmiany przyjętej podstawy, więc jej nie edytuję. Etap 3 powinien zapisać to jawnie jako wyłączenie.

## 6. Przekazane do etapu 3

Doprecyzowania recenzenta, zachowane bez rozstrzygania:
- **z [A-38 §3](boilerplate-first-delivery-review.md#3-co-zachować-i-czego-teraz-nie-dokładać):**
  - format deklaracji i identyfikatorów,
  - nakładanie wzorców,
  - wyłączenia build/cache (nie cały `.gitignore`),
  - nieczytelne pliki, błędna polityka, linki symboliczne,
  - kody wyjścia,
  - start pustego projektu,
  - testy na rzeczywiście nowym projekcie;
- **z [A-40 §5](boilerplate-first-delivery-review.md#5-ponowny-odczyt-v2--a-40):**
  - pierwszeństwo wyników przy zbiegu stanów,
  - rozdział testu `pass` od osądu w S2.3,
  - zakres ponownej walidacji bez pętli meldunków.

Nowe sprawy z tego modelu:
- nośnik odniesienia do podstawy polityki;
- czy wynik walidacji ma trwały zapis w repozytorium. [P] Nie w pierwszej dostawie: wynik jest widokiem w meldunku, a próbę oceniamy z zapisu rozmowy;
- zapis „widoku stanu” jako wyłączenia (§5);
- format wpisu zlecenia i jego stanów w rejestrze.

## 7. Wykonanie i granice

Przegląd autora wobec karty v2, słownika §12.2, A-19 §4 i recenzji A-38/A-40. Nie wykonano niezależnej recenzji, diagramu ERD (opcjonalny w §11.2, pominięty jako zbędny dla tego zakresu), implementacji ani testów. Kontrole zapisu: Z-129.
