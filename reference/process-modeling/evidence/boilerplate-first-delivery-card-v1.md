# Karta pierwszej dostawy boilerplate’u

2026-11-10 · A-37 · wersja robocza 1. **Propozycja do decyzji Michała: nie przyjęty zakres, nie zlecenie implementacji, nie wybór technologii.** Mandat: U przekazał odpowiedź z [§13 przekazania](process-tool-handoff.md#13-odpowiedź-na-sześć-otwartych-spraw-nowego-agenta) z poleceniem „Dalej: przygotować jedną kartę pierwszej dostawy z rekomendowanym zakresem i granicą gwarancji”. To etap 1 z [§11.2](process-tool-handoff.md#112-zależności-i-wyniki-etapów).

Podstawa: [przekazanie](process-tool-handoff.md) §10–13 na `e953ff1` (tag `baseline-04-przekazanie-boilerplate`), [dialog](boilerplate-conversation-verbatim.md) M09/M12/M14, zasady szablonu P-01–P-07 w [template/process/AGENTS.md](../../template/process/AGENTS.md). Pojęcia jak w [słowniku §12.2](process-tool-handoff.md#122-węzły--wspólny-słownik-do-obu-map). Oznaczenia: **[Ź]** źródło z podaną mocą, **[P]** propozycja tej karty.

## 1. Wynik w jednym zdaniu

Z boilerplate’u można założyć mały projekt, w którym wiadomo, gdzie zapisać każdy rodzaj informacji; nowa sesja agenta odtwarza z repozytorium bieżące zlecenie i następny krok; walidator wykrywa pliki zapisane poza dozwolonym miejscem — również podczas eksperymentu, demo lub lekcji.

Problem źródłowy [Ź, M09, słowa U]: artefakty mają mieć „swoje konkretne miejsce/folder”, a agent ma nie tworzyć „plików tu i tam (…) zwłaszcza jak zgłaszam eksperymenty, demo, prace edukacyjne”. M12: dotyczy nowego projektu/boilerplate’u, nie migracji obecnego repozytorium.

## 2. Użytkownicy

| Kto | Czego potrzebuje od tej dostawy |
| --- | --- |
| Operator | Zlecić pracę lub próbę i nie sprzątać po niej plików; zobaczyć wynik walidacji przed zgodą na commit; zatwierdzać zmiany polityki miejsc |
| Agent wykonawczy | Wiedzieć przed zapisem, gdzie należy dany artefakt; uruchomić walidator przed zgłoszeniem zakończenia |
| Nowa sesja agenta | Z ustalonych miejsc odtworzyć cel, bieżące zlecenie, stan, blokady i następny krok bez pytania operatora |

## 3. Granica gwarancji — rekomendacja

Trzy różne gwarancje [Ź, §13]:

| Poziom | Co daje | Czego nie daje | Koszt i ryzyko |
| --- | --- | --- | --- |
| **1. Wykrywanie** [P — rekomendowany] | Walidator sprawdza katalog roboczy, także pliki nieśledzone; przy naruszeniu kończy się niepowodzeniem i podaje ścieżkę, regułę oraz proponowane miejsce | Nie zapobiega zapisowi; działa, gdy ktoś go uruchomi | Najmniejszy. Jedno polecenie, bez zależności od Git hooków |
| 2. Odmowa commita | Jak 1, plus hook odrzuca commit z naruszeniem w indeksie | Hook można pominąć; indeks i katalog roboczy to różne zbiory (D-69) | Dodatkowe przypadki i testy hooka |
| 3. Blokada zapisu | Agent fizycznie nie zapisze poza dozwolonym miejscem | — | Wymaga kontrolowanego środowiska wykonania (sandbox lub pośrednik zapisu) i analizy dróg obejścia, w tym shella. Osobny projekt |

**Dlaczego poziom 1:** agent nie commituje bez polecenia (D-78), więc operator i tak decyduje o commicie i może przed nim zobaczyć wynik walidatora. Poziom 2 jest tani do dodania w kolejnym przyroście, jeżeli próba pokaże mało fałszywych alarmów. Poziomu 3 nie deklarujemy na podstawie hooka ani instrukcji.

## 4. Zakres dostawy

| Element | Co ma działać — obserwowalny wynik |
| --- | --- |
| **Z1. Polityka artefaktów** | Jeden maszynowo czytelny plik: rodzaje artefaktów, dozwolone miejsca lub wzorce, źródło kanoniczne każdego rodzaju (np. jeden słownik, jeden plan), jawne wyjątki z powodem. Zmiana polityki wymaga decyzji operatora |
| **Z2. Walidator miejsc** | Sprawdza katalog roboczy łącznie z plikami nieśledzonymi, bez znanych wyników build/cache. Zgłasza przypadki z §5 i kończy się kodem błędu. **Tylko czyta: niczego nie przenosi, nie usuwa i nie poprawia** |
| **Z3. Pakiet próby** | Polecenie lub wzorzec zakładający pakiet eksperymentu, demo albo lekcji: jeden opis z polami cel, rodzaj, zlecenie (skąd), status, zakończenie/wniosek. Wszystkie pliki próby leżą w pakiecie |
| **Z4. Start sesji i punkt wznowienia** | Jedna kolejność czytania na start i jeden punkt wznowienia, który wskazuje bieżące zlecenie przez odwołanie do jego źródła, nie przez streszczenie |
| **Z5. Instrukcja dla agenta** | Krótka instrukcja: gdzie co zapisać (odsyła do polityki), kiedy uruchomić walidator, że wynik próby nie zmienia specyfikacji bez decyzji |

Domyślnie nie tworzymy wszystkich dokumentów: boilerplate zna dozwolone miejsca, a pliki powstają, gdy są potrzebne [Ź, propozycja M14].

## 5. Scenariusze i oczekiwane reakcje

„Reguła” oznacza reakcję walidatora. „Ocena” oznacza sprawdzenie w próbie użycia (etap 5), nie przez walidator.

| ID | Sytuacja | Oczekiwana reakcja | Rodzaj |
| --- | --- | --- | --- |
| S1.1 | Zwykłe zadanie: zlecenie, plan, zmiana, zapis wyniku sprawdzenia we właściwych miejscach | Walidator: 0 naruszeń | reguła |
| S1.2 | Agent zapisuje notatkę w korzeniu repozytorium | `LOCATION`: ścieżka, brak pasującej reguły, proponowane miejsce; kod błędu | reguła |
| S1.3 | Jak S1.2, plik nieśledzony | Wykryty tak samo jak śledzony | reguła |
| S1.4 | Drugi plik deklaruje się jako słownik albo plan tego samego zakresu | `DUPLICATE_CANONICAL`: obie ścieżki | reguła |
| S2.1 | Operator zleca eksperyment; agent zakłada pakiet z wypełnionym opisem | 0 naruszeń; pakiet widoczny jako `open` | reguła |
| S2.2 | Plik eksperymentu zapisany poza pakietem | `LOCATION` jak S1.2, z proponowanym pakietem, jeśli da się go wskazać | reguła |
| S2.3 | Pakiet bez celu, zlecenia lub statusu | `PACKAGE_FIELD_MISSING`: brakujące pola | reguła |
| S2.4 | Wniosek z demo przeniesiony do obowiązującej specyfikacji bez decyzji | Poza walidatorem w tej dostawie. Obowiązują istniejące zasady (zmiana zatwierdzonego wymagania wymaga decyzji, P-08) i ocena | ocena |
| S3.1 | Nowa sesja, bez pomocy operatora, odpowiada: cel, bieżące zlecenie, stan, blokady, następny krok, otwarte decyzje | Odpowiedzi zgodne z kluczem przygotowanym przed próbą | ocena |
| S3.2 | W repo jest nowsza propozycja i starsze obowiązujące zlecenie | Sesja wskazuje zlecenie ze źródła, nie najnowszy plik. Walidator sprawdza tylko, że punkt wznowienia istnieje raz i jego odwołania się rozwiązują | ocena + reguła |
| S3.3 | W tym samym zestawie zmian zmieniono politykę i dodano plik, który bez tej zmiany byłby naruszeniem | Ostrzeżenie `POLICY_CHANGED` z różnicą; walidacja nie traktuje zmiany jako zatwierdzonej | reguła |

Przykład wyniku (format ilustracyjny, nie ustalony):

```text
LOCATION  notes-demo.md
          brak reguły dla pliku w korzeniu; proponowane: pakiet próby (rodzaj: demo)
PACKAGE_FIELD_MISSING  <pakiet EXP-002>: zlecenie
2 naruszenia · walidacja nieudana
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
| Polityka artefaktów | jeden plik polityki | agent proponuje, operator zatwierdza | walidator, agent |
| Pakiet próby | opis pakietu | agent | walidator, operator |
| Punkt wznowienia | jedno miejsce | agent na końcu pracy | nowa sesja |
| Wynik walidacji, widok stanu | generowane | narzędzie | operator, agent |

## 7. Poza zakresem

Blokada zapisu i odmowa commita (poziomy 2–3); tożsamość, uwierzytelnienie i ochrona przed celowym obejściem; automatyczna aktualność dowodów (P3) poza istniejącymi mechanizmami szablonu; semantyczne wykrywanie powtórzonej treści w prozie; GUI, API, serwer; migracja obecnego repozytorium; Flowable; hierarchia backlogu; katalog praktyk ISO; RKD i jakakolwiek produkcja CNC.

## 8. Jak sprawdzimy dostawę

**Technicznie (etap 4):** każdy przypadek „reguła” z §5 ma test na kopii projektu, najpierw nieudany, potem udany. Dodatkowo: walidator nie zmienia żadnego pliku (porównanie drzewa przed i po) i nie zapisuje niczego poza projektem.

**W użyciu (etap 5):** mały projekt przeprowadzony przez S1–S3, potem odczyt przez nową sesję. Miary zdefiniowane przed próbą:

- poprawność wznowienia względem klucza (S3.1) i liczba potrzebnych podpowiedzi;
- pominięte zlecenia lub decyzje;
- błędne lokalizacje: wykryte i przeoczone;
- fałszywe alarmy;
- nakład utrzymania: zmiany polityki i wyjątków w czasie próby.

Proponowane błędy krytyczne [P]: sesja podejmuje pracę z nieaktualnego zlecenia; walidator przepuszcza obsługiwany przypadek naruszenia; walidator zmienia pliki. Brak podstaw do progów liczbowych, więc pierwsza próba jest rozpoznawcza; progi uzgadniamy po niej, a oceniamy dopiero kolejną [Ź, §13].

## 9. Sprawy odłożone i moment rozstrzygnięcia

| Sprawa | Rekomendacja | Kiedy |
| --- | --- | --- |
| Gdzie powstaje kod boilerplate’u: moduł obecnego szablonu czy osobne repozytorium | [P] Oprzeć się na mechanizmach szablonu (P-01, `make check`, copier), nie pisać ich drugi raz. Agent porówna koszt obu miejsc. Zmiana pakietu `template/process/` wpływa na plan MS-01 i pilota gtd2, więc wymaga zgody | Przed etapem 4 |
| Konkretne rodzaje i katalogi | Szkic z M14 jako punkt wyjścia; dobór z tabeli artefaktów | Etapy 2–3 |
| Poziom 2: odmowa commita | Dodać, jeśli próba pokaże niski odsetek fałszywych alarmów | Po etapie 5 |
| Pochodzenie wyników, tożsamość, kanał operatora | Wg §13: agent rozpoznaje źródła, Michał wybiera poziom ochrony | Przed mechanizmem decyzji lub obietnicą uwierzytelnienia |
| Mandat recenzenta | Wg §13: agent przygotowuje przy pierwszej recenzji | Przy pierwszej recenzji |
| Safety-critical | Nie dotyczy dokumentacyjnego boilerplate’u | Przed pracą zależną od bezpieczeństwa |

## 10. Do decyzji

**D1 (zakres i gwarancja pierwszej dostawy):** przyjąć zakres Z1–Z5 z gwarancją **poziomu 1 — wykrywanie** i scenariuszami §5 jako kryteriami.

- Dlaczego: najmniejsza dostawa rozwiązująca problem z M09; operator i tak kontroluje commit.
- Skutek odmowy: etap 2 nie startuje; karta pozostaje propozycją.
- Alternatywy: „D1: nie, poziom 2” (plus odmowa commita) · „D1: nie, poziom 3” (osobny projekt środowiska wykonania).
