# Przekazanie: uporządkowanie procesu SDLC i narzędzia dla operatora z agentami

2026-11-10 · A-32 · opracowanie na polecenie Michała. **Mapa kontekstu i propozycja pierwszej pracy nowego agenta; nie nowa specyfikacja, decyzja o stosie ani zlecenie implementacji.** Stan źródeł przypięto w §7. Bieżący mandat sprawdza się w aktualnych instrukcjach, decyzjach i punkcie wznowienia, nie w historycznej wypowiedzi „Dalej”.

## 1. Cel przekazania — przeczytaj najpierw

Michał chce sprawnie dostarczać działające oprogramowanie jako jeden operator/developer wspomagany agentami. Po kilku nieudanych podejściach do Kitchen potrzebuje procesu, który pomaga opanować zależności i zmiany, oraz widoków pokazujących wykonane prace, blokady i następne działanie. Informacje mają przetrwać zmianę sesji bez odtwarzania ich z pamięci człowieka. ISO jest źródłem sprawdzonych praktyk; celem nie jest certyfikacja.

**Przedmiot pracy nowego agenta:** uporządkować istniejące interpretacje, model informacji, reguły i granice narzędzia wspomagającego SDLC; pokazać, co już działa, co jest propozycją, czego brakuje i co warto zrobić jako następny ograniczony krok. Robocze określenie „harness SDLC/ISO” oznacza tutaj wsparcie i kontrolę pracy operatora oraz agentów, nie przyjętą nazwę produktu ani zdefiniowaną architekturę. Nie rozszerzaj sam skrótu „IS” z ostatniego polecenia do osobnej domeny lub modułu.

**Rola:** architekt modelu informacyjnego procesu SDLC z kompetencjami inżynierii wymagań, modelowania zachowania, projektowania narzędzi developerskich i oceny dowodów. Łącz perspektywy PO/PM, developera i testera w jednej rekomendacji. Metodę dobieraj do pytania: model pojęć i relacji do danych, kontrakty i tablice decyzji do reguł, diagram sekwencji do współpracy, testy przykładów/kontrprzykładów do zachowania. Formalizuj wyłącznie wybrany, precyzyjny problem; nie zaczynaj od modelu całego ISO.

**Zachowaj trzy rozróżnienia:**

- wymaganie lub zalecenie źródła → lokalnie przyjęta praktyka → jej implementacja; to nie są synonimy;
- zamiar i plan → wykonanie i dowód → decyzja operatora; jeden status „done” nie zastępuje tych informacji;
- proces i jego narzędzie → produkt rozwijany z ich pomocą. Kitchen/RKD nie jest implementacją silnika procesu.

Operator ustala zamiar i zatwierdza zmianę zakresu, przyjęcie ryzyka, odbiór i wydanie. Agent dobiera środki techniczne w przyjętych granicach; eskaluje zmianę kosztu, ryzyka lub zobowiązań wynikającą z wyboru technicznego. Nie wymyśla decyzji i nie uznaje milczenia za zgodę. Commit wymaga polecenia. Kontrakt komunikacji: jeden temat, wynik na początku, konkretna rekomendacja, decyzja na końcu tylko gdy potrzebna; szczegóły w plikach.

### Stan przy przekazaniu

| Przedmiot | Co rzeczywiście mamy | Czego z tego nie wywodzić |
| --- | --- | --- |
| Szablon `template/process/` | Instrukcje, formaty, narzędzia śladu, hooki i testy; własne wymagania w `spec/` | Nie jest kompletną aplikacją zarządzania SDLC; zielone kontrole nie oceniają całej treści laboratorium |
| L1/TextStats | Działająca lekcja edukacyjna, ćwiczenie przejścia do odbioru | Wyniki testów w fabule i odbiór lekcji nie są dowodami Kitchen |
| Model informacji i kontrakty | ERD A-19, macierz kontekstu A-21, kontrakt spóźnionego wyniku P3 | Opis lub diagram nie oznacza wdrożenia, a propozycja nie ustanawia obowiązku |
| Flowable F1–F5 + karta | Ograniczony prototyp Java/BPMN/DMN, trwałość i generowany widok; techniczne próby opisane w raportach | Nie wybrano Flowable jako docelowego stosu. Czytelność karty sprawdzono z pomocą, nie wykazano samodzielnej użyteczności całego narzędzia |
| P3/TLA+ | Ograniczony model sprawdzony TLC, świadkowie i mutacje | Nie dowiedziono całego SDLC, nie wdrożono API ani realnej atomowości magazynu |
| `iso-model-state` | Osobny projekt: historyczny model referencyjny i późniejszy prototyp PY-01 | Nie należy scalać ich funkcji ani przejmować planu drugiego agenta |
| Pilot RKD | Raport geometrii 001 v0.2 wykonany i osobno sprawdzony technicznie; T12/G06 otwarte. Kontrakt v0.3 i prompt gotowe, zlecenia v0.3 nie wysłano | Nie ma odbioru produkcyjnego, zgody na CNC ani dowodu integracji całego web/backend/CNC. Nowy kontrakt nie odnawia starych wyników |

**Dwa tory pozostają rozdzielone.** Ten dokument służy agentowi porządkującemu proces/narzędzie. [Przekazanie RKD v0.3](rkd-v0.3-handoff.md) służy wykonawcy produktu po rzeczywistym zleceniu Michała. Samo czytanie obu nie daje prawa do realizacji obu. Nie kopiuj planu RKD do planu laboratorium.

## 2. Jak powstawał wątek i jak wracaliśmy do celu

To rekonstrukcja tematyczna, nie stenogram. **R** = dostępna w tej rozmowie wypowiedź użytkownika; **D** = dokument/raport; **G** = Git. Daty commitów są datami utrwalenia paczek, nie dowodem czasu każdej czynności. Dostępny kontekst zawiera długi ciąg poleceń i pytań, ale nie kompletny stenogram wszystkich dawnych odpowiedzi. Nie dopowiadam ich treści. Zdarzenia RKD po P3 odtworzono przede wszystkim z D/G; nie przedstawiam ich jako bezpośrednio obserwowanych w obecnej rozmowie.

| Etap i wyzwalacz | Wątek główny / odgałęzienie | Co zostało i jak wróciliśmy do trzonu |
| --- | --- | --- |
| 1. Krytyczna recenzja istniejącego szablonu; doprecyzowanie Kitchen, potem prośba o jedną stronę | Minimalny proces Day 1, kontekst, plany, dowody, koszt obsługi. R: „nie dążymy do certyfikacji” | Kierunek: każda praktyka ma problem, mechanizm i koszt. Materiały propozycji/pakietów nie stały się automatycznie obowiązującym procesem. D: D-76–81 i `KITCHEN-MINIMAL-PROCESS.md` |
| 2. „Napraw oba defekty w TDD” | Z analizy do konkretnej poprawki mechanizmów | Poprawiono interpretację niezerowego kodu runnera i widoczność W5 w pre-commit, zachowując ostrzeżenie. D: `reference/tdd/control-results/`; G: `e63c8da`. Powrót: mechanizacja musi wykrywać konkretny błąd, a nie tylko tworzyć raport |
| 3. Trudność z wyobrażeniem ISO po latach Scrum; TLA+/TLC i Alloy jako trop | Edukacyjny symulator i lekcja L1, od potrzeby przez testy/poprawkę do demo i odbioru | Działający I1/TextStats, G: `5471272`. R: użytkownik przechodził kroki, pytał o otwarte Q1 i wyniki. Powrót: mapa projektu i karta przyrostu mają wspierać rzeczywistą pracę. Wspomnienie Alloy nie dowodzi wykonania modelu w Alloy |
| 4. „Rozmywa mi się cel”, role agentów, niezależność, bramki | Mapy odpowiedzialności, kontekstu, encji i przejść; ślad dwukierunkowy | D-81/82, `process-map/`, G: `0a988e4`. Powrót: wskazywać autora, przedmiot, podstawę i brakującą kontrolę; drugi agent nie daje automatycznie niezależnego osądu. WIT1/5/3 to scenariusze różnych modeli, nie jedna gwarantowana funkcja L1 |
| 5. Udany wcześniejszy projekt `vcs_lite` | Pięciorundowy wywiad: najpierw doświadczenia, potem krytyka modelu | `vcs-lite-interview/findings.md`: część relacji potwierdzono zdarzeniami, część skorygowano. Powrót: rzetelne raporty, czułość testów, zrozumiały następny krok; nie nowy katalog obowiązkowych praktyk |
| 6. Proces oddzielony API od niezaufanego wykonawcy | Kontrakt odbioru, porównanie z raportem drugiego agenta; pytania o rozbieżne interpretacje ISO | `acceptance-contract.md`, `api-contract-comparison.md`; G: `74a8faf`, `a0f9383`. Powrót: najpierw granica odpowiedzialności i semantyka operacji; API nie musi oznaczać HTTP, Jiry lub osobnego serwera |
| 7. PSP/TSP, NASA SWEHB, automotive/medycyna | Poszukiwanie praktycznych instrukcji, kart i przykładów zamiast samych „shall” | Karta rzeczywistej zmiany TSK-11 i jej sprawdzenie, G: `4620016`. Powrót: użyteczna karta dla jednej pracy. Nie przyjęto zbiorczo NASA/PSP ani monitorowania produktywności i harmonogramu |
| 8. „Wszystkie ścieżki”, wymagania/DoD, około 300 plików | Karta i brief modelowania, mapowanie cyklu wydań, audyt precyzji i duplikacji, korekta G5 | G: `d6f932d`, `dd8f353`, `8849a3b`, `a255c9d`. D-87 ustanowił jeden plan/rejestr. Powrót: badać określony zakres i właściwość, rozdzielać strukturę, osiągalność i wykonanie; nie dowodzić bez granic „całego ISO” |
| 9. Zgubienie granicy między dwoma repozytoriami | Wyjaśnienie ograniczonej korekty G5 i kontakt z prowadzącym `iso-model-state` | Z-10/11: tam commit `ea77055`, cztery dokumenty; nie przejęto dalszego planu. Powrót: każde repo ma właściciela bieżącej pracy i osobny mandat. Historyczne polecenie kontaktu nie jest zgodą na nową wiadomość |
| 10. Czy istnieją gotowe silniki? Flowable | F1 dopasowanie, F2 środowisko Java, F3 reguły, F4 BPMN, F5 trwałość; diagramy C4/danych/sekwencji | G: `8fa127b`, `16f5ff8`; później porównanie Python `6df1c90`. Powrót: silnik dostarcza zadania/przejścia/historię/DMN, lecz znaczenie produktów, aktualności i ocen napisaliśmy sami. Brak decyzji o platformie docelowej |
| 11. `07-show` i identyfikatory niezrozumiałe dla operatora | Relacja ISO–Scrum, karta funkcji, słownictwo developera/testera/PO, zapis rozmowy verbatim, generator karty | G: `67920c0`, `cf7bdb6`, `ca8f336`. R: „kontynuuj i napraw test” oraz trudność znalezienia rekomendacji. Powrót: pokazywać sens, stan i działanie; ID zostawić do powiązań. Z-53/55: odpowiedź po objaśnieniu, nie dowód samodzielnej czytelności |
| 12. Kolejne zgubienie celu, struktury i pojęć | Audyt historii repo, mapa czytania, macierz pojęć, bilans Flowable | G: `299edf2`, `6845f79`, `907486c`. Powrót: rozdzielenie szablonu, laboratorium i produktu; sześć pytań operatora zamiast jednej ogromnej hierarchii wszystkiego |
| 13. Czy kontrakt da się zapisać precyzyjnie? | A-19 model informacji → A-21 kontekst → P3 spóźniony wynik → TLA+/TLC → sekwencje z plikami/Git/CI | G: `907486c`, `02b1752`, `16ec55e`. Powrót: jeden sprawdzalny kontrakt; przyjęcie starego wyniku do historii nie daje zaliczenia nowej podstawy. CI/API na diagramie to uczestnicy proponowanej współpracy, nie dowód integracji |
| 14. Przejście do rzeczywistego produktu (D/G) | Rozpoznanie RKD → kontrakt geometrii v0.2 → przekazanie wykonawcy → przegląd | A-12/A-26–28, Z-95–108; G: `16ec55e`, `08eaa12`. Po kompakcji wykonawca wrócił do dawnego mandatu recenzji, choć zmienił kod; wyjaśniono i wznowiono właściwą pracę. Powrót: punkt wznowienia ma wskazywać aktualne zlecenie, nie tylko temat |
| 15. Rzeczywista geometria i oczekiwanie operatora (D/G) | Rowki/montaż/odstęp a wymiar wieńca; v0.3 zmienia kierunek obliczeń | Z-109–116, G: `08eaa12`, `6705f80`. Powrót: zmiana znaczenia wejścia jest zmianą kontraktu/testów, nie etykiety; zachowano dowody v0.2. Częściowego potwierdzenia obliczeń nie uznano za odbiór całości |
| 16. Obecna prośba | Nowy agent ma uporządkować pracę nad procesem i narzędziem | A-32: niniejsze przekazanie. Nie restartujemy eksploracji standardów, nie przenosimy wszystkich dawnych „Dalej” do nowego backlogu |

**Synteza autora:** powtarzał się cykl „potrzeba praktyczna → trudne pojęcie → wyjaśnienie/model/prototyp → sprawdzenie → powrót do użyteczności i zakresu”. Edukacja była potrzebna, lecz mieszała się z projektowaniem oraz wykonaniem. Dlatego nowy agent ma najpierw nazwać przedmiot i moc ustalenia, a dopiero potem wybierać dokument lub technikę. Nie jest to dowód jednej przyczyny wcześniejszych porażek Kitchen.

## 3. Co wynika praktycznie — zachowaj, nie rozbudowuj bez potrzeby

| Obserwacja / dowód | Wniosek dla dalszej pracy | Granica |
| --- | --- | --- |
| Użytkownik wielokrotnie tracił orientację; karta wymagała pomocy (A-11) | Jeden czytelny następny krok, powód blokady i rekomendacja; mapa i karta jako widoki tych samych informacji | Sam nowy format nie dowodzi użyteczności; nie dokładać ręcznej kopii rejestru |
| D-76 i logi TDD pokazują działające zabezpieczenie konkretnej pomyłki | Regułę określić wejściem, odmową, skutkiem i kontrprzykładem; testować niezależnie od całego procesu | GREEN kontroli nie potwierdza poprawności produktu; historyczna regresja test-move miała 7 pass/2 fail — nie pisać „wszystko zielone” |
| A-21 wskazało odmienną moc instrukcji, propozycji i źródeł | Każda reguła powinna mieć źródło, zakres zastosowania i status przyjęcia | Wersja pliku ani jego położenie w reference/ nie rozstrzygają samodzielnie mocy |
| Flowable i PY-01 mają różne kontrakty, mimo wspólnego tematu (A-17) | Najpierw wspólny kontrakt wybranego zachowania, potem porównanie kosztu realizacji | Liczba testów lub funkcji silnika nie wybiera stosu; nie scalać prototypów przez podobne nazwy |
| P3 wykazał rozdział zapisu/zaliczenia/odbioru w ograniczonym modelu | W danych zachować przedmiot, rewizję, wykonanie, wynik i podstawę decyzji | Model przyjmuje prawdziwość pewnych danych środowiska; nie ocenia sam sensu testu i niezależności recenzenta |
| RKD Z-105/106: odnotowany błędny powrót do starego zlecenia | Wznowienie musi skonfrontować mandat, aktualny stan i rzeczywiste zmiany; rozbieżność wymaga wyjaśnienia | Plik przekazania zmniejsza koszt orientacji, lecz nie egzekwuje przeczytania ani rozumienia |
| RKD v0.3 zmienia kierunek zależności przy zachowaniu nominalnego wyniku | Analiza wpływu obejmuje wejścia, obliczenia, testy, kryteria i ważność dowodów | Zgodne liczby jednego przykładu nie dowodzą równoważności kontraktów |

Nadal potrzebujemy osądu treści, wyboru adekwatnych oczekiwań testowych i oceny użyteczności. Można mechanicznie sprawdzić ID, wersję, dozwolone polecenie i obecność wymaganej informacji. Nie można z ich poprawnego formatu wywnioskować prawdy treści, wystarczalności zestawu testów ani jakości decyzji. Odrębny recenzent pomaga przez własne przypadki i źródła, a nie samą etykietę roli. Macierz A-21 L3 wskazuje też nadinterpretację uwagi SI.O7 w lokalnej karcie — zachować lokalny rozdział ról, ale nie przypisywać normie dosłownego zakazu autorstwa, którego ta uwaga nie zawiera.

## 4. Mapa czytania: wejście obowiązkowe, potem tylko trzon

**Najpierw bieżące pliki według root AGENTS:** `template/process/kontrakt-decyzji.md` → `template/process/AGENTS.md` → `AGENTS.md` → `project/plan.md` → `reports/progress.md` → `project/decisions.md` → punkt wznowienia `reference/process-modeling/brief.md`. Odczytaj również D-78 i `reference/process-simulator/collaboration.md`. To obowiązująca kolejność startu, której ta mapa nie skraca. Parametry I1 w kontrakcie są historycznym zakresem lekcji, nie zleceniem nowej realizacji.

Następnie czytaj poniżej **wskazane sekcje**, nie całe drzewo repozytorium. Wersja wszystkich lokalnych dokumentów w analizie: LAB z §7; zmienione bieżące instrukcje/plany sprawdź dodatkowo w katalogu roboczym.

| Kolejność | Dokument / sekcja | Po co i z jaką mocą |
| --- | --- | --- |
| 1 | [Brief](brief.md): „Zamiar i granice systemu — jedna strona” oraz aktualny punkt wznowienia | Cel i granice; rozróżnia ustalenia i propozycje. Stare „następne kroki” niżej nie są aktualnym mandatem |
| 2 | [Plan i rejestr](coverage-map.md): §8.7, A-18–32; §8.8 tylko Z-75–88 oraz Z-101–118 dla podstaw i aktualnego stanu | Jedno miejsce statusu laboratorium. Rozbieżne dawne skróty są historią, nie poleceniem powtórzenia prac |
| 3 | [Pojęcia i kontekst](../process-map/concepts-and-context.md): §2, §6, §12 | Rozdział produktów/repo, moc źródeł, sześć pytań, relacje i L1–L6. Nie zaczynaj nowego słownika obok istniejącego |
| 4 | [Model statyczny](../process-map/static-model.md): §4 | Mały model informacji A-19, niezmienniki i otwarte granice. Logiczna propozycja, nie schemat istniejącej bazy |
| 5 | [Jedno przejście](../process-map/worked-transition.md): §11; [sekwencje](../process-map/p3-sequence.md): §2–3 | Konkretny kontrakt P3 i odróżnienie projektowanej współpracy od rzeczywistego model checking |
| 6 | [Porównanie Flowable/PY-01](../process-map/flowable-trial/python-comparison.md): wniosek, §1–3 i końcowe ograniczenia | Co naprawdę jest zaimplementowane i dlaczego nie mamy dwóch równoważnych realizacji jednego systemu |
| 7 | [Pakiet pilota](rkd-reconnaissance.md): §8.1–8.3 i §8.5; [przegląd](rkd-review/report.md): wniosek i granice | Rzeczywiste doświadczenie procesu, podział właścicieli i błąd wznowienia; bez wchodzenia w całą technologię mebli |

**Warunek zakończenia orientacji:** agent potrafi wskazać cel, trzy odrębne przedmioty (szablon/narzędzie/produkt), jedyny plan swojej pracy, obecny mandat, po jednym istniejącym mechanizmie i otwartym problemie oraz następny ograniczony rezultat. Jeśli nie potrafi, otwiera źródło konkretnej luki, zamiast czytać wszystkie archiwa.

### Lektura na żądanie — wybierz pytanie

| Pytanie | Źródło / zakres | Kiedy się zatrzymać |
| --- | --- | --- |
| Skąd bierze się przyrostowość, role, produkty pracy i ślad? | ISO: rozdz. 01, 04, 05 §5.1–5.3; 06/07 cele i odpowiednie zadanie; 08 role; 09 wstęp, WP.13/14/19/22/23 według badanego twierdzenia. Ścieżki w §7 | Po ustaleniu konkretnej przesłanki i jej mocy. Rozdział 01 opisuje guidelines i wyłącza software safety-critical; nie zakładać automatycznej adekwatności do sterowania CNC |
| Jak norma ma się do Scrum? | [iso-and-scrum.md](../process-map/iso-and-scrum.md), wskazane tam rozdziały i grafiki ISO | Po rozdzieleniu oczekiwanych informacji/rezultatów od metody organizacji pracy; nie wdrażać drugiej metodyki |
| Jakie praktyki są opcjonalne i skąd kontekst? | [konspekt operacyjny](../OPERATIONAL-CONTEXT-AND-PRACTICE-ROLLOUT.md), [propozycja pakietów](../PROPOSAL-CONTEXT-AND-PRACTICE-PACKAGES.md), [role/kontekst](../OPERATOR-AGENT-ROLES-AND-CONTEXT.md) | Wybrać tylko praktykę uzasadnioną problemem. Te propozycje nie są automatycznym katalogiem reguł obowiązkowych |
| Co już kontroluje szablon? | [karta zachowania](../process-map/change-card-check.md): tabela C1–C10; potem odpowiedni kod `template/process/tools/` i test | Po potwierdzeniu konkretnej reguły i ograniczenia. W5 pozostaje ostrzeżeniem |
| Co oznacza model API? | [kontrakt odbioru](../process-map/acceptance-contract.md) i [porównanie](../process-map/api-contract-comparison.md) | Nie uznać historycznego raportu drugiego repo za jego bieżący plan |
| Czy kryteria modelu są przyjęte? | [acceptance.md](acceptance.md): nota po audycie; [coverage-map](coverage-map.md): §8.2/8.5; D-85 i decyzje źródłowe modelu | Oddzielić propozycje AC od faktycznego DoD. Nie zamykać kryterium przez oznaczenie „N/A” bez podstawy |
| Co dokładnie sprawdzono formalnie? | [raport P3](../process-map/p3-tla/report.md), następnie `p3-formal-map.md`, dopiero przy pytaniu o własność `P3.tla`/cfg/log | 58 uruchomień i 8 testów runnera to historyczny wynik ograniczonej próby; horyzont 8 akcji, bez dowodu postępu lub realnej bazy |
| Co operator faktycznie rozumiał? | [zapis kart verbatim](../process-map/operator-preview/textstats-walkthrough-verbatim.md): §12/20/21; [mapa pól](../process-map/operator-preview/textstats-card-data-map.md); Z-53/55 | Rozróżnić przykład rozmowy, zapis rzeczywistej odpowiedzi i próbę z pomocą |
| Jak czytać cały inwentarz repo? | [audyt](../repository-audit/README.md): §2–4, §6–7; dopiero potem wykaz TSV | Audyt na ca8f336, nie dzisiejszy kompletny wykaz; później doszły P3 i RKD. Nie powtarzać audytu wszystkich plików bez potrzeby |
| Co dał wywiad z innym agentem? | [findings.md](../vcs-lite-interview/findings.md) | Tylko sprawdzone zdarzenia i ograniczenia; odpowiedź retrospektywna nie jest dostępem do dawnego rozumowania |
| Na czym stoi bieżący pilot? | [handoff RKD](rkd-v0.3-handoff.md), [v0.3](rkd-geometry-contract-v0.3.md) i przypięta [v0.2](rkd-geometry-contract.md); po potrzebie bieżąca karta RKD | Czytać dla wpływu zmiany na proces. Implementacja należy do oddzielnego wykonawcy po zleceniu |

## 5. Czego na początku NIE analizować

To ograniczenie uwagi, **nie polecenie usuwania ani ignorowania obowiązującej instrukcji**.

| Materiał | Dlaczego pominąć teraz | Kiedy wrócić |
| --- | --- | --- |
| Całe logi sesji Codex/Claude, wszystkie wiadomości wywiadu i każdy diff Git | Można ponownie zgubić przedmiot; ta rekonstrukcja i raporty wskazują źródła zdarzeń | Konkretna sporna decyzja, chronologia lub twierdzenie bez dowodu |
| `archive/`, dawne plany L1, `planning-examples/`, `repository-evolution/` | Historia i dydaktyka; część repo-evolution jest fikcyjną historią TextStats, nie prawdziwym Git | Wyjaśnienie lekcji lub migracji, nie ustalanie obecnego mandatu |
| Cały kod Flowable i źródła biblioteki, dawne UI z diagramu producenta | W tej chwili porządkujemy intencję i kontrakt; możliwości biblioteki ≠ funkcje naszego narzędzia | Konkretny wybór realizacji po ustaleniu zachowania; porównanie A-17 jest pierwszym filtrem |
| Wszystkie TLA logi, mutanty, dawne E3/E4/WIT i modele całego `iso-model-state` | Badania mają własny zakres; pełne czytanie może reaktywować porzucony cel kompletności | Badanie wskazanej własności lub różnicy semantyki. Najpierw aktualny PLAN tamtego repo |
| Pełne NASA/PSP/TSP/ASPICE, wszystkie PDF-y `docs/sources/`, annexy ISO | Były tropami doboru praktyk, nie przyjętym zakresem narzędzia | Brak konkretnej praktyki i pytanie, którego istniejące źródła nie rozstrzygają |
| Całe cabinetry-wisdom, zdjęcia, obróbki i konfiguracje mebli RKD | To domena produktu. Potrzebujemy obserwacji obiegu pracy, nie nowego audytu geometrii | Interpretacja konkretnego błędu kontraktu/śladu; nadal bez edycji źródłowego repo |
| `.tooling/`, `target/`, cache i zawartość `.runs/` | Szczegóły środowiska nie wyjaśniają zamiaru. `.runs/` może zawierać stan, więc nie usuwać | Odtworzenie konkretnego przebiegu lub diagnoza środowiska |
| Nieśledzone `temp_rozmowa_pojecia.md` i `ISO 29110 a nasz model śladu.md` | Materiały U; nie mają przypiętej wersji Git ani mocy nowej decyzji. Macierz A-21 już opracowuje pierwszy | Sporna interpretacja fragmentu; najpierw zachować wersję i ustalić rolę materiału, nie dodawać go zbiorczo do commita |

## 6. Pierwsza praca nowego agenta — rekomendacja do przekazania

**Nie proponuję kolejnego modelu obok istniejących.** Rekomenduję krótki przegląd spójności istniejących warstw na jednym znanym przekroju P3, z doświadczeniem wznowienia RKD jako rzeczywistym kontrprzykładem. Ma dać odpowiedź, czego brakuje do użytecznego wsparcia pracy; nie zakłada, że właśnie P3 będzie pierwszą funkcją produkcyjną.

| Krok | Metoda i istniejąca podstawa | Rezultat / warunek zakończenia |
| --- | --- | --- |
| 1. Ustalić obowiązujący obraz | Porównać bieżący mandat/plan ze stroną zamiaru i A-21; rozdzielić osie: cel, produkt, norma/polityka, dane, zachowanie, rola, dowód, widok | Krótka tabela „obszar → wiążące źródło/wersja → obecny mechanizm → luka”. Każda pozycja odsyła do źródła albo jawnej niewiadomej; żadna nowa reguła nie podszywa się pod ISO |
| 2. Prześledzić jedną operację | A-19/P3: aktor i mandat → wersje wejść → polecenie → warunek/odmowa → zapis → wyliczony stan → komunikat operatora. Skonfrontować z pomyłką wznowienia RKD | Jedna macierz „da się wyliczyć / trzeba ocenić / brakuje danych”. Każda proponowana kontrola ma konkretny błąd, koszt i próbę, która ją podważa; nie przypisuje wznowienia agentowi modelu P3 |
| 3. Przygotować jedną rekomendację dalszego przyrostu | Porównanie wartości małego narzędzia z poprawą istniejącego widoku/kontraktu; użycie wyników Flowable/PY-01 bez domyślnej migracji | Zakres, wyłączenia, mierzalny wynik, sposób sprawdzenia i koszt utrzymania. Operator może przyjąć/odrzucić gotową propozycję. Bez kodowania lub nowej bramki przed upoważnieniem |

Wynik dopisz w najwłaściwszym istniejącym dokumencie (macierz/model/kontrakt), z krótkim odsyłaczem z tego przekazania. Status prac i dowody utrzymuj wyłącznie w `coverage-map.md` §8.7–8.8, punkt wznowienia w briefie. Powyższe jest propozycją pracy odbiorcy, nie drugim planem wykonania ani zmianą kolejności RKD.

### Pytania odłożone do właściwego momentu

| Sprawa / stan | Właściciel i następny krok | Kiedy potrzebna odpowiedź |
| --- | --- | --- |
| Granica produktu narzędzia i własności stanu między repozytorium/narzędziem | Agent przygotuje propozycję na podstawie A-18–21; Michał rozstrzyga zmianę przyjętych granic | Przed implementacją trwałego zapisu i integracji, nie przed tym przeglądem |
| Python czy Flowable, CLI/GUI/HTTP | Agent porówna najprostsze realizacje jednego uzgodnionego kontraktu; skutki kosztowe/zakresowe przedstawi operatorowi | Po określeniu pierwszego operacyjnego zakresu; prototyp nie wybiera za nas |
| Przypadkowe błędy a celowe obejścia, tożsamość i recenzja | Agent opisze granicę zaufania; Michał rozstrzygnie wymagany poziom ochrony | Przed egzekwowaniem operacyjnych uprawnień; etykieta autora/hook nie uwierzytelnia |
| L1–L6 macierzy, w tym znaczenie WR | Właściciele i kroki już w A-21 §12.5; nie tworzyć konkurencyjnego rejestru | Gdy dane pojęcie/reguła staje się wejściem wybranego kontraktu |
| v0.3 RKD i T12/G06 | Michał zleca wykonawcy v0.3; wykonawca utrzymuje kartę; Michał odbiera wynik | Oddzielny tor produktu. Nie wymuszać odbioru starego kierunku obliczeń |
| Dane/zobowiązania/środowisko docelowe, sterowanie CNC i bezpieczeństwo fizyczne | Operator z pomocą eksperta domenowego, agent wskazuje zależne dowody | Przed zależną integracją lub rzeczywistą produkcją; nie zakładać, że ryzyko jest wyłącznie finansowe |

**Sprawdzenie wartości przekazania:** nowy agent najpierw odtwarza cel, mandat, stan, granice i następne działanie ze wskazanych plików; dopiero potem porównujemy odpowiedź ze źródłami. Zapisujemy potrzebne dopowiedzenia, przeoczone decyzje, błędnie przeniesione dowody i nakład aktualizacji dokumentów. Czas orientacji mierzymy tylko jako koszt odtworzenia kontekstu, nie produktywność człowieka. Nie mamy wartości bazowych ani progów sukcesu; pierwsza próba je dostarczy, a akceptowalny koszt i krytyczne pominięcia uzgodnimy przed kolejną oceną. Takiej próby na nowym agencie w A-32 jeszcze nie wykonano.

## 7. Wersje i moc źródeł

**Migawka analizy:** repo `iso-template-agent`, commit **`6705f8079dc1e968fd3a909d829dff7b159afd7f`** (dalej LAB). Obejmuje wszystkie lokalne dokumenty linkowane wyżej, poza niniejszym nowym plikiem i uzupełnieniami A-32/Z-117–118/punktu wznowienia. Przy rozpoczęciu analizy nie było zmian śledzonych; dwa nieśledzone pliki U pozostawiono bez zmian.

Wspólna wersja LAB wskazuje jednoznaczne bajty każdego dokumentu; nie potrzebujemy osobnych numerów wersji dla każdej tabeli. **Czytanie historycznej wersji nie oznacza przywracania jej w katalogu roboczym.** Przykład z katalogu tego repo:

```sh
git show 6705f8079dc1e968fd3a909d829dff7b159afd7f:reference/process-map/static-model.md
git log --follow -- reference/process-map/static-model.md
```

Do obowiązujących instrukcji i stanu pracy używaj także bieżących plików; przy zmianie porównaj różnicę i źródło decyzji. Późniejsza data sama nie rozstrzyga konfliktu. Zestaw poniżej przypina wyniki i źródła zewnętrzne, nie stanowi polecenia checkout/reset.

| Źródło | Dokładna podstawa / co ona oznacza |
| --- | --- |
| Główna mapa dokumentów i historia do A-31 | LAB. W szczególności brief, coverage-map, decisions, A-19, A-21, P3, raporty prototypów i RKD wskazane wyżej |
| Lokalna treść ISO | Repo `../iso-29110-5-1`, **`d62e8c0d5bcbe0ffcd865727b39578f77f53c16c`**; śledzone rozdziały `chapters/` bez zmian przy odczycie. Drzewo repo nie jest całe czyste: usunięty PDF oraz nieśledzone pliki; nie korzystamy z `all.md` jako przypiętego źródła |
| Granice/metodyka/diagramy | `chapters/01-scope.md`, `04-naming-diagramming-and-definitions-conventions.md`, `05-overview.md`; oględziny `assets/` opisane w `iso-and-scrum.md`. Niniejsza praca nie ponawiała oględzin wszystkich obrazów |
| PM, SI, role, produkty pracy | `chapters/06-project-management-pm-process.md`, `07-software-implementation-si-process.md`, `08-description-of-roles.md`, `09-description-of-work-products.md`. Dla tezy wskazuj cel/zadanie/WP i status tekstu, nie tylko katalog „ISO” |
| PY-01 i bieżący plan drugiego projektu | `../iso-model-state`, **`f74f55f2ea68d30fca22b4ddf7c9d05eb9ad82cb`**, czyste drzewo przy odczycie. `PLAN.md` kieruje na profil PY-P1; E3/E4 zakończone badawczo z niespełnionymi/nierozstrzygniętymi zobowiązaniami, nie odebrane. Nie reaktywować ich z dawnego A-03 |
| Porównanie implementacji A-17 | Flowable badane na **`6845f799a57cdb2269879995c0b7bb92be9434fa`**; PY-01 na powyższym f74f55f; raport utrwalony w `6df1c90`. Historycznie uruchomione 71/71 i 77/77, nie regresja wykonana przy A-32 |
| P3 model i raport | Utrwalone w `02b1752`, dostępne w LAB. Raport zawiera hashe badanego modelu i konfiguracji; sześć mutantów nie dowodzi kompletności dowolnej przestrzeni |
| Pilot RKD v0.2 | Kontrakt **`16ec55e643b784c43407ec7ea0b854535b218734`**, tag `baseline-03-kontrakt-pilota-rkd`; SHA-256 `153f3ef80c35d8a449a1a9d3d93af3b00f8466a54f9321ddb9fb8e892704cdfc` |
| Zmiana RKD v0.3 | Kontrakt **`08eaa12d0243dba49283e5755ed44c7a057681d4`**; SHA-256 `1983535c76c548b65bb7406a66024467f9e032313489b50033e9f892af41b520`. Prompt na LAB, niewysłany |
| Rzeczywista implementacja RKD | HEAD **`b1907e05beff06b0bc26ccd9f9c87f572eeb3058`** nie zawiera całej dostawy. Przy odczycie są zmiany w indeksie i cudze pliki; nie utożsamiać HEAD z przeglądaną wersją. Podstawę odtworzenia wskazuje raport R: `source-version.txt` SHA-256 `63e86b9dac09532fd4d70ffeae5acef0c64b19baf56fcd583956b0aa2675d196`, `implementation.patch` SHA-256 `27cac2b64e88d9981164405bbcd9b4ff1cfa93ba9aa35acf69c1e24690886e13` |
| Historia inwentarza repo | `reference/repository-audit/README.md` i jego wykaz dotyczą **`ca8f336`**, nie aktualnej liczby plików. Wyniki zachowują znaczenie dla tamtej wersji |

**Moc źródeł:** treść normy/guide, lokalna decyzja, propozycja autora, model, przykład i wynik wykonania to różne klasy. Rozdział 09 pozwala łączyć informacje; nie wynika z tego prawo do utraty treści lub podstawy oceny. Zalecenie czytelności kodów WP.XX nie zakazuje identyfikatorów konkretnych wymagań. SI.O7 uwaga 2 dotyczy warunków obiektywnej oceny; lokalny rozdział autora/recenzenta ma dodatkową podstawę w decyzjach. Niniejszy dokument nie przeprowadza ponownego audytu zgodności z ISO.

## 8. Gotowy prompt do przekazania

Wklejenie poniższego jako polecenia jest zleceniem **przeglądu i rekomendacji**, nie implementacji narzędzia lub RKD. Sam zapis promptu niczego nie uruchamia.

```text
Uporządkuj istniejący opis procesu SDLC i narzędzia wspierającego pracę
jednego operatora/developera z agentami. Przyjmij rolę architekta modelu
informacyjnego SDLC i inżyniera wymagań.

Repo: /Users/michal/PycharmProjects/iso-template-agent
Przeczytaj obowiązujące AGENTS i wskazany tam start sesji, następnie:
reference/process-modeling/process-tool-handoff.md

Wykonaj ograniczony przegląd z §6, zaczynając od mapy czytania §4.
Zachowaj podział: szablon, modele/prototypy narzędzia, produkt RKD.
Użyj istniejących A-19/A-21/P3. Rozróżnij źródło ISO, przyjętą lokalną
regułę, propozycję, implementację i dowód. Przygotuj jedną rekomendację
następnego małego przyrostu; wyjaśnij, czego obecne mechanizmy nie zapewniają.
Nie wdrażaj nowej architektury, nie zmieniaj innych repozytoriów, nie wysyłaj
wiadomości innym agentom, nie commituj ani nie uruchamiaj produkcji.
Nie przejmuj zlecenia RKD v0.3. Stan i wynik zapisz w istniejącym planie/
rejestrze wskazanym przez AGENTS; zakończ krótkim meldunkiem po polsku.
```

## 9. Wykonanie tego przekazania i ograniczenia

Odczytano dostępny przebieg rozmowy, obowiązujące instrukcje, plan/decyzje i wskazane wyżej sekcje źródeł; wykorzystano historię i zakres commitów, istniejący audyt oraz raporty wykonania. Zestawiono bieżący stan Git trzech repozytoriów źródłowych. Nie odtwarzano każdego starego polecenia ani pełnej historii wszystkich sesji. Rekonstrukcja wskazuje źródło zdarzenia, a nie rzekomy dostęp do pamięci dawnych agentów.

Nie uruchamiano na nowo testów Flowable, PY-01, TLC, produktu RKD ani lekcji L1. Historyczne wyniki przywołane wyżej są odczytem przypiętych dowodów. Nie zmieniono kodu, pakietu, danych produktu lub drugiego repozytorium; nie skontaktowano się z wykonawcami. Kontrole samego zapisu i wersji: Z-118 w jedynym rejestrze. Nie wykonano nowej niezależnej recenzji ani próby wznowienia przez nowego agenta.


## 10. Uzupełnienie: miejsca artefaktów i kontrola przyrostu plików

2026-11-10 · A-33 · pytanie Michała po przygotowaniu przekazania: jak zapewnić konkretne miejsca plików i zapobiegać dowolnemu rozrzucaniu materiałów, zwłaszcza eksperymentów, demonstracji i edukacji. **Poniżej rekomendacja, nie przyjęta polityka, wykonana reorganizacja ani zlecenie implementacji.** To uzupełnienie nie zmienia migawki LAB z §7.

### Co już istnieje i dlaczego nie wystarcza

- `template/process/AGENTS.md` rozdziela process/project/spec/records/reports/reference i wskazuje kanoniczne pliki. To instrukcja; nie jest kontrolą dopuszczalności każdej nowej ścieżki.
- `template/process/tools/check_refs.py` sprawdza wybrane odwołania w plikach śledzonych, pomija m.in. reference/ i archive/. Istniejący link nie dowodzi właściwego miejsca nowego pliku; plik nieśledzony nie uczestniczy w tym domyślnym skanie.
- `template/process/hooks/pre-commit` sprawdza migawkę indeksu, ślad i aktualność wybranych raportów oraz opcjonalną mapę ekranów. Moduł navigation dotyczy ekranów produktu, nie katalogu artefaktów repozytorium. W odczytanych kontrolach nie ma ogólnej reguły odmowy nowej, niesklasyfikowanej ścieżki.
- D-78 i D-87 dają niektórym dokumentom reference/ moc lokalnej instrukcji/koordynacji. Nie można uznać całego katalogu za informacyjny ani przenieść go hurtowo bez sprawdzenia zależności.

### Rekomendacja: polityka miejsc, wydzielone próby i walidator

Najpierw zachować istniejący układ. Opisać mały, maszynowo czytelny kontrakt repozytorium (np. przyszłe `project/artifacts.toml`): rodzaje artefaktów, kanoniczne miejsca, dozwolone wzorce i jawne istniejące wyjątki. To polityka układu, nie manifest wejść każdego testu ani ręczny wykaz wszystkich plików. Stabilny rdzeń ma konkretne ścieżki; kod i dowody mają ograniczone wzorce w określonym pakiecie.

Dwie osie: **przedmiot/zakres** (szablon, projektowane narzędzie, konkretna próba) i **funkcja/moc** (reguła, specyfikacja, słownik, rejestr, dowód, widok, informacja). Folder ułatwia znalezienie, ale nie zatwierdza treści. Metadane można dziedziczyć z opisu pakietu; nie trzeba nagłówka z kilkunastoma polami w każdym logu. Status przyjęcia musi wskazywać rzeczywistą decyzję dla właściwej wersji, a nie wartość wpisaną przez agenta.

Proponowane miejsca nowych prac:

| Rodzaj | Miejsce / zasada |
| --- | --- |
| Dystrybuowany proces i jego kod | Istniejące template/process/; zmiana wpływa na odbiorców i wymaga właściwego zakresu oraz testów |
| Wymagania i słownik szablonu | Istniejące spec/ oraz spec/glossary.md; nie dopisywać tam wymagań całego przyszłego narzędzia |
| Decyzje/plany/rejestry/dowody/widoki | Zachować project/, records/, reports/ i jawny wyjątek bieżącego laboratorium D-87; reports/ generowane |
| Źródła ISO | Wskazane, wersjonowane repo źródłowe; nie mnożyć kopii o nieustalonej wersji |
| Nowy eksperyment, demo lub lekcja | Jeden pakiet, np. reference/experiments/EXP-001/; jeden README z celem, statusem, źródłami i zakończeniem, a src/, tests/, evidence/ tylko gdy potrzebne |
| Przyszły produkt narzędzia | Własny zakres/specyfikacja/kod/testy po wyborze granicy produktu; nie uznawać go za eksperyment wyłącznie dlatego, że powstał w reference/ |

Istniejące L1/Flowable/P3 można zarejestrować pod obecnymi ścieżkami. Nowy katalog eksperymentów nie wymaga ich natychmiastowej migracji. Utworzenie pakietu powinno wynikać ze zleconej próby, a nie legalizować dowolnego nowego celu. Rejestr ma jedną pozycję na pakiet; inwentarz plików i mapa czytania są wyliczane. Generator tworzenia pakietu może pomóc, ale sam nie egzekwuje polityki.

### Co ma sprawdzać mechanizm

1. Nowa ścieżka należy do dokładnie jednego dopuszczonego obszaru albo jawnego wyjątku; plik luźny w korzeniu i nieznany pakiet zgłaszają konkretny błąd i proponowane miejsce.
2. Nie można zadeklarować drugiego kanonicznego słownika/planu dla tego samego zakresu. Kontrola wykrywa duplikację deklaracji; semantycznie ukrytej drugiej specyfikacji w prozie nie wykryje niezawodnie.
3. Pakiet ma cel, rodzaj, status i źródło zlecenia; referencje istnieją, dokument wskazuje wynik albo następny krok. Referencja nie dowodzi sama prawomocności lub sensu zlecenia.
4. Kontrola katalogu roboczego obejmuje też nowe nieśledzone pliki; kontrola commita ocenia indeks. Oddzielne reguły dla znanych wyników build/cache; samo dodanie do .gitignore nie powinno zwalniać nowej dokumentacji z klasyfikacji. Nie wymuszać dodawania do Git cudzych plików wejściowych zastanych na początku.
5. Zmiana polityki w tej samej paczce nie może automatycznie usprawiedliwiać wcześniej niedozwolonych zmian: trzeba pokazać różnicę polityki i właściwe upoważnienie. Dla ochrony przed celowym obejściem kontroler/polityka muszą być poza uprawnieniami wykonawcy.

**Wykrywanie a zapobieganie:** kontrola końca zadania lub hook wykrywa/odrzuca rezultat, ale nie uniemożliwia utworzenia pliku. Jeśli wymaganie brzmi dosłownie „agent nie może zapisać poza zakresem”, potrzebny jest zewnętrznie skonfigurowany sandbox lub pośrednik operacji plikowych z ograniczonymi prawami; także shell i inne drogi zapisu muszą podlegać ograniczeniu. Osobny worktree izoluje zmiany, lecz sam nie ogranicza uprawnień. Obecny agent z szerokim zapisem do repo nie daje tej gwarancji. CI może egzekwować przyjęcie zmian, ale konfiguracji takiej ochrony w tej pracy nie wdrożono.

### Najmniejsze dalsze działanie i ocena kosztu

Rekomendacja: przygotować politykę na obecnych ścieżkach i sprawdzić na kopii cztery przypadki: poprawny nowy eksperyment, luźny dokument w korzeniu, zduplikowany kanoniczny rejestr oraz próba przeniesienia wyniku demo do obowiązującej specyfikacji bez podstawy decyzji. Ostatni przypadek pozwala sprawdzić wymaganą informację i upoważnienie w uzgodnionym modelu; nie dowodzi oceny znaczenia tekstu. Dopiero potem uzgodnić wdrożenie i ewentualną migrację. Nie zaczynać od przenoszenia setek plików.

Koszt: utrzymanie jednej polityki i krótkiego opisu nowej próby, aktualizacja wyjątków tylko ze zmianą układu; brak ręcznego katalogowania każdej klasy i logu. Efekt: odsetek nowych plików z jednoznacznym miejscem, wykryte błędne ścieżki i fałszywe alarmy, czas znalezienia źródła oraz nakład obsługi. Zbierać wynik pierwszej próby, bez wymyślonego progu. Jeśli utrzymanie wpisów kosztuje więcej niż porządek, uprościć kategorie/wzorce przed dodaniem nowych pól. Agent przygotowuje projekt polityki; zmianę obowiązujących reguł i migrację zatwierdza operator. To temat odłożony do zlecenia, nie automatyczna kontynuacja A-32 ani v0.3 RKD.


## 11. Kolejność prac po doprecyzowaniu: nowy boilerplate

2026-11-10 · A-34 · **proponowany plan według zależności, nie zgoda na wykonanie etapów ani nowa specyfikacja.** Źródło: [dialog verbatim](boilerplate-conversation-verbatim.md), M01–M22; M12 precyzuje przedmiot, M22 zleca zapis i planowanie. Plan i statusy prac laboratoryjnych nadal wyłącznie w coverage-map §8.7–8.8. Poniższe numery określają zależności propozycji, nie status przyjętych zleceń.

**Korekta zakresu względem §10:** propozycja minimalnej zmiany istniejących ścieżek odpowiadała wcześniejszemu pytaniu M09. Późniejsze M12 wskazuje nowy projekt/boilerplate. Nie planujemy więc przenosin obecnego laboratorium. To repo służy teraz jako źródło doświadczeń i miejsce przygotowania; lokalizacja nowego produktu i ewentualna zmiana dystrybuowanego pakietu pozostają do ustalenia przed implementacją. Nie zmieniamy planu RKD ani iso-model-state.

### 11.1 Jeden cel i rozdzielenie tematów

**Ustalony kierunek:** nowy boilerplate ma dawać konkretne miejsca artefaktów i ograniczać ich rozrzucanie, również podczas zlecanych eksperymentów, demo i nauki. Szerszy zamiar nadal obejmuje odciążenie pamięci operatora i wsparcie SDLC z agentami. Nie uzgodniono jeszcze całego zakresu ani kryteriów pierwszej dostawy boilerplate’u.

**Rekomendowany pierwszy rezultat:** z boilerplate’u można utworzyć mały projekt, znaleźć obowiązujące ustalenia i następny krok, przeprowadzić jedno zadanie oraz założyć wydzieloną próbę; kontrola wykrywa nowe artefakty zapisane poza dozwolonym miejscem. Egzekwowanie bieżących zgód, realna kontrola tożsamości, pełny graf dowodów, API/UI i wykonanie reguły P3 nie są domyślną częścią tego rezultatu. Wymóg fizycznego uniemożliwienia zapisu byłby osobnym rozszerzeniem granicy wykonania i musi zostać rozstrzygnięty przed deklaracją takiej gwarancji.

| Wątek z dialogu | Rola w dalszej pracy | Miejsce / moment |
| --- | --- | --- |
| Handoff i pięć pytań do nowego agenta (M01–08) | Przekazanie kontekstu; pytania są opcjonalnym ćwiczeniem, nie testem przekonania do rozwiązania | Handoff już istnieje. Nowy agent porównuje hipotezy ze źródłami; brak potrzeby nowego kursu ISO przed pracą |
| Stałe miejsca i ochrona przed rozrzucaniem plików (M09–14) | Główny problem pierwszego boilerplate’u | Etapy 1–5 poniżej |
| ECSS/NASA/arc42/Diátaxis (M12–14) | Źródła wzorców do konkretnych braków | W etapie 2 dobrać definicję artefaktu i rozdział lekcji od instrukcji; arc42 dopiero do opisu potrzebnej architektury. Nie czytać i nie wdrażać wszystkich materiałów |
| Czy diagramy mogą zastąpić prozę? (M15–16) | Wybór sposobu wyrażania informacji | Diagram struktury uzupełnia etap 2, tabela reguł etap 3. Forma zapisu nie jest celem dostawy |
| Stary wynik i podstawa sprawdzenia (M17–21) | Przykład sprawdzający, czy pojęcia i relacje są jednoznaczne | Użyć w etapie 2 jako próby modelu. Dalszy wykonywalny mechanizm aktualności to odłożona gałąź, bez automatycznego rozszerzenia boilerplate’u |

### 11.2 Zależności i wyniki etapów

| Etap | Od czego zależy / dlaczego w tej kolejności | Rezultat | Warunek zakończenia / odpowiedzialność |
| --- | --- | --- | --- |
| **1. Kontrakt pierwszej dostawy** | Ustalony problem i M12. Najpierw wynik użytkowy, potem środki; obecne drzewo katalogów jest tylko propozycją | Krótka karta: użytkownik, trzy scenariusze (zwykłe zadanie, eksperyment, wznowienie), zakres/wyłączenia, oczekiwane reakcje oraz czy wymagamy wykrywania, czy rzeczywistej odmowy zapisu | Agent przygotowuje kompletną propozycję; Michał rozstrzyga zakres i granicę gwarancji. Scenariusze mają obserwowalny wynik. Nie trzeba określać całej przyszłej aplikacji |
| **2. Minimalny model informacji i źródeł** | Etap 1. Bez ustalenia znaczenia artefaktów foldery tylko segregują nazwy | Jedna tabela: typ artefaktu → cel → zakres → źródło kanoniczne → status → właściciel → potrzebne relacje. Mały słownik i opcjonalny ERD korzystające z istniejących A-19/A-21 | Dla elementów trzech scenariuszy wiadomo, co jest instrukcją, propozycją, wykonaniem lub widokiem; nie ma dwóch źródeł tej samej informacji. Przykład B1/B2 ujawnia granicę wersji bez budowania silnika. Agent opracowuje, zmiany przyjętych ustaleń przedkłada U |
| **3. Kontrakt organizacji i kontroli** | Etapy 1–2. Dopiero wiemy, co kontrolujemy, kto pisze i gdzie | Polityka miejsc, minimalne wzorce, sposób zakładania eksperymentu, wynik walidacji i wyjątki. Tabela przypadków: poprawny zapis, plik poza miejscem, nieznana próba, duplikacja kanonicznego źródła, brak podstawy obowiązywania | Oczekiwania ustalone przed kodem; jawnie wskazane kontrole strukturalne i kwestie wymagające oceny. Nie obiecywać semantycznego wykrycia każdej sprzecznej prozy. Agent przygotowuje, operator przyjmuje nowe obowiązujące reguły przed ich egzekwowaniem |
| **4. Najmniejsza implementacja w TDD** | Przyjęty zakres i kontrakt z 1–3 oraz zlecenie wykonania. Stos dobieramy do wymaganych operacji, nie do wcześniejszych eksperymentów Flowable | Generator boilerplate’u i walidator w zakresie potrzebnym do scenariuszy. Kontrola plików roboczych, także nieśledzonych, i osobno indeksu, jeśli obejmuje go zakres. Zapisy RED/GREEN oraz testy wygenerowanego projektu na kopii | Poprawne użycie przechodzi; celowe błędy z etapu 3 są wykrywane z przydatnym komunikatem; nie ma niespodziewanych zapisów poza projektem. Brak deklaracji twardej ochrony na podstawie hooka. Agent realizuje; nie wybieramy tutaj Java/Python ani API na zapas |
| **5. Próba rzeczywistego użycia i wznowienia** | Etap 4. Użyteczności nie sprawdzimy samym istnieniem plików lub zielonym testem walidatora | Mały projekt roboczy według trzech scenariuszy, potem odczyt przez nową sesję. Zapis potrzebnych podpowiedzi, pominięć, błędnych ścieżek, fałszywych alarmów i kosztu utrzymania | Wynik porównany z wcześniej ustalonymi oczekiwaniami; techniczne działanie i odbiór użyteczności rozdzielone. Michał odbiera albo wskazuje konkretną korektę; przed oceną uzgadniamy krytyczne pominięcia, bez wymyślonych progów |

```mermaid
flowchart TD
    A["1. Wynik użytkowy i granice"] --> B["2. Informacje, źródła i relacje"]
    B --> C["3. Miejsca plików i reguły kontroli"]
    C --> D["4. Generator i walidator — TDD"]
    D --> E["5. Użycie, wznowienie i odbiór"]
    B -.-> F["Przykład B1/B2 sprawdza model pojęć"]
    E -.-> G["Później: automatyczna aktualność dowodów, jeśli potrzebna"]
```

Strzałka ciągła oznacza zależność przygotowania; do realizacji nadal potrzebny jest właściwy mandat. Przerywana oznacza zastosowanie pomocnicze albo warunkową dalszą pracę. Nie oznacza rozpoczęcia zadania. Rysunek jest ilustracją tabeli, nie wykonywalnym BPMN ani drugim planem.

### 11.3 Co można robić równolegle, a co odkładamy

- Dobór źródeł i objaśnienia pojęć wspierają etap 2. Nie wymagają osobnej wielkiej analizy wszystkich norm. Każdy odczyt ma odpowiadać na konkretne pytanie.
- W etapie 3 wzorce dokumentów i polityka katalogów mogą powstawać razem na tej samej tabeli artefaktów. Nie tworzymy niezależnych słowników dla parsera, diagramu i dokumentów.
- Format widoku „co dalej” warto pokazać już przy etapie 1 i doprecyzować w etapie 3; pełne GUI nie jest warunkiem pierwszej próby.
- Model wykonywalnej reguły B1/B2 jest osobną gałęzią przyszłego harnessu. Jeśli pilot wykaże potrzebę, następna propozycja obejmie profile podstawy, pochodzenie, aktualność przy użyciu, ponowienia i współbieżność. Wtedy korzystamy z P3; nie zaczynamy od ponownego odkrywania jego kontraktu/TLA.
- Odłożone: migracja obecnego repo, pełna hierarchia backlogu, katalog wszystkich praktyk ISO, kompletna aplikacja ALM, wybór Flowable, modelowanie wszystkich ścieżek, twarde ograniczenie agenta bez wybranego modelu zagrożeń. Żadne nie jest ukrytym warunkiem etapu 1.

**Najbliższa rekomendacja:** przygotować tylko kartę pierwszej dostawy z etapu 1. Materiał jest wystarczający do gotowej propozycji — nie trzeba zaczynać od kolejnej listy pytań ani projektować całego systemu. Ta tura zapisuje rozmowę i kolejność; nie rozpoczyna wykonania etapów 1–5. Właściciel przygotowania po zleceniu: agent; decyzji o zakresie i odbiorze: Michał.


## 12. Wspólne znaczenie dwóch map boilerplate’u

2026-11-10 · A-35 · wykonanie polecenia „przyjmij adekwatna role i wykonaj Dalej” po analizie diagramu użytkownika. Rola: architekt modelu informacyjnego SDLC i inżynier wymagań. **Rezultat analizy pojęciowej; nie przyjęta specyfikacja całego produktu, implementacja lub nowy obowiązujący schemat.** Zakres: znaczenie węzłów i strzałek mapy pracy oraz mapy repozytorium/kontroli. Wersja tej sekcji: robocza 1; status pracy i dowody A-35/Z-122–123 w jedynym rejestrze. Zgodnie z poleceniem użytkownika pozostawiono tylko źródła Mermaid — bez generowania obrazów.

### 12.1 Reguła czytania i pochodzenie

Obie mapy pokazują relacje pojęć, nie kolejność zdarzeń, model bazy lub dozwolone przejścia stanów. Zdanie odczytujemy jako **źródło — relacja — cel**. Węzeł nie oznacza obowiązku utworzenia osobnego pliku, tabeli lub klasy. Opisy końców i relacji poniżej są rozwinięciem skrótów rysunku.

Podstawa lokalna: [A-19 §4](../process-map/static-model.md#4-przekrój-logiczny-a-19--od-zlecenia-do-odbioru), [A-21 §12](../process-map/concepts-and-context.md#12-macierz-kontekstu--a-21), [P3 §11](../process-map/worked-transition.md#11-p3--zapis-spóźnionego-wyniku-po-zmianie-podstawy), D-78 i dialog M12/M17–21. Wykorzystujemy ich definicje; poniższe nie zastępuje szczegółowego kontraktu P3 ani nie zmienia jego enumów/operacji. Rozmowa o B1/B2 była uproszczeniem edukacyjnym, nie nowym kontraktem nadrzędnym.

Podstawa ISO, odczyt lokalny `iso-29110-5-1` w wersji wskazanej w §7: [§5.1/5.3](../../../iso-29110-5-1/chapters/05-overview.md) — PM/SI i różne cykle życia; [§8](../../../iso-29110-5-1/chapters/08-description-of-roles.md) — role i sugerowane kompetencje; [§9, wstęp i tabela 12](../../../iso-29110-5-1/chapters/09-description-of-work-products.md) — produkty pracy, stany, możliwość łączenia informacji i różne nośniki. **Boilerplate, pakiet eksperymentu, polityka miejsc, token kontroli i poniższy dobór relacji są naszymi propozycjami inżynierskimi, nie narzuconym przez ISO układem.** Nie przeprowadzono nowego pełnego audytu normy.

Rozdzielamy trzy poziomy: **definicja** (typ artefaktu, praktyka, rola), **zastosowanie w projekcie** (wymaganie, zadanie, mandat i wskazane rewizje), **zdarzenie/obserwacja** (wykonanie, wynik, decyzja). Osobno rozróżniamy treść informacji od jej fizycznego nośnika i widoku.

### 12.2 Węzły — wspólny słownik do obu map

Klucze w pierwszej kolumnie służą powiązaniu rysunku z tabelą. Nie są jeszcze identyfikatorami rekordów nowego systemu. Skróty grupujące obejmują odrębne pojęcia, wyraźnie rozdzielone w definicji.

| Klucz / pojęcie | Znaczenie i minimalne rozróżnienie | Przykład lub granica |
| --- | --- | --- |
| C — cel i potrzeba | Potrzeba opisuje problem; cel — oczekiwany efekt oraz sposób rozpoznania jego osiągnięcia | „Nie gubić obowiązującego zlecenia przy wznowieniu”; nie lista funkcji silnika |
| P — produkt | Przedmiot dostarczanej wartości, rozwijany w projekcie | Boilerplate albo aplikacja użytkowa. Nie mylić ze znaczeniem PRODUCT jako produktu pracy w A-19 |
| J — projekt | Kontekst pracy nad wskazanym produktem, z zakresem, ustaleniami i uczestnikami | Nowy projekt utworzony z boilerplate’u; repo jest jego nośnikiem, nie samym projektem |
| I — przyrost | Ograniczony, uzgodniony wynik rozwijający produkt; planowany wynik i jego rzeczywiste dostarczenie to różne fakty | „Projekt można utworzyć i sprawdzić miejsca nowych plików”; nie synonim zadania, commita ani wydania |
| T — zadanie | Zlecona lub planowana jednostka pracy z oczekiwanym rezultatem i powiązaniem z celem | Zadanie może wspierać przyrost lub być badaniem/utrzymaniem; nie wymuszamy fikcyjnego przyrostu dla każdej pracy |
| W — wymaganie i kryterium | Wymaganie opisuje oczekiwaną właściwość; kryterium określa warunek/metodę oceny. Mają identyfikowalną treść i wersję | Kryterium może być częścią wersjonowanego wymagania. Samo ID nie zastępuje treści |
| PROC — proces PM/SI | Przyjęty sposób organizowania pracy zarządczej i inżynierskiej | Nie dwie rozłączne fazy ani nazwy sesji agentów. Oznaczenie PM/SI nie określa całej adaptacji ISO |
| REG — praktyka i reguła | Praktyka to sposób pracy, np. TDD; reguła określa warunek/ograniczenie. Zastosowanie ma źródło, zakres i wersję | Reguła z poradnika nie obowiązuje automatycznie projektu; nie każda reguła ma kontrolę mechaniczną |
| ROLE — rola | Odpowiedzialność i oczekiwane kompetencje przypisane uczestnikowi w danym zadaniu | „Recenzent” nie jest tożsamością, dowodem niezależności ani uprawnieniem do plików |
| M — mandat | Faktyczne zlecenie: cel, zakres operacji, ograniczenia, źródło upoważnienia i ewentualna zmiana/odwołanie | „Przeanalizuj” nie zleca implementacji; prompt może przekazywać mandat, ale nie tworzy zgody samym istnieniem |
| RUN — wykonanie | Konkretna próba realizacji zadania przez wskazanego wykonawcę, na określonych wejściach | Zadanie może jeszcze nie mieć wykonania albo mieć ich wiele. Próba może zakończyć się awarią bez wyniku oceny |
| WP — produkt pracy i rewizja | Identyfikowalna informacja/rezultat; rewizja wskazuje zachowaną treść. Artefakt to tutaj szersze określenie zapisu, bez automatycznego mapowania na typ WP ISO | Wymagania, kod, plan, decyzja, wynik i raport mogą być produktami pracy. Plik może zawierać wiele rekordów; produkt może obejmować wiele plików |
| BASE — podstawa | Wskazany zestaw rewizji materiałów i kryteriów istotnych dla określonego wykonania lub decyzji | Podstawa wykonania może różnić się od podstawy bieżącej potrzeby. Nie jest globalnym „latest”; szczegóły A-19/P3 |
| EV — wynik i dowód | Wynik to obserwacja/ocena określonego sprawdzenia. Dowód to zachowany materiał o znanym pochodzeniu wspierający tę ocenę; nie są synonimami | PASS w rekordzie i log wykonania mają różne role. Awaria narzędzia nie jest automatycznie FAIL produktu. Wynik oceny A-19: pass/fail/inconclusive; awaria należy do wykonania |
| DEC — decyzja operatora | Rzeczywiste rozstrzygnięcie określonego rodzaju, przedmiotu i podstawy, ze źródłem wypowiedzi | Zakres, ryzyko, odbiór i wydanie są różnymi decyzjami. Dla odbioru A-19 podstawa jest zachowana przez SUBMISSION; inne decyzje nie są automatycznie rekordami tego typu |
| VIEW — karta lub raport jako widok | Prezentacja wskazanych źródeł, ich wersji, ocen i granic aktualności | Tutaj karta nie jest osobnym formularzem zlecenia. Może prezentować zlecenie, lecz zapis operacji wraca do jego źródła. Adnotacja człowieka musi mieć własną określoną rolę |
| B — boilerplate | Wersjonowany pakiet startowy wzorców, konfiguracji i narzędzi | Jeden produkt rozwijany własnym projektem; może służyć wielu projektom. Aktualizacja pakietu nie zatwierdza sama nowych reguł klienta |
| R — repozytorium projektu | Miejsce utrzymania źródłowych zapisów i ich historii dla danego projektu | Ścieżka pliku nie określa sama mocy treści ani wersji przebadanej w wykonaniu |
| POL — polityka artefaktów | Konkretne reguły rodzajów, miejsc, źródeł kanonicznych i dopuszczalnych operacji, zastosowane w projekcie | Jest szczególnym przypadkiem REG. Polityka dostarczona w pakiecie i polityka przyjęta w projekcie mają rozróżnione wersje |
| TYPE — definicje artefaktów | Opis typu, przeznaczenia, minimalnej treści, relacji i miejsca zapisu | Definicja „wynik testu” nie jest konkretnym wykonaniem ani jego wynikiem |
| K — kontrola mechaniczna | Wersjonowany mechanizm oceny określonych warunków, z wejściami, wynikiem i granicą działania | Uruchomienie K jest RUN, jego wynik/dowód należy do EV. Bramka dodatkowo dopuszcza/odmawia konkretnej operacji; ostrzeżenie nie staje się bramką |
| X — pakiet próby | Wydzielona praca z celem, mandatem, materiałami i rezultatem; rodzaj: eksperyment, demo albo lekcja | Eksperyment bada hipotezę, demo pokazuje zachowanie, lekcja uczy. Zawierają zwykłe WP/RUN/EV z odpowiednim kontekstem; nie mają osobnego znaczenia PASS |

Przykładowa przestrzeń identyfikacji to `(projekt lub pakiet, ID elementu, rewizja)`. „R1@1” w lekcji i „R1@1” produktu nie są tym samym elementem. To wymaganie jednoznaczności odniesienia w modelu, nie wybór sposobu generowania ID. Rewizja opisuje treść; status, wynik sprawdzenia i decyzja opisują różne fakty. Nie wprowadzamy jednego wspólnego enumu „done/approved/pass” dla wszystkiego.

### 12.3 Mapa pracy po doprecyzowaniu

```mermaid
flowchart TB
    C["Cel i potrzeba"] -->|uzasadniają| P["Produkt"]
    J["Projekt"] -->|rozwija| P
    J -->|planuje| I["Przyrost"]
    I -->|wnosi określony wynik do| P
    I -->|obejmuje zadania| T["Zadanie pracy"]
    J -->|prowadzi także pracę poza przyrostami| T
    W["Wymagania i kryteria w wersjach"] -->|wchodzą do| BASE["Wskazana podstawa"]
    I -->|ma uzgodnioną podstawę| BASE
    PROC["Proces PM i SI"] -->|organizuje| T
    REG["Zastosowane praktyki i reguły"] -->|określają warunki pracy| T
    ROLE["Rola wykonawcy"] -->|określa odpowiedzialność w| RUN["Konkretne wykonanie"]
    M["Mandat"] -->|wyznacza dozwolony zakres| RUN
    T -->|ma próby realizacji| RUN
    RUN -->|używa zachowanej podstawy| BASE
    RUN -->|może tworzyć nowe rewizje| WP["Produkty pracy i rewizje"]
    RUN -->|pozostawia obserwacje i materiał| EV["Wyniki i dowody"]
    EV -->|wskazują badaną podstawę| BASE
    BASE -->|odnosi się do rewizji| WP
    DEC["Decyzja operatora"] -->|rozstrzyga o wskazanym przedmiocie i podstawie| BASE
    VIEW["Karta i raport"] -->|przedstawiają źródła| WP
    VIEW -->|pokazują wyniki i ograniczenia| EV
    VIEW -->|pokazują decyzję lub jej brak| DEC
```

Węzeł BASE reprezentuje wiele możliwych zestawów. **Nie oznacza, że przyrost, wszystkie wykonania i każda decyzja używają tego samego zestawu.** Porównanie tych odniesień jest osobną regułą. Wymagania i decyzje należą także do produktów pracy; powtórzenie ich na mapie eksponuje funkcję, nie tworzy kopii danych.

### 12.4 Mapa repozytorium i kontroli po doprecyzowaniu

```mermaid
flowchart TB
    B["Boilerplate w wersji"] -->|tworzy punkt startowy| R["Repozytorium projektu"]
    B -->|dostarcza wzorzec| POL["Polityka artefaktów zastosowana w projekcie"]
    B -->|dostarcza| K["Kontrole mechaniczne w wersjach"]
    POL -->|określa| TYPE["Typy, miejsca i reguły źródeł kanonicznych"]
    R -->|przechowuje| WP["Produkty pracy i rewizje"]
    R -->|wydziela| X["Pakiet eksperymentu, demo lub lekcji"]
    X -->|grupuje własne materiały| WP
    K -->|korzystają ze wskazanej wersji| POL
    K -->|oceniają jawne warunki dotyczące| WP
    K -->|oceniają jawne reguły pakietu| X
    X -->|dostarcza ustalenia do rozpatrzenia| DEC["Decyzja o zastosowaniu wyniku"]
    DEC -->|może upoważnić zmianę określonych| WP
    WP -->|dostarczają danych dla| VIEW["Mapa projektu, karta i raport"]
    K -->|po wykonaniu dostarczają wyniki do| VIEW
```

K nie ma automatycznie uprawnień do zatwierdzania lub zmiany WP. Strzałka DEC → WP oznacza możliwość upoważnienia zmiany, nie wykonanie zapisu ani zgodę na wszystko. Zastosowanie wyniku X wymaga decyzji operatora **gdy zmienia przyjęte ustalenie, zakres, ryzyko lub inne zastrzeżone sprawy**; zwykły wybór techniczny w aktualnym mandacie może podjąć agent i odnotować uzasadnienie. Odrzucenie propozycji nie usuwa danych eksperymentu.

**Punkt łączenia map:** te same WP/DEC/VIEW oznaczają te same pojęcia, a nie drugie zbiory rekordów. POL jest częścią REG, wykonanie K podlega RUN/BASE/EV. Boilerplate B jest produktem P, ale jego repo rozwojowe i utworzone repo R należą do odrębnych kontekstów projektu J. Nie przenosimy wyników testów generatora na dowody poprawności wygenerowanego produktu.

### 12.5 Strzałki — kontrakt znaczenia

Tabela grupuje tylko strzałki o tym samym rodzaju znaczenia; obejmuje wszystkie krawędzie obu map. Liczności podajemy tam, gdzie chronią przed konkretną pomyłką; nie narzucamy kompletnego schematu bazy.

| Końce / relacja z rysunku | Dokładna interpretacja i granica |
| --- | --- |
| C → P: uzasadnia | Cel wyjaśnia potrzebę produktu; ocena trafności jest semantyczna. Odnośnik nie dowodzi, że produkt rozwiązuje problem |
| J → P: rozwija; J → I: planuje | Projekt wskazuje swój przedmiot i przyrosty. Nie wymuszamy jednym rysunkiem wszystkich możliwych liczności projekt–produkt |
| I → P: wnosi wynik | Opis przyrostu wskazuje oczekiwaną zmianę produktu; dopiero wykonanie/ocena/odbiór określają faktyczny stan dostawy |
| I → T: obejmuje; J → T: prowadzi także pracę poza przyrostami | Zadanie ma kontekst projektu; część zadań realizuje wskazany przyrost. Wiele zadań i wiele prób są możliwe. Zadanie badawcze poza przyrostem zachowuje własny cel i mandat |
| W → BASE: wchodzi do; BASE → WP: odnosi się | Podstawa wybiera dokładne rewizje odpowiednich materiałów i kryteriów, nie wszystkie pliki w repo. W to szczególny przypadek WP |
| I → BASE: ma uzgodnioną podstawę | Wskazuje wymagany zakres oceny tego przyrostu; nowa nieprzyjęta propozycja nie zastępuje go automatycznie |
| PROC → T: organizuje; REG → T: określa warunki | Zadanie ma zastosowane praktyki/reguły ze źródłem i zakresem. To opis sposobu pracy, nie następstwo czasowe ani dowód zastosowania |
| ROLE → RUN: określa odpowiedzialność | Uczestnik pełni wskazaną rolę w wykonaniu; sama nazwa nie uwierzytelnia ani nie gwarantuje niezależności oceny |
| M → RUN: wyznacza zakres | Dla wykonania trzeba móc wskazać obowiązujące upoważnienie i ograniczenia. Jedno zlecenie może obejmować wiele prób; nie trzeba nowej zgody na każdy techniczny krok |
| T → RUN: ma próby | Zadanie 0..n wykonań; w tym przekroju każda próba wskazuje jedno zlecone zadanie. Złożoną pracę można opisać zadaniem nadrzędnym, bez udawania jednego testu |
| RUN → BASE: używa | Próba zachowuje faktycznie użyte wersje. Nie przepinamy ich na nową podstawę po rozpoczęciu; istotna zmiana wymaga nowej zidentyfikowanej próby/etapu |
| RUN → WP: tworzy rewizje | Próba 0..n produktów; przegląd nie musi zmieniać badanego produktu. Import ma pochodzenie zewnętrzne, a nie fikcyjne lokalne wykonanie |
| RUN → EV: pozostawia; EV → BASE: wskazuje | Wynik wskazuje wykonanie, kryterium i przedmiot. Log wskazuje pochodzenie. Awaria może pozostawić tylko diagnostykę; nie każdy plik jest wystarczającym dowodem |
| DEC → BASE: rozstrzyga | Rozstrzygnięcie dotyczy konkretnego przedmiotu/zakresu i znanej podstawy; dla odbioru przez niezmienne zgłoszenie. Nie jest zmianą wszystkich przyszłych rewizji |
| VIEW → WP/EV/DEC oraz WP → VIEW: przedstawia / dostarcza dane | Dwie perspektywy tej samej zależności źródło–widok, nie dwa ręczne powiązania. Widok ma identyfikowalną podstawę odczytu; rekomendacja nie jest decyzją |
| B → R: tworzy punkt startowy | Wskazana wersja pakietu daje początkową strukturę. Nie odbiera projektu, nie zatwierdza treści i nie aktualizuje później automatycznie wszystkich plików |
| B → POL: dostarcza wzorzec; B → K: dostarcza kontrolę | Projekt wskazuje zastosowaną wersję polityki/narzędzia i podstawę zastosowania; dopuszczone odstępstwo jest jawne. Zmiana pakietu wymaga oceny wpływu na klienta |
| POL → TYPE: określa | Definicje typów i miejsc należą do wskazanej wersji polityki; nie ma drugiej niezależnej listy nazw utrzymywanej dla widoku |
| R → WP: przechowuje; R → X: wydziela; X → WP: grupuje | Repo zawiera zapisy projektu i pakiety o jawnych granicach. Grupowanie nie oznacza powielenia treści ani uznania pakietu za obowiązującą specyfikację |
| K → POL: korzysta; K → WP/X: ocenia | Kontrola działa na określonej migawce i wersji reguł; zgłasza spełnienie, naruszenie albo brak rozstrzygnięcia w obsługiwanym zakresie. Nie ocenia dowolnego znaczenia prozy |
| X → DEC: dostarcza ustalenia; DEC → WP: może upoważnić | Ustalenia wspierają konkretną decyzję, gdy jest potrzebna według mandatu. Zmianę wykonuje osobna praca; wynik próby nie jest zgodą |
| K → VIEW: po wykonaniu dostarcza wyniki | Skrót ścieżki K → RUN → EV → VIEW z pierwszej mapy. Zainstalowany, ale nieuruchomiony walidator nie daje zielonego wyniku |

**Ślad dwukierunkowy:** przechowujemy jednoznaczne relacje źródłowe; odwrotny kierunek wyliczamy. Pytanie „co zależy od tej rewizji?” nie wymaga drugiego ręcznego wykazu dzieci. Osiągalność w grafie wskazuje kandydatów do analizy wpływu, nie dowodzi konieczności zmiany wszystkich zależnych materiałów.

### 12.6 Wspólne reguły interpretacji i granice mechanizacji

1. **Tożsamość, wersja, status i moc informacji są osobne.** Katalog lub nazwa approved nie ustanawiają zgody; późniejsza data nie rozstrzyga konfliktu. Zakres i źródło przyjęcia są potrzebne do ustalenia obowiązywania.
2. **Definicja nie jest wykonaniem.** Reguła, test i narzędzie mogą istnieć bez uruchomienia. Plan, `completed`, PASS i odbiór odpowiadają na inne pytania.
3. **Podstawa należy do konkretnego użycia.** Porównujemy ją przy użyciu wyniku/decydowaniu. Zachowanie historii starego wyniku nie daje mu zastosowania do nowej podstawy; stary istotny FAIL wymaga analizy wpływu, nie automatycznego zignorowania.
4. **Widok nie tworzy drugiego źródła.** Rejestr grupuje wpisy; karta przedstawia wybrane dane. Jeśli użytkownik edytuje kartę, operacja musi wskazywać zapis źródłowy. Nie zakładamy, że wszystkie treści da się wygenerować mechanicznie.
5. **Rola i mandat nie są uprawnieniem systemu operacyjnego.** Walidator może odmówić przyjęcia zmiany; faktyczna blokada zapisu wymaga osobnego mechanizmu wykonawczego. Model nie wybiera tego mechanizmu.
6. **Eksperyment ma zakres, a wnioski mają ograniczenia.** Dane symulowane pozostają danymi symulacji. Rzeczywisty test mechanizmu na danych fikcyjnych jest dowodem mechanizmu w tej próbie, nie produktu z fabuły.
7. **Decyzja jest faktem operatora o określonym zakresie.** Agent przygotowuje, utrzymuje zapis i działa w mandacie; brak odpowiedzi nie przechodzi w zatwierdzenie. Autonomia techniczna z D-78 pozostaje zachowana.

Mechanicznie można sprawdzić rozwiązywanie i rodzaj odniesień, zgodność wskazanych wersji, obecność danych i dozwoloną operację w ustalonym modelu. Ocena kompletności kontekstu, trafności testu, wartości przyrostu i niezależności rozumowania wymaga osądu. Powyższa lista nie deklaruje wdrożenia tych kontroli ani kompletności całego SDLC.

### 12.7 Przejście przykładów — przegląd modelu, nie test produktu

| Przypadek | Odczyt obu map i oczekiwany rezultat | Wynik analizy autora |
| --- | --- | --- |
| Zwykłe zadanie w nowym projekcie | B daje R; J planuje I/T; RUN wskazuje M i BASE, tworzy WP/EV. K ocenia wersję plików według POL; VIEW pokazuje wynik i braki. Odbiór osobno przez DEC | Pojęcia wystarczają do wskazania odpowiedzialności i źródeł; nie ustalają jeszcze listy plików lub kryteriów dostawy |
| Zlecony eksperyment z fikcyjnym wynikiem | X ma własny mandat, WP i wykonania. Zapis PASS w fabule nie staje się dowodem P; wynik technicznej próby kontrolera ma inny przedmiot. Wniosek zmieniający przyjętą regułę trafia do DEC | Nie trzeba osobnego modelu wyników dla demo; wystarcza jawny kontekst i pochodzenie. Nie tworzymy obowiązkowej decyzji U dla każdego technicznego wyboru |
| Spóźniony PASS B1 przy wymaganej B2 | EV wskazuje RUN/B1; przyrost wskazuje B2. Historia pozostaje, brak zaliczenia B2 przez ten wynik. Już istniejący właściwy dowód B2 nie zostaje unieważniony | Zgodne z A-19/P3. Sama narysowana strzałka nie implementuje porównania ani zabezpieczenia równoległości |
| Wznowienie z nowszą propozycją i starszym obowiązującym zleceniem | Sesja odczytuje M, stan T/RUN oraz źródła decyzji. Najnowsza propozycja nie zastępuje mandatu tylko przez datę. VIEW wskazuje konflikt lub brak danych | Nie potrzeba nowego „stanu całej sesji” jako kopii każdego rejestru; potrzebne wskazanie zlecenia i źródeł. Nie przeprowadzono rzeczywistej próby nowego agenta |
| Dwa pliki deklarują ten sam kanoniczny słownik | POL/TYPE wskazuje jedno źródło dla typu/zakresu; K może wykryć sprzeczne deklaracje | Semantycznie ukryty drugi słownik w prozie nadal może wymagać przeglądu; model nie obiecuje wykrycia wszystkich duplikatów |
| Repo aplikacji utworzone z przetestowanego boilerplate’u | B jest produktem własnego projektu, P aplikacji jest innym produktem. Wynik testu generatora ma podstawę B, nie kod aplikacji | Brak nieuprawnionego przeniesienia PASS między produktami; konieczne odrębne sprawdzenia aplikacji |

### 12.8 Wpływ, otwarte granice i zakończenie

Zmiany względem rozmowy: dodano kontekst projektu J i jawną podstawę BASE; rozdzielono ROLE/M; doprecyzowano EV; uogólniono przedmiot DEC; połączono politykę z REG i wyniki kontrolera z RUN/EV. Usunięto domyślne założenie, że każde zadanie należy do przyrostu i że każda próba wymaga nowej zgody. Są to wyjaśnienia modelu, nie zmiany reguł parsera lub udzielonych upoważnień. Minimalny koszt: aktualizacja tabeli wraz ze zmianą znaczenia relacji; bez nowego katalogu dokumentów, schematu bazy i ręcznych rejestrów odwrotnych.

Otwarte przed implementacją: dokładny zakres pierwszej dostawy (Michał na propozycję agenta), wykrywanie a fizyczna blokada zapisu (Michał), format identyfikacji/nośnika i źródła faktów (agent w przyjętych granicach), reakcje na konkretne błędy/braki (agent przygotowuje kontrakt; nowe polityki przyjmuje U). Rozdział ról i niezależność oceny korzystają z istniejących źródeł A-21; nie otwarto nowej decyzji o nich.

Zlecenie A-35 dopuszczało to doprecyzowanie przed kartą pierwszej dostawy. **Nie oznacza zakończenia całego etapu 2 z §11 ani przyjęcia całej architektury.** Najbliższy rekomendowany krok pozostaje ograniczony: karta pierwszej dostawy, korzystająca z tego słownika; potem wybór potrzebnych typów i reguł, a dopiero z nich miejsca plików. Pełny model danych i wykonywalne P3 pozostają poza tą pracą.

Wynik kontroli zapisu/diagramów: Z-123 w jedynym rejestrze. Sześć przykładów oceniono dokumentacyjnie przez autora; nie wykonano testów nowego produktu, niezależnej recenzji ani odbioru operatora.


## 13. Odpowiedź na sześć otwartych spraw nowego agenta

2026-11-10 · A-36 · odpowiedź przygotowana na polecenie Michała. **Rekomendacje i doprecyzowanie źródeł, nie decyzje operatora.** Materiał do przekazania; nie wysłano wiadomości do odrębnej sesji agenta.

Lista trafnie wskazuje granice, ale nie jest listą sześciu blokad całej pracy. Agent może przygotować kompletną kartę pierwszej dostawy z jawnymi rekomendacjami i odłożonymi sprawami. Samo niniejsze opracowanie nie zleca implementacji.

| Sprawa | Odpowiedź i rekomendacja | Właściciel i kiedy rozstrzygnąć |
| --- | --- | --- |
| **Wykrywać czy blokować zapis?** | To trzy różne gwarancje: wykryć nieprawidłowy plik, odmówić commita w kontrolowanej ścieżce, fizycznie uniemożliwić zapis. Rekomenduję pierwszą dostawę z wykrywaniem, także plików nieśledzonych, oraz jawnym niepowodzeniem walidacji. Obecne instrukcje i hook nie zapewniają pełnej kontroli miejsc ani ochrony zapisu; hook można ominąć. Twarda ochrona wymaga kontrolowanego środowiska wykonania i rozpoznania dróg obejścia. | Agent przygotowuje zakres kontroli i przypadki błędów; Michał wybiera gwarancję w karcie dostawy przed implementacją. Źródło: §10 i §11.1–11.2. To najbliższy wybór, nie sześć pytań naraz. |
| **Pochodzenie wyników i tożsamość** | Nie wybieraj mechanizmu na podstawie etykiety autora. Q1 dotyczy identyfikacji i zachowania podstawy; Q3 — kanału operatora i modelu zagrożeń. Agent przygotowuje propozycję: kto może zmieniać reguły, kod runnera, wyniki i decyzje; co obserwuje narzędzie, a co tylko deklaruje wykonawca. Sam hash/log lub drugi identyfikator sesji nie dowodzą wiarygodnego pochodzenia. Dla pierwszego walidatora zachować odtwarzalne polecenie, wersję, wynik i ograniczenia, bez deklaracji ochrony przed celowym fałszowaniem. | Agent rozpoznaje źródła i granicę zaufania; Michał wybiera poziom ochrony i przyjmuje pozostałe ryzyko przed operacyjnym mechanizmem decyzji lub obietnicą uwierzytelnienia. Nie trzeba rozstrzygać docelowej tożsamości do opracowania polityki katalogów. [Kontrakt odbioru §3 i §10](../process-map/acceptance-contract.md). |
| **Czy agent-recenzent wystarcza?** | Może być przydatnym odrębnym recenzentem, ale samo uruchomienie subagenta nie dowodzi niezależności poznawczej ani spełnienia opisu dotyczącego osób. SI.O7 mówi o weryfikacji/walidacji; uwaga 2 wyjaśnia swobodę i uprawnienia do obiektywnej oceny oraz rozwiązywania problemów. Nie ustanawia kryterium „inny model AI = niezależność”. Zachować lokalny rozdział autora i recenzenta. Rekomendowany mandat recenzenta: własne sprawdzenie źródeł/przypadków, możliwość zakwestionowania pracy i zgłoszenia problemu bez filtrowania przez autora; rozliczenie ustaleń przed odbiorem. Agent nie przejmuje odbioru Michała. | Agent przygotowuje mandat i uzasadnia zakres recenzji; Michał rozstrzyga adekwatność zapewnienia do konkretnego ryzyka. Nie otwieramy ponownie już przyjętego lokalnego rozdziału ról. [A-21, L3](../process-map/concepts-and-context.md#12-macierz-kontekstu--a-21); [lokalne SI.O7/uwaga 2](../../../iso-29110-5-1/chapters/07-software-implementation-si-process.md). |
| **Repozytorium czy narzędzie?** | To nadal zadanie projektowe agenta. Obecne P-01 już wskazuje repo jako źródło prawdy. Rekomenduję zachować tę zasadę w pierwszej dostawie: w repo ustalenia, reguły, zapisy i zachowane wyniki; narzędzie tworzy/sprawdza artefakty i generuje widoki. Widok nie jest drugim ręcznie utrzymywanym rejestrem. Oddzielny magazyn/API wymaga wykazanej potrzeby, a zmiana przyjętej granicy — decyzji. | Agent przedstawia tabelę „informacja → źródło → kto zapisuje → kto odczytuje”; Michał zatwierdza zakres dostawy i ewentualne odstępstwo. Nie wymagać osobnej decyzji dla każdego zwykłego wyboru technicznego. [AGENTS procesu, P-01–P-04](../../template/process/AGENTS.md), §11.2 tutaj. |
| **Po czym poznać, że pomaga?** | Mierniki można zdefiniować teraz; próba dostarczy wartości, a nie dopiero definicji. Proponuję: czas poprawnego wznowienia, liczba potrzebnych podpowiedzi, pominiętych decyzji, błędnych lokalizacji i fałszywych alarmów oraz nakład utrzymania zapisów. Ocenę poprawności wznowienia oprzeć na uzgodnionych odpowiedziach: stan, mandat, blokady, następny krok. Obecne zielone kontrole struktury nie mierzą tej użyteczności. Aktualność dowodów mierzyć tylko tam, gdzie rzeczywiście ją obsługujemy. | Agent przygotowuje protokół trzech scenariuszy z §11.2. Michał uzgadnia krytyczne błędy i kryteria przed próbą ocenianą. Jeśli brak podstaw do progów liczbowych: pierwsza próba jest rozpoznawcza; na jej podstawie uzgodnić progi, a dopiero kolejną ocenić. Bez progów dopasowanych po fakcie do tego samego wyniku. |
| **Safety-critical i CNC** | Precyzyjnie: §1 czytanego dokumentu ISO/IEC 29110-5-1-2 Basic wyłącza rozwój software safety-critical; nie jest to teza o każdym dokumencie rodziny ISO 29110. §3.27 obejmuje także utratę lub poważne uszkodzenie sprzętu/mienia i szkody środowiskowe, nie tylko obrażenia ludzi. Sama strata pojedynczej formatki nie rozstrzyga klasyfikacji. Wykluczenie z zakresu dokumentu nie zabrania korzystania z jego pojedynczych praktyk, lecz nie pozwala uznać ich za wystarczający proces dla takiego zastosowania. | Przed projektowaniem/realizacją funkcji o możliwych skutkach safety-critical, najpóźniej przed integracją i rzeczywistą produkcją, agent przygotowuje opis drogi danych, zabezpieczeń i skutków awarii; potrzebna ocena kompetentnego specjalisty, jeżeli skutki wykraczają poza rozpoznane kompetencje. Michał zatwierdza zastosowanie i granice ryzyka; sama zgoda nie zastępuje analizy. Nie blokuje to dokumentacyjnego boilerplate’u lub izolowanych prób bez produkcji. [§1](../../../iso-29110-5-1/chapters/01-scope.md), [§3.27](../../../iso-29110-5-1/chapters/03-terms-and-definitions.md#327-safety-critical-software). |

**Kolejny rekomendowany rezultat:** jedna karta pierwszej dostawy, zawierająca wariant wykrywania, repo jako źródło prawdy, trzy scenariusze oraz wyłączenia ochrony tożsamości i produkcji CNC. Dopiero przy niej jedna decyzja o zakresie/gwarancji; pozostałe sprawy wracają w wskazanych powyżej momentach. Nie przyjęto tych rekomendacji w imieniu Michała.

**Utrwalenie:** pakiet A-32–36 i verbatim tworzą jeden spójny commit dokumentacyjny. Zamierzona etykieta Git: `baseline-04-przekazanie-boilerplate`; oznacza punkt odniesienia dokumentacji, nie wydanie produktu, odbiór ani zatwierdzenie propozycji. Dwa zastane, nieśledzone pliki wejściowe użytkownika pozostają poza commitem. Brak pushu.

**Wykonanie, A-37:** karta pierwszej dostawy zapisana w [boilerplate-first-delivery-card.md](boilerplate-first-delivery-card.md); decyzja o zakresie i gwarancji należy do Michała.
