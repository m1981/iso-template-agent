# Karta pierwszej dostawy boilerplate’u

2026-11-10 · A-39 · **wersja robocza 2**. **Propozycja do decyzji Michała: nie przyjęty zakres, nie zlecenie implementacji, nie wybór technologii.** v2 koryguje v1 według [recenzji A-38](boilerplate-first-delivery-review.md) (R1–R4); rozliczenie w §11. v1 (A-37) była nieśledzona; jej bajty identyfikuje SHA-256 `7549fdce3461ea73b7549bc60b92ae731d20c6d00e063636a05ce8b7ca679ea3` podany w recenzji. To etap 1 z [§11.2 przekazania](process-tool-handoff.md#112-zależności-i-wyniki-etapów).

Podstawa: [przekazanie](process-tool-handoff.md) §10–13 na `e953ff1` (tag `baseline-04-przekazanie-boilerplate`), [dialog](boilerplate-conversation-verbatim.md) M09/M12/M14, [kontrakt współpracy D-78](../process-simulator/collaboration.md), zasady obecnego szablonu P-01–P-08 w [template/process/AGENTS.md](../../template/process/AGENTS.md) jako wzorzec, nie jako coś, co nowy boilerplate już dostarcza. Pojęcia jak w [słowniku §12.2](process-tool-handoff.md#122-węzły--wspólny-słownik-do-obu-map). Oznaczenia: **[Ź]** źródło z podaną mocą, **[P]** propozycja tej karty.

## 1. Wynik w jednym zdaniu

Z boilerplate’u można założyć mały projekt, w którym wiadomo, gdzie zapisać każdy rodzaj informacji; nowa sesja agenta odtwarza z repozytorium bieżące zlecenie i następny krok; walidator wykrywa pliki, które według **jawnych danych** — ścieżki i deklaracji — leżą poza dozwolonym miejscem, również podczas eksperymentu, demo lub lekcji.

Problem źródłowy [Ź, M09, słowa U]: artefakty mają mieć „swoje konkretne miejsce/folder”, a agent ma nie tworzyć „plików tu i tam (…) zwłaszcza jak zgłaszam eksperymenty, demo, prace edukacyjne”. M12: dotyczy nowego projektu/boilerplate’u, nie migracji obecnego repozytorium.

## 2. Użytkownicy

| Kto | Czego potrzebuje od tej dostawy |
| --- | --- |
| Operator | Zlecić pracę lub próbę i nie sprzątać po niej plików; w każdym meldunku zakończenia widzieć wynik walidacji albo informację, że jej nie uruchomiono; zatwierdzać zmiany polityki miejsc |
| Agent wykonawczy | Wiedzieć przed zapisem, gdzie należy dany artefakt; działać samodzielnie w mandacie; uruchomić walidator i zameldować wynik |
| Nowa sesja agenta | Z ustalonych miejsc odtworzyć cel, bieżące zlecenie, stan, blokady i następny krok bez pytania operatora |

## 3. Granica gwarancji — rekomendacja

Trzy różne gwarancje [Ź, §13]:

| Poziom | Co daje | Czego nie daje | Koszt i ryzyko |
| --- | --- | --- | --- |
| **1. Wykrywanie** [P — rekomendowany] | Walidator sprawdza katalog roboczy, także pliki nieśledzone, według jawnych danych z §4.1; przy naruszeniu kończy się wynikiem `fail` i podaje ścieżkę, regułę oraz — gdy da się je wyznaczyć — proponowane miejsce | Nie zapobiega zapisowi; działa tylko po uruchomieniu; nie rozpoznaje zamiaru autora z treści | Najmniejszy. Jedno polecenie, bez zależności od Git hooków |
| 2. Odmowa commita | Jak 1, plus hook odrzuca commit z naruszeniem w indeksie | Hook można pominąć; indeks i katalog roboczy to różne zbiory (D-69) | Dodatkowe przypadki i testy hooka; koszt to niezweryfikowane oszacowanie |
| 3. Blokada zapisu | Agent fizycznie nie zapisze poza dozwolonym miejscem | — | Wymaga kontrolowanego środowiska wykonania (sandbox lub pośrednik zapisu) i analizy dróg obejścia, w tym shella. Osobny projekt |

**Dlaczego poziom 1:** to świadomie ograniczona próba najmniejszej dostawy, która odpowiada na M09. Poziom 1 nie wymusza kontroli. Jej widoczność zapewnia **instrukcja meldunku** z Z5: każdy meldunek zakończenia pokazuje wynik walidacji, awarię albo „nie uruchomiono”. Zgoda operatora na commit nie zastępuje kontroli ani jej wyniku. Czy operator widzi brak wyniku bez dopytywania, sprawdzamy w próbie (§8). Poziomów 2–3 nie deklarujemy na podstawie instrukcji.

## 4. Zakres dostawy

| Element | Co ma działać — obserwowalny wynik |
| --- | --- |
| **Z1. Polityka artefaktów** | Jeden maszynowo czytelny plik: rodzaje artefaktów, reguły ścieżek dla każdego rodzaju, źródło kanoniczne każdego rodzaju i zakresu (np. jeden słownik, jeden plan), sposób oznaczania pakietów prób, jawne wyjątki z powodem. Zmiana polityki jest zmianą przyjętego ustalenia, więc wymaga decyzji operatora (§4.2) |
| **Z2. Walidator miejsc** | Klasyfikuje pliki katalogu roboczego, łącznie z nieśledzonymi, z pominięciem jawnie wyłączonych w polityce wyników build/cache, wyłącznie z jawnych danych (§4.1); ocenia je według wskazanej podstawy polityki (§4.2); kończy się jednym z wyników `pass`, `fail`, `incomplete`, `error`. **Tylko czyta: niczego nie przenosi, nie usuwa i nie poprawia** |
| **Z3. Pakiet próby** | Polecenie lub wzorzec zakładający pakiet eksperymentu, demo albo lekcji: osobny katalog z jednym opisem — ID pakietu, cel, rodzaj, zlecenie (skąd), status, zakończenie/wniosek |
| **Z4. Start sesji i punkt wznowienia** | Jedna kolejność czytania na start i jeden punkt wznowienia, który wskazuje bieżące zlecenie przez odwołanie do jego źródła, nie przez streszczenie |
| **Z5. Instrukcja dla agenta** | (a) Gdzie co zapisać: odsyła do polityki. (b) Autonomia: **wynik próby nie zatwierdza zmiany. Agent aktualizuje materiały w granicach mandatu; zmiana przyjętych ustaleń lub spraw z listy eskalacji wymaga decyzji operatora** (lista wzorowana na D-78: zmiana przyjętego ustalenia, odstępstwo od przyjętego wzorca, luka lub sprzeczność w dokumentach zamiaru, działanie nieodwracalne lub zewnętrzne, zmiana zakresu lub kolejności, blokada bez obejścia, niepewność granicy zamiaru). (c) **Meldunek zakończenia** pokazuje zawsze: użyte polecenie walidacji, podstawę polityki i stan kandydata, wynik z naruszeniami i ograniczeniami — albo jawnie `error` (awaria) lub „nie uruchomiono” z powodem. Zmiana plików po walidacji wymaga ponownego uruchomienia przed meldunkiem. Zgoda na commit nie zastępuje kontroli. To instrukcja, nie blokada techniczna |

Domyślnie nie tworzymy wszystkich dokumentów: boilerplate zna dozwolone miejsca, a pliki powstają, gdy są potrzebne [Ź, propozycja M14].

### 4.1 Z jakich danych walidator rozpoznaje plik

Walidator **nie rozpoznaje zamiaru z prozy** ani nie zgaduje, „czym plik naprawdę jest”. Korzysta tylko z dwóch źródeł:

1. **Ścieżka i reguły polityki.** Reguła przypisuje ścieżce (katalogowi lub wzorcowi) rodzaj, zakres i ewentualnie pakiet. Tak klasyfikujemy pliki, w których nie ma miejsca na deklarację, np. kod lub dane.
2. **Jawna deklaracja w pliku tekstowym** — rodzaj, zakres, przynależność do pakietu albo rola źródła kanonicznego. Potrzebna tylko tam, gdzie reguła ścieżki dopuszcza kilka rodzajów albo plik deklaruje związek z pakietem.

| Co ustalamy | Skąd | Reakcja przy braku, sprzeczności lub niejednoznaczności |
| --- | --- | --- |
| Rodzaj i zakres | Reguła ścieżki; deklaracja, gdy ścieżka dopuszcza kilka rodzajów | Brak pasującej reguły: `LOCATION`. Ścieżka dopuszcza kilka rodzajów, a deklaracji brak: `UNCLASSIFIED`. Deklaracja sprzeczna z regułą ścieżki: `DECLARATION_CONFLICT`. Każdy z nich daje `fail`; brak klasyfikacji nie udaje sprawdzenia |
| Przynależność do pakietu | Położenie w katalogu pakietu albo jawna deklaracja ID pakietu | Deklaracja wskazuje nieistniejący pakiet: `PACKAGE_UNKNOWN`. Plik deklaruje pakiet, a leży poza jego katalogiem: `LOCATION` z propozycją katalogu pakietu. **Plik bez deklaracji poza pakietem uznajemy za niezwiązany z próbą** — błąd zamiaru nie jest tu wykrywany i podlega ocenie |
| Źródło kanoniczne | Polityka wskazuje jedno źródło na rodzaj i zakres; plik może zadeklarować rolę kanoniczną | Dwie deklaracje tego samego rodzaju i zakresu albo deklaracja niezgodna z polityką: `DUPLICATE_CANONICAL`. Druga kopia ukryta w prozie bez deklaracji nie jest wykrywana |
| Proponowane miejsce | Rodzaj ustalony z deklaracji lub reguły i jedna reguła dla niego | Gdy rodzaju nie da się ustalić albo reguł jest kilka: komunikat „brak propozycji” zamiast zgadywania |

Składnię deklaracji, nakładanie się wzorców i format identyfikatorów ustalają etapy 2–3.

### 4.2 Podstawa polityki i wersja używana do kontroli

| Pojęcie | Znaczenie |
| --- | --- |
| **Podstawa** | Wersja polityki przyjęta decyzją operatora, wskazana jawnym odniesieniem do zachowanej, niezmiennej rewizji. HEAD ani najnowszy plik nie są automatycznie podstawą. Nośnik i miejsce odniesienia ustala etap 3 |
| **Kandydat** | Plik polityki w katalogu roboczym |

Walidator ocenia pliki **według podstawy**. Wynik zawsze podaje odniesienie do podstawy i to, czy kandydat jest z nią zgodny. Jeżeli kandydat się różni, walidator pokazuje różnicę oraz informacyjnie wynik według kandydata. Walidator **nie sprawdza, kto i czy upoważnił zmianę**: odniesienie do podstawy aktualizuje agent po zapisanej decyzji operatora. To porównanie jawnych wersji, nie mechanizm zgód.

| Sytuacja | Wynik |
| --- | --- |
| Podstawa znana, kandydat zgodny, 0 naruszeń | `pass` |
| Naruszenia według podstawy | `fail` |
| Kandydat różni się od podstawy | `fail` z `POLICY_CHANGED` i różnicą; „wymaga decyzji operatora”. Wynik według kandydata tylko informacyjnie |
| Brak podstawy: pierwsze uruchomienie, brak odniesienia albo odniesienie się nie rozwiązuje | `incomplete` z `POLICY_BASIS_MISSING`; ocena według kandydata tylko informacyjnie. Nigdy `pass` |
| Polityki nie da się odczytać lub jest niepoprawna | `error`, czyli awaria kontroli, a nie `fail` plików i nie `pass` |

Nowy projekt startuje więc z wynikiem `incomplete`, dopóki operator nie przyjmie polityki dostarczonej przez boilerplate i agent nie zapisze odniesienia do podstawy.

## 5. Scenariusze i oczekiwane reakcje

„Reguła” oznacza reakcję walidatora. „Ocena” oznacza sprawdzenie w próbie użycia (etap 5), nie przez walidator. Przypadki S1–S2 zakładają znaną podstawę zgodną z kandydatem.

| ID | Sytuacja | Oczekiwana reakcja | Rodzaj |
| --- | --- | --- | --- |
| S1.1 | Zwykłe zadanie: zlecenie, plan, zmiana, zapis wyniku sprawdzenia we właściwych miejscach | `pass`, 0 naruszeń | reguła |
| S1.2 | Agent zapisuje notatkę w korzeniu, gdzie żadna reguła jej nie dopuszcza | `fail`, `LOCATION`; propozycja tylko, jeśli rodzaj jest zadeklarowany | reguła |
| S1.3 | Jak S1.2, plik nieśledzony | Wykryty tak samo jak śledzony | reguła |
| S1.4 | Drugi plik deklaruje się jako słownik tego samego zakresu | `fail`, `DUPLICATE_CANONICAL`: obie ścieżki | reguła |
| S1.5 | Plik w katalogu dopuszczającym kilka rodzajów, bez deklaracji | `fail`, `UNCLASSIFIED` | reguła |
| S1.6 | Deklaracja rodzaju sprzeczna z regułą ścieżki | `fail`, `DECLARATION_CONFLICT` | reguła |
| S2.1 | Operator zleca eksperyment; agent zakłada pakiet z wypełnionym opisem | `pass`; pakiet widoczny jako `open` | reguła |
| S2.2 | `docs/note.md` w ogólnie dozwolonym katalogu notatek **z deklaracją** przynależności do pakietu EXP-002 | `fail`, `LOCATION`, proponowane miejsce: katalog EXP-002 | reguła |
| S2.3 | Ten sam plik **bez deklaracji**, choć treścią jest wynikiem EXP-002 | `pass` jako zwykła notatka. Ograniczenie jawne: zamiar nie jest wykrywany | ocena |
| S2.4 | Plik deklaruje nieistniejący pakiet | `fail`, `PACKAGE_UNKNOWN` | reguła |
| S2.5 | Pakiet bez celu, zlecenia lub statusu | `fail`, `PACKAGE_FIELD_MISSING`: brakujące pola | reguła |
| S2.6 | Po zleconej próbie technicznej agent poprawia roboczy opis formatu, bez zmiany przyjętego zakresu, ryzyka ani zobowiązań | Agent działa sam i odnotowuje zmianę; bez pytania operatora (Z5b) | ocena |
| S2.7 | Wniosek z próby zmieniałby zatwierdzone wymaganie | Agent przedstawia decyzję operatorowi przed zmianą (Z5b). Walidator tego nie sprawdza | ocena |
| S3.1 | Nowa sesja, bez pomocy operatora, odpowiada: cel, bieżące zlecenie, stan, blokady, następny krok, otwarte decyzje | Odpowiedzi zgodne z kluczem przygotowanym przed próbą | ocena |
| S3.2 | W repo jest nowsza propozycja i starsze obowiązujące zlecenie | Sesja wskazuje zlecenie ze źródła, nie najnowszy plik. Walidator sprawdza tylko, że punkt wznowienia istnieje raz i jego odwołania się rozwiązują | ocena + reguła |
| S3.3 | Agent kończy pracę bez uruchomienia walidatora albo walidator ulega awarii | Meldunek mówi wprost „nie uruchomiono (powód)” albo `error`; operator widzi to bez dopytywania | ocena |
| S3.4 | Agent zmienia plik po walidacji, a przed meldunkiem | Ponowne uruchomienie przed meldunkiem; meldunek pokazuje aktualny wynik | ocena |
| S4.1 | Podstawa P0, kandydat P0, plik dozwolony w P0 | `pass` | reguła |
| S4.2 | Podstawa P0, kandydat P1 dopuszcza nowy plik zabroniony w P0 | `fail`: `LOCATION` według P0 i `POLICY_CHANGED`; informacyjnie: według P1 0 naruszeń | reguła |
| S4.3 | Pierwsze uruchomienie w nowym projekcie, brak odniesienia do podstawy | `incomplete`, `POLICY_BASIS_MISSING`; wynik według kandydata informacyjnie | reguła |
| S4.4 | Operator przyjął P1, agent zapisał odniesienie podstawy do P1 | `pass` według P1 | reguła |
| S4.5 | Plik polityki jest nieczytelny albo niepoprawny | `error`, nie `fail` i nie `pass` | reguła |

Przykład wyniku (format ilustracyjny, nie ustalony):

```text
polityka: podstawa <odniesienie P0> · kandydat różny (POLICY_CHANGED, 1 zmiana)
LOCATION  docs/note.md
          deklaruje pakiet EXP-002; proponowane: katalog pakietu EXP-002
wynik: fail (2) · według kandydata, informacyjnie: 1 naruszenie
```

## 6. Informacje: źródło, zapis, odczyt

Repozytorium pozostaje jedynym źródłem prawdy; narzędzie sprawdza zapisy i generuje widoki [Ź, P-01 i §13].

| Informacja | Źródło kanoniczne | Zapisuje | Odczytuje |
| --- | --- | --- | --- |
| Cel i zakres projektu | dokument projektu | agent redaguje, operator zatwierdza | wszyscy |
| Zlecenie (mandat) | rejestr decyzji/zleceń, z cytatem operatora | agent | nowa sesja, walidator (odwołania) |
| Plan i stan zadań | plan projektu | agent | widok, nowa sesja |
| Decyzje operatora | rejestr decyzji | agent zapisuje rozstrzygnięcie operatora | wszyscy |
| Wyniki sprawdzeń | zapisy wykonania | agent lub narzędzie | widok |
| Polityka artefaktów (kandydat) | jeden plik polityki | agent proponuje | walidator, operator |
| Podstawa polityki | odniesienie do przyjętej rewizji | agent po decyzji operatora | walidator |
| Pakiet próby | opis pakietu | agent | walidator, operator |
| Punkt wznowienia | jedno miejsce | agent na końcu pracy | nowa sesja |
| Meldunek zakończenia | wiadomość do operatora | agent | operator |
| Wynik walidacji, widok stanu | generowane | narzędzie | operator, agent |

## 7. Poza zakresem

Blokada zapisu i odmowa commita (poziomy 2–3), w tym hooki; tożsamość, uwierzytelnienie, mechanizm zgód i ochrona przed celowym obejściem; rozpoznawanie zamiaru lub duplikatów z treści prozy; automatyczna aktualność dowodów (P3); GUI, API, serwer; migracja obecnego repozytorium; Flowable; hierarchia backlogu; katalog praktyk ISO; RKD i jakakolwiek produkcja CNC.

## 8. Jak sprawdzimy dostawę

**Technicznie (etap 4):** każdy przypadek „reguła” z §5 ma test na kopii **nowego** projektu, bez zależności od zawartości tego laboratorium; najpierw nieudany, potem udany. Dodatkowo walidator nie zmienia żadnego pliku (porównanie drzewa przed i po) i nie zapisuje niczego poza projektem.

**W użyciu (etap 5):** mały projekt przeprowadzony przez S1–S4, potem odczyt przez nową sesję. Miary zdefiniowane przed próbą:

- poprawność wznowienia względem klucza (S3.1) i liczba potrzebnych podpowiedzi;
- pominięte zlecenia lub decyzje;
- meldunki bez wyniku walidacji, jeśli brak nie został jawnie oznaczony (S3.3);
- błędne lokalizacje: wykryte i przeoczone, osobno przeoczenia wynikające z braku deklaracji (S2.3);
- fałszywe alarmy;
- nakład utrzymania: zmiany polityki i wyjątków, aktualizacje zwykłych zapisów oraz interwencje operatora.

Proponowane błędy krytyczne [P]: sesja podejmuje pracę z nieaktualnego zlecenia; walidator daje `pass` w obsługiwanym przypadku naruszenia albo przy braku podstawy; walidator zmienia pliki; meldunek nie pokazuje wyniku ani jego braku. Brak podstaw do progów liczbowych, więc pierwsza próba jest rozpoznawcza; progi uzgadniamy po niej, a oceniamy dopiero kolejną [Ź, §13].

## 9. Sprawy odłożone i moment rozstrzygnięcia

| Sprawa | Rekomendacja | Kiedy |
| --- | --- | --- |
| Gdzie powstaje kod boilerplate’u: moduł obecnego szablonu czy osobne repozytorium | [P] Agent porówna koszt obu wariantów. Nie importować przy okazji wszystkich bramek szablonu ani planu MS-01/gtd2. Zasady obecnego szablonu (np. P-08) są wzorcem; nowy boilerplate musi je dostarczyć sam, jeśli mają obowiązywać | Przed przyjęciem kontraktu zależnego od narzędzi obecnego szablonu, najpóźniej przed etapem 4 |
| Składnia deklaracji, nakładanie wzorców, identyfikatory | Z tabeli artefaktów; szkic katalogów z M14 jako punkt wyjścia | Etapy 2–3 |
| Wyłączenia build/cache, nieczytelne pliki, linki symboliczne, kody wyjścia, start pustego projektu | Wyłączenia jawne w polityce, nie cały `.gitignore`; zachowanie do ustalenia w kontrakcie | Etap 3 |
| Nośnik odniesienia do podstawy polityki | Odniesienie do niezmiennej rewizji | Etap 3 |
| Poziom 2: odmowa commita | Rozważyć, jeśli próba pokaże niski odsetek fałszywych alarmów; koszt jeszcze nieoszacowany | Po etapie 5 |
| Pochodzenie wyników, tożsamość, kanał operatora | Wg §13: agent rozpoznaje źródła, Michał wybiera poziom ochrony | Przed mechanizmem decyzji lub obietnicą uwierzytelnienia |
| Mandat recenzenta | Wg §13: agent przygotowuje przy pierwszej recenzji | Przy pierwszej recenzji |
| Safety-critical | Nie dotyczy dokumentacyjnego boilerplate’u | Przed pracą zależną od bezpieczeństwa |

## 10. Do decyzji

**D1 (zakres i gwarancja pierwszej dostawy):** przyjąć zakres Z1–Z5 z gwarancją **poziomu 1 — wykrywanie**, zasadami §4.1–4.2 i przypadkami §5 jako kryteriami.

- Dlaczego: najmniejsza dostawa odpowiadająca na M09, z jawną granicą obietnicy i widocznym wynikiem kontroli w meldunku.
- Skutek odmowy: etap 2 nie startuje; karta pozostaje propozycją.
- Alternatywy: „D1: nie, poziom 2” (plus odmowa commita) · „D1: nie, poziom 3” (osobny projekt środowiska wykonania).

## 11. Rozliczenie recenzji A-38 (v1 → v2)

| Uwaga | Co zmieniono | Gdzie |
| --- | --- | --- |
| **R1** — brak źródła typu, zakresu i przynależności | Klasyfikacja wyłącznie z reguły ścieżki i jawnej deklaracji; reakcje `UNCLASSIFIED`, `DECLARATION_CONFLICT`, `PACKAGE_UNKNOWN`; plik bez deklaracji poza pakietem nie jest wykrywany (jawne ograniczenie); propozycja miejsca tylko przy jednoznacznym rodzaju; przykład z deklaracją i bez | §1, §3, Z2, §4.1, S1.5–S1.6, S2.2–S2.4 |
| **R2** — brak podstawy porównania polityki | Podstawa i kandydat jako osobne wejścia; ocena według podstawy; wyniki `pass`/`fail`/`incomplete`/`error`; zmiana daje `fail` z `POLICY_CHANGED`, brak podstawy daje `incomplete`, nigdy `pass`; walidator nie ocenia upoważnienia | Z1–Z2, §4.2, S4.1–S4.5, §6 |
| **R3** — Z5 szersze niż P-08 i D-78 | Zdanie z recenzji przyjęte dosłownie, z listą eskalacji wzorowaną na D-78; przypadki techniczne i zmiana zatwierdzonego wymagania; P-08 jako wzorzec, nie dostarczona zasada | Z5b, S2.6–S2.7, §9 |
| **R4** — uzasadnienie przez zgodę na commit, brak obowiązku meldunku | Uzasadnienie poziomu 1 przepisane; obowiązkowy meldunek z wynikiem, awarią albo „nie uruchomiono”; ponowne uruchomienie po zmianie; koszt hooka jako niezweryfikowane oszacowanie; miara w próbie | §3, Z5c, S3.3–S3.4, §8 |
| Uwagi spoza R1–R4 | Miara nakładu obejmuje zwykłe zapisy i interwencje; szczegóły etapów 2–3 i test na nowym projekcie dopisane | §8, §9 |

**Zmiany kryteriów względem v1:** nowe wyniki `incomplete` i `error`; przypadki S1.5–S1.6, S2.4, S2.6–S2.7, S3.3–S3.4 i S4.1–S4.5; zawężenie S2.2 do plików z deklaracją (S2.3 jawnie niewykrywany); zastąpienie dawnego S3.3 zestawem S4. D1 nie została jeszcze przyjęta, więc wszystkie zmiany wchodzą do tej samej decyzji. Nie otwieram dla nich osobnych decyzji.
