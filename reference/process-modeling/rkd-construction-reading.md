# Przypadek 001 — odtworzenie konstrukcji i wymiarów

2026-11-09 · A-29 · analiza źródeł i obrazów, nie nowa decyzja konstrukcyjna ani dopuszczenie do produkcji.

**Wniosek:** można samodzielnie wyprowadzić nominalną geometrię korpusu, pleców i rowków. Folder zawiera jednak kilka konfiguracji, a nie jeden kompletny wzorzec. Rozmiary frontów, półek i dane produkcyjne trzeba odróżnić od geometrii już ustalonej. Zgodność pojedynczej liczby z oczekiwaniem nie wystarcza: trzeba zachować bazy pomiarowe i powiązane położenia.

## 1. Co rzeczywiście sprawdzono i jaką moc mają źródła

- Przeczytano cały [opis przypadku](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/przypadek-001-parametry.md), [rejestr pytań](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/rkd-rejestr-pytan.md), zasady źródłowego repozytorium i [README materiałów](../../../cabinetry-wisdom/references/README.md).
- **Obejrzano wszystkie 36 PNG** oraz **wszystkie 11 stron oryginalnego PDF**, po lokalnym renderowaniu. Pokrycie i identyfikacja ilustracji w §7. Tekst PDF był pomocą; wnioski o wymiarowaniu wynikają z rysunków.
- Porównano z [RKD-wymagania.md, DEC-54–63](../../../rkd/RKD-wymagania.md). To podstawa oczekiwanej konstrukcji. DEC-59 rozstrzyga wcześniejszą niepewność pionowej bazy HDF z DEC-57. Późniejsze odpowiedzi o półkach mają zapis w materiale przypadku/rejestrze; ich status omówiono osobno.
- Wykonano rachunek nominalnych zależności. **Nie** uruchamiano konfiguratorów, testów produktu, maszyn ani konwersji DWG. Nie odtwarzano binarnych DWG i nie potwierdzano wierności istniejących konwersji DXF. PDF nie dostarcza pełnego położenia każdego elementu w złożeniu.

Rozróżnienia stosowane poniżej: **ustalenie** = wskazana decyzja; **obserwacja** = odczyt konkretnego rysunku/ekranu; **wyprowadzenie** = rachunek z jawnych przesłanek; **otwarte** = materiał nie wystarcza do rozstrzygnięcia. Odczyt ustawienia w Blum/Rozpis nie ustanawia standardu RKD. Kolumna „tak” w tabeli rekomendacji nie jest odpowiedzią Michała.

## 2. Jak szafka jest zbudowana

To górna szafka z dwoma frontami i dwiema półkami. Gotowy korpus ma **600 szerokości × 1000 wysokości × 320 głębokości**, bez frontów i wystających okuć. Płyta korpusu ma 18 mm. Boki biegną przez całą wysokość; górna i dolna pozioma płyta, czyli wieńce, mieszczą się **między bokami**. Dolny wieniec jest pełnej głębokości; górny jest krótszy. [DEC-54–57, DEC-59–60; obrazy 31 i 36; PDF s. 1–7.]

Plecy nie są płytą przybitą na zewnątrz. HDF 3 mm **wsuwa się od góry** w rowki w obu bokach i dolnym wieńcu. Górny wieniec nie zamyka tej drogi rowkiem: kończy się przed HDF. HDF opiera się na dnie dolnego rowka. Pozycję w głębokości utrzymuje przyjęte bazowanie i mocowanie; sam luźniejszy rowek tego nie gwarantuje. U góry przyjęto wkręty przez HDF do wieńca, z twardymi dystansami 1 mm; szczegóły mocowania pozostają otwarte. [DEC-56–63; obraz 12 pokazuje wyłączony rowek górny i włączone pozostałe.]

**Trzy różne wielkości, których nie wolno zlać:** rowek ma 4 mm szerokości w kierunku przód–tył, 9 mm głębokości wejścia w materiał boku/dna, a jego ściany leżą 20 i 16 mm od tylnej krawędzi. Pole Rozpis „Głębokość wręgu GWR = 21” nie oznacza wyfrezowania 21 mm w płycie 18 mm. Nazwy pól różnych narzędzi nie definiują wspólnej bazy. [DEC-57–62; PDF s. 2, 4, 6; obraz 36.]

### Bazy do odtworzenia geometrii

Poniższy układ to **pomocniczy opis analityczny**, nie zatwierdzony układ eksportu CNC: `x` od lewego boku, `y` od przedniej płaszczyzny korpusu ku ścianie, `z` od spodu ku górze. Wymiary w mm.

| Element / granica | Położenie nominalne | Skąd wynika |
| --- | --- | --- |
| Boki i światło między nimi | boki x = 0–18 i 582–600; światło 18–582 | 600 − 2 × 18 = 564 |
| Dolny wieniec | z = 0–18; głębokość y = 0–320 | DEC-59; pełne dno G-K1, PDF s. 2–3 |
| Boczne dna rowków | x = 9 i 591 | 9 mm zagłębienia od obu wewnętrznych powierzchni boków |
| Boczne krawędzie HDF | x = 10 i 590 | po 1 mm luzu do dna osadzenia |
| Dolna i górna krawędź HDF | z = 9 i 998 | dolny rowek 18 − 9; od góry korpusu 1000 − 2 |
| Plecy HDF | y = 300–303 | 320 − 20; następnie grubość 3 |
| Rowki na HDF | y = 300–304 | szerokość 4; HDF przy ścianie rowka bliższej frontowi |
| Górny wieniec w głębokości | y = 0–299 | zadana gotowa głębokość i licowanie przodu, DEC-60 |

Schemat w kierunku przód–tył, **bez skali**:

```text
przód korpusu                                   tył korpusu
0                         299  300       303 304            320
|---- górny wieniec --------| 1 |-- HDF 3 --|                 |
                               |---- rowek 4 --|            |
                                           | 1 |            |
                      przerwa przed HDF    luz za HDF
```

To dwa różne luzy 1 mm: przerwa między wieńcem a HDF i luz wewnątrz rowka za HDF. Nie dodajemy ich do siebie jako jednej szczeliny. Za tylną powierzchnią HDF do tylnej płaszczyzny korpusu pozostaje 17 mm. To odległość geometryczna, nie dowód wystarczającego miejsca dla każdego okucia.

## 3. Wymiary, które mogę wyprowadzić

**Nominalne wymiary gotowej geometrii; nie lista surowych formatek do piły.** Przy HDF podano prostokąt przed wycięciami na zawieszki.

| Część / wielkość | Ilość i wynik | Wyprowadzenie / podstawa |
| --- | --- | --- |
| Boki | 2 × **1000 × 320 × 18** | pełna wysokość i głębokość korpusu; DEC-54–55, 62, PDF s. 4–7 |
| Dolny wieniec | 1 × **564 × 320 × 18** | szerokość 600 − 18 − 18; pełna głębokość w G-K1; PDF s. 2–3, obraz 36 |
| Górny wieniec | 1 × **564 × 299 × 18** | ta sama rozpiętość między bokami; głębokość **zadana** DEC-60 |
| HDF, wysokość × szerokość × grubość | 1 × **989 × 580 × 3** | wysokość (1000 − 2) − (18 − 9); szerokość 564 + 2 × 9 − 2 × 1 |
| Światło między bokami | **564** | 600 − 2 × 18 |
| Przerwa wieńca do HDF | **1** | (320 − 20) − 299 |

Nie wyliczam „299” z samych wymiarów 600/1000/320. Najpierw przyjęto konstrukcję, położenie pleców i głębokość wieńca. Potem można sprawdzić ich zgodność. Równoważne zapisanie 299 = 320 − 20 − 1 nie zmienia faktu, że offset i przerwa są **wyborami konstrukcyjnymi**, a nie uniwersalnymi prawami dla wszystkich szafek.

### Półki — znana reguła, rozbieżne wzorce

W materiale przypadku §0c.4 i rejestrze „Rozstrzygnięte” jest zapisana odpowiedź P12/D5: **562 × 278 × 18**. Reguła opisana przy tej odpowiedzi:

- szerokość: 564 − 1 − 1 = **562** (luz po obu stronach);
- głębokość: 300 − 20 − 2 = **278** (20 mm cofnięcia przodu, 2 mm odstępu do wewnętrznej powierzchni HDF).

To nie liczby odczytane ze wzorca: PDF s. 9 ma **564 × 300**, a Rozpis na obrazie 33 ma **564 × 279**. Zatwierdzenie D5 nie oznacza zgody na odstępstwo wzorca D14. Późniejsze „półki na razie pomijamy” ma niejednoznaczny zakres; nie usuwa automatycznie dwóch półek z DEC-54. Nie przeniesiono tu niczego do profilu ani nie rozszerzono pilota o półki. Regułę wymiarową rozumiem; wzorzec i moment wykonania tej części pozostają do domknięcia przed pracą nad półkami.

### Fronty — umiem obliczyć wynik po wskazaniu szczelin

Dla dwóch równych nakładanych skrzydeł bez dodatkowych nadłożeń:

```text
wysokość frontu = H − szczelina górna − szczelina dolna
szerokość jednego frontu = (W − szczelina lewa − szczelina prawa − środkowa) / 2
```

Blum: szczeliny 8/0 pionowo oraz 2/2/3 poziomo dają **992 × 296,5**, co potwierdzają obraz 13 i PDF s. 10–11. To odczyt konfiguracji, nie decyzja o jej przyjęciu.

Rozpis: obraz 34 wyjaśnia wysokość **994 = 1000 − 3 − 3** przy N = 0; N wydłuża front w dół, nie rozkłada nadłożenia symetrycznie. Obraz 32 podaje szerokość **296**. Wynika z tego tylko suma pomniejszeń 600 − 2 × 296 = **8**; nie wynika podział tej sumy na trzy szczeliny. Nie dopisuję takiego podziału. D8/P30 pozostają otwarte.

## 4. Co konkretnie ujawniło porównanie obrazów z opisem

| Ustalenie | Dowód | Konsekwencja |
| --- | --- | --- |
| **Kilka konstrukcji w jednym folderze** | Obraz 02: plecy nakładane 1000 × 700; 08: rowki także w górnym wieńcu, HDF 988 × 688; 12: brak górnego rowka, HDF 989 × 580 | Nie wolno łączyć ustawień z tych ekranów. Starsze §1–8 opisu nie są aktualnym stanem całego przypadku |
| **299 nie dowodzi zachowania wymaganej przerwy** | PDF s. 1: wieniec 300; obrazy 14/28: wieniec 299; obraz 26: engagement pleców 21 i głębokość wewnętrzna 299; opis §0d wiąże tę zmianę | Przy takim przesunięciu HDF zaczyna się na 299, więc 299 − 299 = 0. Uzyskano oczekiwaną długość wieńca kosztem innego położenia pleców. Obrazy nie dowodzą, że Blum nie ma żadnej innej możliwości ustawienia |
| **Szerokość i wysokość samej płyty HDF nie ustalają jej pozycji w złożeniu** | PDF s. 8: 989 × 580 × 3; obraz 12: jedno wspólne „Back cut on all sides = 1” | Nie potwierdzono z tych źródeł tezy, że eksport umieszcza HDF dokładnie z = 9–998. Wymagane osadzenie wynika z DEC-59; pełny pomiar pozycji w modelu byłby osobnym sprawdzeniem |
| **Błąd opisu puszki zawiasu** | Opis §0.2 / §0b.1 mówi o krawędzi puszki 22,5 od krawędzi. PDF s. 10–11 wymiaruje **oś** Ø35 na 22,5; obraz 03 ma TB = 5 | Krawędź otworu jest 22,5 − 35/2 = **5 mm** od krawędzi drzwi. Nie wolno z błędnego zdania zrobić reguły wiercenia |
| **Brak kontrolowanej próby netto/brutto** | Obraz 30 pokazuje „bez okleiny”; 33 — liczby i okleinę 1,0. Opis §0e.4 porównuje potem korpus o zamienionych W/H i zmienionych materiałach | Twierdzenie „przełącznik nie zmienia wymiarów” nie jest wykazane. Obraz 33 nie wystarcza do przyjęcia wymiarów do cięcia zgodnych z wymaganym gotowym korpusem |

Zgodność kilku wyników Rozpis z rachunkiem DEC jest przydatnym porównaniem, lecz nie dowodzi pełnej zgodności baz, wszystkich obróbek ani trybu uwzględnienia obrzeży. W szczególności GWR = 21 i wynik wieńca 299 nie dowodzą położenia HDF na 300; ilustracja 36 nie ma potrzebnych szczegółowych wymiarów.

## 5. Obróbki: co widać, a czego nie wolno dopowiedzieć

| Obszar | Odczyt oryginalnego PDF | Znaczenie i granica |
| --- | --- | --- |
| Rowki w bokach i dnie | s. 2, 4, 6: szerokość 4, zagłębienie 9, tylna ściana 16 od tyłu | Zgodne z nominalnymi ścianami 300/304 przy D = 320. Głębokość i szerokość rowka to różne osie |
| Złącza wieńców z bokami | s. 1, 3: Ø8/gł.28, środki 25 i 275 od przodu, w połowie grubości 18; s. 5, 7: Ø8/gł.14 i Ø5/gł.14 | Rozstawy można odczytać, ale nie ustalają typu wybranego złącza. Ø5/gł.14 w płycie18 nie jest otworem przelotowym |
| Prowadniki zawiasów | s. 4, 6: Ø5/gł.11,5; położenia 80 i 912 od spodu, para 20/52 od przodu | Nie zastępować automatycznie linią37 tylko dlatego, że gdzie indziej użyto System32 |
| Podpórki półek | s. 4, 6: Ø5/gł.12; wysokości326,5/639,5; położenia37/263 od przodu | Dwie wysokości w tym eksporcie, nie kompletny rząd regulacji co32. Parametry podpórki i jej wpływ na poziom powierzchni półki nie są tu zweryfikowane |
| Zawieszki | s. 4, 6: Ø2,5/gł.3, 51 od góry, 34/66 od tyłu | Odczyt otworów nie weryfikuje modelu mocowania, ściany, wkrętów ani nośności |
| HDF pod zawieszki | s. 8: dwa górne wycięcia, każde **50 wzdłuż wysokości × 30 wzdłuż szerokości** | Orientacja wynika z oznaczenia spodu w legendzie; płyta jest narysowana obrócona. To obserwowany kontur, nie przyjęty kompletny wzorzec |
| Puszki zawiasów w drzwiach | s. 10–11: Ø35/gł.13, oś22,5 od bocznej krawędzi, osie80 od dołu i80 od góry frontu992; otworyØ8/gł.13, rozstaw45, przesunięcie9,5 | Rysunki są lustrzane; nie kopiować współrzędnych bez orientacji części. Rozmiar frontu i reguły szczelin muszą pozostać spójne z położeniem prowadników |
| Uchwyty i górne mocowanie HDF | w obejrzanych rysunkach nie ma kompletnego schematu tych operacji | Propozycje D11/D12 nie zastępują zatwierdzenia. Brak operacji ma pozostać widoczny |

Notacja „średnica/głębokość” powyżej opisuje odczyt tych arkuszy. Nie jest propozycją nowego formatu danych RKD.

## 6. Granica samodzielnego wyliczania i dalsze pytania

Potrafię sam wyliczyć zależne wymiary po ustaleniu: układu części, wymiarów zewnętrznych, grubości, baz osadzenia i luzów. Nie potrzebuję pytać Michała o każde odejmowanie. Potrzebuję rozstrzygnięcia, gdy brakująca wartość jest **wyborem konstrukcji**, a nie skutkiem istniejącej reguły.

| Kiedy potrzebne | Otwarte / następny krok | Właściciel |
| --- | --- | --- |
| Przed listą cięć | Oklejenie konkretnych krawędzi, grubości, naddatki i znaczenie netto/brutto. Agent przygotowuje porównanie tego samego wejścia, operator wybiera standard obrzeży | Agent → Michał, OQ-09 / D13 |
| Przed frontami | Ujednolicić szczeliny i wyjaśnić szerokość296 w Rozpis. Nie wybierać arbitralnie między992 a994 | Agent → Michał, D8 / P30 |
| Przed półkami | Włączyć odpowiedź D5 do właściwej podstawy i rozstrzygnąć rozbieżność wzorca oraz zakres odłożenia pracy | Agent → Michał, D14 / T6 |
| Przed kompletnym wierceniem | Typ złącza, uchwyty, szczegóły mocowania HDF, kompletność i wiarygodność wzorców | Agent przygotowuje dane; Michał rozstrzyga wybory, OQ-16 / OQ-18 |
| Przed produkcją | Tolerancje, rzeczywiste materiały/okucia i technologia, odpowiednie sprawdzenie wykonania i mocowania | Właściwa ocena wykonawcza i decyzja Michała; nie realizowano w A-29 |

Nie dokładamy teraz tych tematów do ograniczonego pilota raportu geometrycznego. Nie zmieniono RKD, cabinetry-wisdom ani przypiętego kontraktu v0.2. T12/G06 pozostaje otwarte: ta analiza objaśnia geometrię operatorowi, a więc późniejszego odczytu nie należy opisywać jako próby całkowicie bez podpowiedzi. Nadal można osobno ocenić użyteczność raportu po wyjaśnieniu.

## 7. Pokrycie obrazów i identyfikacja odczytu

Poniższe numery odnoszą się do prefiksów nazw plików w [screenshots/](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/screenshots/). Każdy wymieniony obraz obejrzano, nie tylko wyszukano po nazwie.

Najkrótsza ścieżka wizualna: [36 — układ G-K1](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/screenshots/36-5d008dee-image.png) → [12 — rowki i plecy przy offset20](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/screenshots/12-a6bdb499-image.png) → [26 — zmiana offsetu na21](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/screenshots/26-2f3162a7-image.png) → [33 — lista elementów Rozpis](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/screenshots/33-b8bddd00-image.png).

| Obrazy | Co przedstawiają / jak wykorzystano |
| --- | --- |
| 01, 03 | ustawienia zawiasu i zależność TB5 / wymiar osi22,5; 01 dotyczy historycznego frontu346,5 |
| 02, 08 | historyczne plecy nakładane700 i wariant rowkowany700; wykluczono jako końcowy wzorzec001 |
| 04, 11 | historyczne fronty992×346,5, materiał i masa; nie mieszano z szafką600 |
| 05, 06, 09, 10 | grubości18, wieńce między bokami, zerowe cofnięcia w pokazanym wariancie |
| 07 | korpus600/1000/320, światło564/964, historyczna głębokość317 i szczelinyfrontów |
| 12 | właściwy rodzaj rowkowania, offset20, HDF989×580, rowek4×9 |
| 13 | fronty992×296,5 dla wariantu600 |
| 14 | model3D wieńca564×299×18; sam nie określa wszystkich ustawień pleców |
| 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | lokalne zakresy pól i warianty połączeń; nie uznano ich za uniwersalne granice procesu/produktu |
| 26 | engagement pleców21 i głębokość wewnętrzna299; różnica względem12 |
| 27 | próbne wpuszczenie wieńca50; nie końcowy układ001 |
| 28 | wieniec299 przy engagement wieńca0 i back recess21 |
| 29 | lista HDF Rozpis989×580 |
| 30 | przełącznik netto/brutto ustawiony „bez okleiny”; nie dowodzi skutku przełączenia |
| 31 | przekrój G-K1, głębokie dno, zawieszka i listwa; topologia, nie szczegółowy schemat mocowania |
| 32 | fronty Rozpis994×296 |
| 33 | lista korpusu i półek, okleina1,0 oraz oznaczenia I/II; brak pełnej definicji technologicznej |
| 34 | szczeliny3/3, N0, zmiana dolnego nadłożenia przy N3/N20 |
| 35 | oba boki jako blenda: „nie”; opis zmiany materiału, nie zgoda na inną geometrię |
| 36 | G-K1, wymiary600/1000/320, GWR21; pełna głębokość dolnego wieńca |

PDF: s.1 górny wieniec; s.2–3 dolny; s.4–5 lewy bok; s.6–7 prawy; s.8 HDF; s.9 dwie półki; s.10–11 dwa fronty. Oryginał: [cabinet-001.PDF](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/blum/cabinet-001.PDF). Legenda czarny trójkąt = przód korpusu, pusty = spód jest istotna dla interpretacji obróbek; obrót rysunku na arkuszu nie zmienia osi części.

Decyzja agenta 2026-11-09: wynik utrwalić w jednym raporcie laboratorium, z odniesieniami do oryginałów, bez kopiowania rysunków lub poprawiania cudzych dokumentów. Uzasadnienie: potrzebne jest wyjaśnienie i rozliczenie rozbieżności, a nie nowa konkurencyjna specyfikacja konstrukcji.

Identyfikacja głównych odczytanych źródeł (SHA-256):

- `przypadek-001-parametry.md`: `91b8d9075feba27d5ec68b3e6a2985ede9e0313b9ca47dd47fd874fd6607fd9f`.
- `cabinet-001.PDF`: `67f4c047177f6937339e3c0b9fc65edac2fd8d9daa39940a3e0f7acf8f2ae2fc`.
- `RKD-wymagania.md`: `50b0a82ae59993939017e888452a2ddf6599de0ae87eb132c875980734efee8e`.

Sprawdzenie pomocnicze: 16 rachunków wykonanych z liczbami dziesiętnymi, wszystkie zgodne z tabelami; 10 odnośników lokalnych prowadzi do istniejących plików/katalogów. `make check`: kod0, 265 elementów, 0 błędów, istniejące ostrzeżenia W1 dla MIG-01/MIG-02; `git diff --check` bez błędów. To kontrola rachunku, nawigacji i struktury dokumentacji, nie test ani odbiór produktu. Wnioski opierają się na oryginałach wskazanych powyżej; pliki tymczasowego renderowania nie są potrzebne do wznowienia analizy.

## 8. Doprecyzowanie rowków i montażu po nowych obrazach użytkownika

2026-11-09 · dalsze wyjaśnienie A-29. Użytkownik przekazał dwa powiększenia konfiguracji Blum oraz schemat GK-1–GK-4 i wskazał [opis usługi wręgowania Centrum.meble.pl](https://centrum.meble.pl/uslugi/wregowanie). Odczytano stronę i obejrzano cztery ilustracje wykonawcy (`plyta_l.png`, `plyta_l_m.png`, `plyta_r.png`, `plyta_r_m.png`, pod ścieżką `szablony/meble/images/uslugi/dodatkowe_informacje/`). Poniższy opis wyjaśnia istniejącą konstrukcję; nie zmienia DEC ani nie jest zamówieniem obróbki.

### Rozdzielamy trzy różne cechy wybrania

1. **Przekrój poprzeczny:** rowek typu U wykonany w szerokiej powierzchni płyty, z materiałem po obu stronach, albo wybranie typu L otwarte na tylną krawędź płyty (felc). Nazwa usługowa „wręgowanie/nutowanie” sama nie rozstrzyga kształtu.
2. **Zakończenie wzdłuż formatki:** rowek dochodzący do końca formatki albo zatrzymany przed nim. Ilustracje wykonawcy odróżniają rowek wychodzący na koniec od rowka zakończonego wcześniej. „Przelotowy” w tym opisie dotyczy długości przebiegu, nie przecięcia całej grubości płyty.
3. **Głębokość w materiale:** dla przypadku001 wynosi9 w płycie18, zatem pod dnem rowka pozostaje9 materiału. Nie jest to przecięcie płyty na wylot.

### Odczyt dostarczonych rysunków

Nowe ekrany Blum pokazują `grooved`, wyłączony rowek w górnym wieńcu, włączone w obu bokach i dnie, `Continuous` włączone oraz wartości3/20/1/4/9/1 i wynik989×580. Potwierdzają deklarowane ustawienia. Przezroczystość i nakładanie powierzchni w powiększeniach nie pozwalają zmierzyć luzu1 ani bezspornie sprawdzić wszystkich zakończeń i kolizji. Nie utożsamiam niebieskich trójkątów z kształtem frezowania.

Na schemacie GK-1 w widoku z góry HDF wchodzi w wewnętrzne powierzchnie boków, przed ich tylnymi krawędziami; w przekroju pionowym wchodzi w głębokie dno. GK-2 pokazuje płytszy dolny wieniec, który nie obejmuje HDF takim samym dolnym rowkiem. GK-3 pokazuje HDF na tylnych krawędziach korpusu. GK-4 przedstawia HDF we wybraniu otwartym do tyłu. To odczyt topologii rysunku, nie wymiarowana dokumentacja tych czterech wariantów. Dla przypadku001 obowiązuje GK-1 doprecyzowane DEC-54–63.

### Jednoznaczny opis rowków wynikający z przyjętej geometrii

| Część | Powierzchnia obrabiana | Przekrój i położenie | Przebieg wymagany do opisanego montażu |
| --- | --- | --- | --- |
| Lewy i prawy bok | szeroka powierzchnia skierowana do wnętrza korpusu; części lustrzane | szerokość4 w kierunku przód–tył, głębokość9 prostopadle do tej powierzchni; ściany300/304 od przodu, czyli20/16 od tyłu | pionowo; wejście od górnego końca boku musi być otwarte na pełny wymagany przekrój, jeżeli HDF ma być wsuwane od góry po złożeniu korpusu |
| Dolny wieniec | górna szeroka powierzchnia, skierowana do wnętrza korpusu | ten sam zakres300–304 od przodu; głębokość9 w dół od górnej powierzchni płyty18 | w poprzek szerokości564; rowek musi łączyć się geometrycznie z rowkami boków |
| Górny wieniec | brak rowka na HDF | gotowa głębokość299, przednia krawędź licowana z korpusem | kończy się przed płaszczyzną HDF300; nie zamyka drogi wsuwania |

Pełne przelotowe przebiegi rowków odpowiadają wcześniejszym rysunkom PDF i ustawieniu Continuous. Warunek konieczny do wsuwania to jednak konkretnie otwarty górny wlot boków i drożna dalsza droga. Nie wynika z niego samoistnie, że każdy rowek w każdej części musi być przelotowy na obu końcach. Rowek zamknięty przy górnym końcu boku uniemożliwiłby opisany sztywny wsuw od góry bez innego sposobu montażu.

Przebieg montażu jest warunkowy: skręcony korpus → wprowadzenie bocznych krawędzi HDF w górne wloty rowków boków → przesunięcie HDF w dół za skróconym wieńcem → oparcie dolnej krawędzi HDF na dnie rowka dolnego wieńca → mocowanie według DEC-63. **Wcześniejszy opis nie sprawdzał kolizji na całej drodze**, w szczególności z zamontowanymi zawieszkami i innymi okuciami. Z faktu istnienia rowków nie wynika możliwość zamontowania wszystkich okuć przed wsunięciem płyty. Kolejność tych operacji trzeba zweryfikować na złożeniu i konturze HDF.

Opis wykonawcy podaje granice głębokości od2 do grubości materiału minus5 oraz grubość płyty maksymalnie20; nominalne18 i9 mieszczą się w tych granicach. Nie jest to potwierdzenie pełnej wykonalności naszego zamówienia: trzeba jeszcze jednoznacznie przypisać jego pole odległości do ściany/osi rowka, szerokość4, stronę obróbki, przebieg i tolerancje. Nie przenosimy liczby20 do formularza bez ustalenia, do której ściany albo osi mierzy usługodawca. Dla naszej geometrii od tyłu: bliższa ściana16, oś18, dalsza ściana20.

### Uporządkowanie języka

„Góra pleców” nie jest nazwą miejsca mocowania. **Górna krawędź HDF** leży z=998. **Tylna powierzchnia HDF**, skierowana ku ścianie pomieszczenia, leży y=303. **Tylna wąska powierzchnia górnego wieńca** leży y=299. Wkręty według DEC-63 przechodzą od strony ściany przez HDF i dystanse1 do tej wąskiej powierzchni wieńca; konkretne osie wkrętów nadal są otwarte. **299 to głębokość wieńca, a1 to przerwa przed HDF**. Rachunek szerokości pleców:564+9+9−1−1=580; dodanie obu luzów zamiast ich odjęcia dałoby584 i byłoby błędne.

Następny krok analityczny, przed zleceniem obróbki: przekrój boku i dolnego wieńca z nazwanymi bazami oraz kontrola całej drogi wsuwania względem okuć. Właściciel przygotowania: agent; zmiana przyjętej geometrii wymaga Michała. Obecny pilot raportu geometrycznego nie zostaje rozszerzony.

## 9. Zdjęcia wsuwania pleców — wpływ na reguły

2026-11-09 · dalsze wyjaśnienie A-29. Michał potwierdził własne sprawdzenie: „boki oraz dolny wieniec maja wregi przelotowe a gorny wieniec nie ma wregu wcale”. To relacja operatora o konfiguracji, nie nowy pomiar wymiarów ani zmiana DEC. Następnie przekazał cztery kadry fizycznego korpusu i wsuwanej płyty pleców. Kadry opisano poniżej jako obrazy1–4 z tej wiadomości; nie ustalono, czy przedstawiają dokładnie przypadek001.

**Obserwacja:** obraz1 pokazuje złożony korpus z odsłoniętym otworem na plecy, ułożony inaczej niż szafka wisząca w użytkowaniu. Na obrazie2 widać otwarte zakończenie rowka w boku, krawędź cienkiej płyty pleców wprowadzaną w ten rowek i krótszą płytę poprzeczną między bokami. Obrazy3–4 są zgodne z dalszym wsuwaniem pleców; płyta pokrywa większą część otworu. To statyczne kadry, a nie pomiar pełnej trajektorii ani dowód końcowego osadzenia w niewidocznym dolnym rowku. Materiał, luzy i wymiary płyty nie są mierzalne z tych zdjęć.

**Interpretacja:** płyta pleców jest wsuwana krawędziami w rowki, ruchem w swojej płaszczyźnie wzdłuż boków. Nie jest przykładana prostopadle do tylnego otworu jak plecy nakładane. Krótsza płyta poprzeczna nie otacza jej krawędzi rowkiem i nie zamyka wlotu. Ten mechanizm odpowiada zamiarowi montażu przyjętemu dla001; zdjęcia nie ustalają jego liczb.

Korekta języka wcześniejszego objaśnienia: zamiast „opuszczamy HDF pionowo w dół”, używać **„wsuwamy HDF od końca korpusu z górnym wieńcem, wzdłuż rowków bocznych, w kierunku dolnego wieńca”**. Górny/dolny odnoszą się do funkcji części w szafce użytkowanej, nie do ich chwilowego położenia względem podłogi w warsztacie. W pomocniczym układzie §2 jest to kierunek malejącego z, niezależnie od obrotu korpusu na stole.

### Wnioski do modelu konstrukcji i przyszłych kontroli

| Reguła lub sprawdzany warunek | Podstawa / wpływ |
| --- | --- |
| Boki: rowki przelotowe; dolny wieniec: rowek przelotowy; górny: brak rowka | Potwierdzenie operatora wzmacnia dotychczasowy odczyt PDF/konfiguracji. Nie zmienia wartości4/9 ani wymiarów części |
| Rowki boczne i dolny muszą przyjąć tę samą płaszczyznę płyty pleców | Sama obecność trzech rowków nie wystarcza; po złożeniu muszą mieć zgodne bazy i dostępne połączenie. Nominalnie dla001 zakres300–304 od przodu |
| Tor wsuwania musi być drożny od wlotów boków do dolnego osadzenia | Wniosek montażowy. Dotyczy korpusu i okuć już obecnych w danym kroku; dopasowanie części w położeniu końcowym nie dowodzi możliwości montażu |
| Górny wieniec nie może zajmować objętości przesuwanej płyty | Dla001 wieniec kończy się na299, HDF zaczyna na300; odstęp1 nie jest szerokością rowka ani grubością HDF. Zdjęcia nie potwierdzają wartości1 ani zastosowania dystansów |
| Zakończenie wsuwania i późniejsze mocowanie to osobne zdarzenia | Dla001 dolna krawędź HDF ma oprzeć się na dnie dolnego rowka; mocowanie według DEC-63 następuje osobno. Nie ogłaszać tego na podstawie samego kadru4 |

Reguły drożności i kolejności wymagają analizy złożenia i stanu montażu. Są wnioskami do dalszej specyfikacji, a nie wykonaną kontrolą kolizji czy zleceniem jej implementacji. Obecny raport13 wartości sprawdza nominalną geometrię objętą kontraktem; nie sprawdza pełnej wykonalności montażu. Nie ma podstaw do zmiany wymiarów989×580, zakresów300–304/300–303, głębokości299 ani do usunięcia przyjętej metody mocowania na podstawie tych kadrów. Nie rozstrzygnięto tolerancji i kolejności montażu konkretnych zawieszek.

## 10. Potwierdzenie obliczeń i wniosków przez Michała

2026-11-09 · odpowiedź użytkownika dosłownie: „Potwierdzam twoje opbliczenia i wnioski.” Dotyczy bezpośrednio poprzedzającego wyjaśnienia wymiarów wieńców:

- Szerokość obu gotowych wieńców: 600 − 18 − 18 = **564 mm**.
- Głębokość gotowego dolnego wieńca: **320 mm** dla przyjętego pełnego dna licowanego z przodem i tyłem korpusu.
- Powierzchnia HDF skierowana do wnętrza: 320 − 20 = **300 mm od przodu**.
- Głębokość gotowego górnego wieńca: **300 − przerwa**; przy przerwie1 daje **299 mm**, przy styku nominalnym0 dawałaby300. Przykład styku nie jest zgodą na zmianę DEC-60.
- Brak rowka w górnym wieńcu nie wymusza sam liczby299. Przerwa1 jest przyjętym wyborem; nie dowiedziono, że jest jedyną możliwą lub wystarczającą dla wszystkich odchyłek wykonania.
- Wymiar gotowy i wymiar cięcia pozostają rozdzielone. Przykład „300 gotowe − obrzeże przednie1 = 299 cięcia” był warunkowym bilansem bez dodatkowego frezowania, nie przyjęciem obrzeży ani zmianą wymiaru gotowego299 z DEC-60.

Potwierdzenie rozlicza obliczenia i interpretację, nie stanowi odbioru rzeczywistego CSV, zakończenia T12/G06 ani zatwierdzenia produkcji. Nie zmieniono kontraktu, kodu ani DEC w RKD. Przed zmianą reguły lub przygotowaniem cięć agent ma rozliczyć uzasadnienie przerwy i obrzeża; obecne źródło299 pozostaje jednoznaczne: DEC-60 mówi o wymiarze gotowym. Szczegóły technologiczne i ewentualną zmianę konstrukcji rozstrzyga Michał na konkretnej podstawie.

## 11. Kierunek zmiany: zadany odstęp, obliczana głębokość wieńca

2026-11-09 · preferencja Michała: „wolabym nazwac jakos ta ceche/wymiar 1mm w wyliczac 299 dla tego typu konstrykcji”. To kierunek modelowania, nie odbiór dotychczasowego raportu. Dwie pozycje CSV wskazane wcześniej były małym fragmentem do próby czytelności, a nie kompletem wejść modelu.

**Proponowana etykieta:** „Odstęp wieńca górnego od HDF”. Definicja: odległość w kierunku przód–tył między tylną wąską powierzchnią gotowego górnego wieńca a powierzchnią HDF skierowaną do wnętrza szafki. Dla001 wartość zadana1 mm. To nie luz HDF w rowku, nie luz boczny i nie odległość górnej krawędzi HDF od góry korpusu. Decyzja techniczna agenta: ponownie użyć istniejącego identyfikatora `top_back_gap`, zamiast tworzyć drugi identyfikator tej samej wielkości; jednostka nadal z pola `unit`.

Proponowana zależność dla obecnej konstrukcji z wieńcem licowanym przodem: `top_panel_depth = cabinet_depth - back_front_offset_from_rear - top_back_gap`, czyli320−20−1=299 mm. Wymiary zewnętrzne są punktem wyjścia wraz z typem konstrukcji i parametrami osadzenia; same W/H/D nie wystarczają. Odstęp jest parametrem profilu tego wariantu, nie obowiązkowym pytaniem operatora przy każdej szafce. Głębokość wieńca jest wynikiem; nie utrzymujemy obu jako niezależnych danych wejściowych.

**Odczyt wpływu na stan istniejący:** kontrakt v0.2 G01 ma wejście `top_panel_depth=299`; G02/G03 zapisują je jako `given`, a `top_back_gap` jako `calculated`. Tak samo działają odczytane pliki RKD: `src/rkd/core/model.py`, `construction.py`, `src/rkd/adapters/inputs/geometry_json.py` oraz oczekiwania `tests/core/test_geometry.py`. Zmiana wymaga nowej rewizji kontraktu, jawnego rozróżnienia wersji formatu wejścia, aktualizacji modelu/walidacji/obliczeń oraz testów i dowodów. Nominalne liczby299 i1 zostaną takie same, ale ich `kind`, wyrażenia i zależności się zmienią. Dotychczasowy przegląd dotyczy starej wersji i nie stanowi dowodu nowej.

**Konkretny wpływ na test:** syntetyczna zmiana offsetu HDF20→21 przy zadanym odstępie1 ma zmienić głębokość wieńca299→298; stare oczekiwanie „przerwa zmienia się na0 przy stałym wieńcu299” nie opisuje nowego modelu. Dodatkowa próba odstępu1→2 powinna dać wieniec298. To propozycje sprawdzeń czystego obliczenia, nie rozszerzenie publicznego wejścia poza001. Zmienionych testów nie uruchamiano i nie implementowano.

Właściciel przygotowania zmiany: agent. Nie zmieniono przypiętego kontraktu, kodu ani repozytorium RKD; zachowano historyczne wyniki pilota. Kolejnym krokiem jest przygotowanie ograniczonej zmiany kontraktu i jej kryteriów, a nie żądanie odbioru starego kierunku obliczeń. Ewentualna realizacja w RKD wymaga skoordynowania z jego bieżącą kartą pracy.
