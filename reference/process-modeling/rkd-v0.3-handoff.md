# Przekazanie RKD — wdrożenie raportu geometrii v0.3

2026-11-10 · A-31. **Gotowy prompt dla Michała do przekazania wykonawcy. Nie został wysłany i nie potwierdza rozpoczęcia implementacji.** Samo znalezienie tego pliku nie jest mandatem. Bezpośrednie polecenie Michała „wykonaj zlecenie z tego pliku” uruchamia opisany zakres. Zgoda na commit dokumentacji laboratorium nie jest zgodą na commit produktu RKD.

## 1. Krótki prompt do wklejenia w sesji wykonawcy

```text
Zlecam wdrożenie raportu geometrii 001 według kontraktu v0.3 w repozytorium
/Users/michal/PycharmProjects/rkd, w TDD, bez commita i pushu.

Przeczytaj i wykonaj zlecenie opisane w:
/Users/michal/PycharmProjects/iso-template-agent/reference/process-modeling/rkd-v0.3-handoff.md

Ten plik zawiera brief, przypięte kontrakty, mapę czytania, granice pracy
i oczekiwany rezultat. Przyjmuję wskazaną v0.3 wraz z jej bazą v0.2 jako
podstawę tej zmiany. To zlecenie implementacji, nie kolejnej recenzji
samego kontraktu; odbiór użyteczności pozostaje moją osobną decyzją.
```

## 2. Brief i rezultat zlecenia

Przyjmij rolę inżyniera Python odpowiedzialnego za ograniczoną zmianę istniejącej implementacji. Operator prowadzi projekt z agentami i ma rozumieć, co jest zadane, a co obliczone. Nie budujemy nowego narzędzia do wszystkich szafek.

**Problem:** raport v0.2 przyjmuje gotową głębokość wieńca299 i oblicza odstęp1. Michał chce zadawać **„Odstęp wieńca górnego od HDF”** i uzyskiwać głębokość wieńca jako wynik. Dla tej konstrukcji:320−20−1=299 mm. Świadomie zmienia się kierunek zależności, nie nominalne wymiary szafki. Szczegóły i wszystkie kryteria są w kontrakcie, nie w nowej tabeli wymagań w tym promptcie.

**Rezultat:** istniejący CLI obsługuje nowe wejście schema2 z `top_back_gap`; oblicza `top_panel_depth`; raport jasno odróżnia dane zadane od obliczeń. Powstają nowe dowody TDD, regresji, czułości testów i rzeczywisty CSV. Wykonawca kończy na dostawie technicznej z jawnymi ograniczeniami, nie wpisuje odbioru Michała.

**Stan zastany według ostatniego odczytu:** v0.2 wykonano i odrębnie sprawdzono; raport R odnotował23 testy raportu,19 strażnika,5 mutacji i8 własnych grup prób. T12/G06 nie zamknięto. To historia wskazanej wersji, nie bieżący wynik nowego kodu. Sprawdź aktualny Git, kartę i pliki RKD — wykonana praca może być w indeksie lub katalogu roboczym, bez commita. Nie odtwarzaj ślepo b1907e0 ani nie nakładaj starego patcha na istniejącą implementację.

## 3. Przypięta podstawa i pierwszeństwo

Repo źródeł kontraktu: `/Users/michal/PycharmProjects/iso-template-agent`.

| Źródło | Dokładna wersja |
| --- | --- |
| [Kontrakt v0.3](rkd-geometry-contract-v0.3.md) | commit `08eaa12d0243dba49283e5755ed44c7a057681d4`; SHA-256 `1983535c76c548b65bb7406a66024467f9e032313489b50033e9f892af41b520` |
| [Baza v0.2](rkd-geometry-contract.md) | commit `16ec55e643b784c43407ec7ea0b854535b218734`; SHA-256 `153f3ef80c35d8a449a1a9d3d93af3b00f8466a54f9321ddb9fb8e892704cdfc` |
| [Wymagania RKD](../../../rkd/RKD-wymagania.md) | spodziewany SHA-256 `50b0a82ae59993939017e888452a2ddf6599de0ae87eb132c875980734efee8e`; zweryfikuj aktualne DEC-54–62 |

Czytaj przypięte pliki przez `git show <commit>:<ścieżka>` albo porównaj hash roboczego pliku. Nie wykonuj checkout/reset. Zmiana źródła wymaga oceny różnicy, nie automatycznego uznania nowej wersji za równoważną.

V0.3 jest dokumentem zmian: trzeba przeczytać także v0.2. Jawne zastąpienia v0.3 mają pierwszeństwo nad starymi technicznymi G/T. Reszta v0.2 pozostaje podstawą. Wymagania domenowe i zasady RKD zachowują własne pierwszeństwo. Historyczne zdania kontraktów „implementacja niezlecona” opisują moment ich opracowania; bieżącym mandatem po przekazaniu jest polecenie Michała z §1. Nie należy wracać z tego powodu do samej recenzji kontraktu.

To zlecenie obejmuje aktualizację starych oczekiwań testowych **wyłącznie w miejscach jawnie zmienionych przez v0.3**, z zachowaniem kontroli niezmienionych własności. Nie dopasowuj wzorca/DEC do kodu, nie usuwaj niezależnych asercji, nie wprowadzaj skip/xfail ani luźniejszych tolerancji. Przy rzeczywistym konflikcie podaj źródła i rekomendację, kontynuując tylko część niezależną.

## 4. Mapa czytania — kolejność i przeznaczenie

`RKD` poniżej = `/Users/michal/PycharmProjects/rkd`; `LAB` = `/Users/michal/PycharmProjects/iso-template-agent`. Czytaj w kolejności, nie całe repozytoria i nie całą historię rozmów.

| Kolejność | Pliki / sekcje | Po co |
| --- | --- | --- |
| 1 — zasady i granice | `RKD/AGENTS.md`, `RKD/README.md`, `RKD/.protected`; dodatkowe instrukcje lokalne, jeśli istnieją dla edytowanych katalogów | Źródła prawdy, ochrona plików, komunikacja i zakres delegowania |
| 2 — stan wykonania | `RKD/doc/core/karta-pracy.md`, `RKD/src/rkd/core/README.md`; szczególnie najnowszy punkt wznowienia | Włączyć zmianę do bieżącej pracy, rozpoznać v0.2 i cudze zmiany |
| 3 — podstawa domenowa | `RKD/RKD-wymagania.md`: DEC-54–62, §5.2 i §6; `RKD/doc/glossary.md` dla używanych pojęć | Wymiary gotowe, bazy, luzy, ograniczenia przyrostu i terminy rozstrzygania OQ |
| 4 — wymagania zmiany | `LAB/reference/process-modeling/rkd-geometry-contract.md`: §1–7 oraz korekty §9; potem **cały** `rkd-geometry-contract-v0.3.md`, w przypiętych wersjach | Jedyna podstawa G/T; wejście, obliczenia, kolejność odmów i kryteria dostawy |
| 5 — uzasadnienie, krótko | `LAB/reference/process-modeling/rkd-construction-reading.md`: §10–11; §2 i §8–9 tylko jeśli potrzebujesz wyjaśnienia konstrukcji | Dlaczego zmieniamy kierunek obliczeń; co jest obserwacją, decyzją i ograniczeniem dowodu |
| 6 — dotychczasowe dowody | `RKD/evidence/geometry-001/README.md`, `source-version.txt`; `LAB/reference/process-modeling/rkd-review/report.md` | Ustalić badaną wersję, sposób odtworzenia i granicę starego PASS; logi szczegółowe tylko w razie potrzeby |
| 7 — testy i wejście | `RKD/tests/core/README.md`, `test_geometry.py`, `test_geometry_report.py`; `RKD/examples/geometry-001.json`; `RKD/tools/check_geometry_mutations.py` | Ocenić wpływ, przygotować literalne nowe oczekiwania przed zmianą implementacji |
| 8 — implementacja | W `RKD/src/rkd/`: `core/model.py`, `core/construction.py`, `adapters/inputs/geometry_json.py`, `adapters/production/geometry_csv.py`, `application/geometry_report.py`, `diagnostics.py`, `__main__.py` | Zmienić istniejącą drogę wejście–obliczenie–raport, z zachowaniem ochrony plików i diagnostyki |

Nie trzeba czytać ISO, materiałów Flowable/TLA+, wszystkich zdjęć szafek ani historycznych prototypów kuchni, żeby wykonać tę zmianę. To źródła innych zagadnień, nie ukryte wymagania v0.3.

## 5. Sposób pracy i miejsce zapisów

1. Ustal stan RKD: HEAD, różnice robocze i indeks, przypięte źródła oraz obszar własnych zmian. Zachowaj cudzą pracę. Brudne drzewo samo w sobie nie jest blokadą; nie czyść go i nie zmieniaj zbiorczo indeksu.
2. W istniejącej karcie RKD zapisz źródło nowego polecenia Michała, wersję kontraktu, krótki plan przed kodem i stan T12. Nie przypisuj daty ani tekstu decyzji właścicielowi bez rzeczywistej wiadomości.
3. Wykonaj TDD zgodnie z v0.3: zapisz rzeczywiste RED/GREEN, przyczynę porażki, nowe i niezmienione oczekiwania. Dobierz małe zmiany techniczne sam. Zachowaj Python i dotychczasowy podział core/adaptery/application; bez nowego frameworka lub ogólnego silnika reguł.
4. Wykonaj wymaganą regresję, siedem mutacji na kopii oraz rzeczywisty CLI. Nie zmieniaj źródeł w celu przeprowadzenia destrukcyjnej próby; porównuj wynik z oczekiwaniami ustalonymi przed kodem.
5. Nowy przykład i dowody zapisuj osobno, zgodnie z §6 v0.3, np. `examples/geometry-001-v2.json` i `evidence/geometry-001-v2/`. Zidentyfikuj wersję kodu, kontraktów i wejścia. Odtworzenie nie może zależeć od przetrwania `/private/tmp`.
6. Utrzymuj w karcie RKD punkt wznowienia: wykonane/pozostałe, źródła, następny krok, blokady z właścicielem. Po kompakcji sprawdź go przed działaniem. Fakty dodatkowej pomocy zapisuj krótko, zgodnie z [pakietem pilota §8.3](rkd-reconnaissance.md#83-granice-pomocy-i-lekki-zapis-interwencji).

**Granice:** zmieniasz tylko zlecony produkt i jego zapisy w RKD. LAB jest źródłem tylko do odczytu; nie poprawiaj tu kontraktu. Nie zmieniaj DEC, wzorców, mechanizmu ochrony, istniejących danych historycznych i cudzych zmian. Bez instalacji systemowych, commitów, tagów, pushu, produkcji, nowych przypadków szafek lub realizacji otwartych tematów CNC/obrzeży/okuć. Dostęp środowiska do RKD musi pozwalać na pracę; wymagane uprawnienie uzyskaj normalnym mechanizmem, nie przez obejście ograniczeń.

## 6. Co oddać prowadzącemu i Michałowi

Krótki raport: **co zmieniono → dowód RED/GREEN → regresja i mutacje → ścieżka rzeczywistego nowego CSV → ograniczenia i następny krok**. W plikach zachowaj:

- wykaz własnych zmian i potwierdzenie zachowania cudzych plików/indeksu;
- mapowanie G/T v0.3 na rzeczywiście wykonane kontrole i ich wyniki, w tym nowe odmowy wersji;
- polecenia odtworzenia i identyfikację badanych źródeł; sprawdzenie hashy rzeczywistych bajtów wejścia/CSV;
- aktualny punkt wznowienia, bez deklaracji odbioru lub niezależnego przeglądu, którego nie było.

Nie proponuj nowej listy wymagań ani nie rozszerzaj implementacji tylko dlatego, że znalazłeś dodatkowy pomysł. Techniczny warunek dostawy określa G06 v0.3; odbiór T12 wykonuje Michał. Odrębny przegląd nowej dostawy należy skoordynować z prowadzącym, nie zastępować autodeklaracją autora. Po dostawie nie zaczynaj kolejnego przyrostu bez polecenia.
