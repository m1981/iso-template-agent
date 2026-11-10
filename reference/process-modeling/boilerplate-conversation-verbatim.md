# Rozmowa verbatim: przekazanie, boilerplate i modelowanie reguł

2026-11-10 · materiał źródłowy A-34.

## Zakres i metoda zapisu

Dosłowny tekst 22 wiadomości: 8 wypowiedzi użytkownika i 14 wypowiedzi asystenta, w tym komunikaty postępu. Początek: prośba „Potrzebuje plik przekazania dla nowego agenta…”. Koniec: prośba o ten zapis i uporządkowanie prac. Nie obejmuje późniejszej odpowiedzi z planem.

Treść wyekstrahowano programowo z lokalnych zapisów JSONL, bez poprawiania pisowni, skracania, parafrazy ani zmiany adresów. Wybrano wiadomości zgodne z aktualnie widoczną gałęzią rozmowy. Pominięto wcześniejsze warianty edytowanych pytań i ich zastąpione odpowiedzi. To zapis dialogu, nie kompletny eksport techniczny: bez wywołań/wyników narzędzi, instrukcji środowiska i wewnętrznego rozumowania.

Nagłówki wiadomości i ta nota są metadanymi autora zapisu. Treść wewnątrz bloków z sześcioma znakami backtick jest verbatim; znaczniki bloków nie należą do wypowiedzi. Cytowane „Dalej” i propozycje nie są nowym zleceniem. Znaczniki czasu pochodzą z zapisu sesji i są w UTC.

## Wiadomości

### M01 — Użytkownik — 2026-11-10T12:09:17.990Z

Źródło: `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl`, wiersz 9.

``````text
Potrzebuje plik przekazania dla nowego agenta do pracy nad uporzadkowanie i ustrukturyzowaniem prac nad interpretacja procesu ISO, SDLD i pomocy w tworzeniu narzedzia do wspomagani pracy jednego developera plus SDLC+IS harness. potrzebuje zebys przeanalizowal nasza sesje o pracy nad procesem i aplikacja do wspomagania od poczatku i zapisal jak wyglagala nasz sesja wraz z watkami podobcznymi i jak wracalismy do trzonu rozmowy. W trakcie analizy mozesz sie posilkowac kommitami git'a. Kompletuj liste/mape dokumentow w wersjach ktore agent powinien przeczytac a ktorych miejsc nie powinien analizowac zeby nie rozproszyc jego uwagi. Jak bys to zrobil?
``````

### M02 — Asystent — 2026-11-10T12:09:35.424Z

Źródło: `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl`, wiersz 14.

``````text
Przygotuję plik przekazania oparty na przebiegu rozmowy, aktualnym stanie dokumentów i historii Git. Oddzielę główny cel od prób edukacyjnych i technicznych, a nowemu agentowi wskażę krótką kolejność czytania, wersje źródeł oraz materiały, które na początku powinien pominąć.

Nie potraktuję dawnych „Dalej” ani propozycji jako aktualnego zlecenia. W przekazaniu wyraźnie rozdzielę ustalenia, wykonane prace i otwarte wybory.

``````

### M03 — Asystent — 2026-11-10T12:11:44.973Z

Źródło: `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl`, wiersz 52.

``````text
W dokumentach widać dwa odrębne tory: projektowanie wsparcia procesu oraz rzeczywisty pilot w RKD. Plik przekazania rozdzieli je, żeby nowy agent nie pomylił porządkowania modelu z poleceniem implementacji. Uwzględnię też odnotowany przypadek utraty właściwego zlecenia po kompakcji — to konkretny sprawdzian tego, czy przekazanie rzeczywiście pomaga wznowić pracę.

``````

### M04 — Asystent — 2026-11-10T12:12:25.992Z

Źródło: `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl`, wiersz 94.

``````text
Główny wniosek z historii: powstało kilka użytecznych, lecz odrębnych rezultatów — szablon, lekcja, modele, prototypy i pilot. Ich suma nie jest jeszcze jednym uzgodnionym systemem. Przekazanie będzie więc prowadzić od celu i granic do istniejących modeli oraz dowodów; historię eksperymentów umieszczę jako materiał pomocniczy, nie obowiązkową lekturę na start.

``````

### M05 — Asystent — 2026-11-10T12:16:30.366Z

Źródło: `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl`, wiersz 118.

``````text
Plik przekazania jest zapisany. Zawiera historię wątków, siedem kroków lektury po obowiązkowym starcie, wersje źródeł oraz gotowy prompt dla nowego agenta. Sprawdziłem odsyłacze i wskazane commity; kontrola repozytorium zakończyła się bez błędów, z dwoma wcześniejszymi ostrzeżeniami. Pozostaje domknąć zapis wyniku w planie i punkcie wznowienia.

``````

### M06 — Asystent — 2026-11-10T12:16:56.835Z

Źródło: `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl`, wiersz 132.

``````text
Przygotowałem [plik przekazania dla nowego agenta](/Users/michal/PycharmProjects/iso-template-agent/reference/process-modeling/process-tool-handoff.md).

Zawiera:

- rekonstrukcję **16 etapów rozmowy**: trzon, odgałęzienia i powroty do celu;
- rozdzielenie szablonu, modeli/prototypów narzędzia oraz pilota RKD;
- kolejność czytania, przypięte wersje źródeł i materiały do pominięcia na początku;
- propozycję pierwszej ograniczonej pracy oraz **gotowy prompt w §8**.

Oddzieliłem zdarzenia widoczne w rozmowie od odtworzonych z dokumentów i Git. Zaktualizowałem plan, rejestr i punkt wznowienia. Linki i wersje sprawdzone; `make check`: 0 błędów, 2 wcześniejsze ostrzeżenia. Bez commita i zmian innych repozytoriów.

**Dalej:** wklej prompt z §8 do nowej sesji — zleca uporządkowanie i rekomendację, bez automatycznego rozpoczynania implementacji.
``````

### M07 — Użytkownik — 2026-11-10T13:25:38.547Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 6.

``````text
A mozesz mi wymyslec 5 pytan syntetycznych od ogolu do szczegoluw zeby rozgrzac kontekst agnta zanim podam handoff dokument? Chcialbym podawac  pytania sekwencyjnie po kazdej odpowiedzi zeby agent nabral wiedzy i przekonania o procesie iso, sdlc i innych wybranych przez ciebie tematach. Jak bys ulozyl takie pytania?
``````

### M08 — Asystent — 2026-11-10T13:26:08.265Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 11.

``````text
Ułożyłbym je tak: **cel → rola ISO → informacje → mechanizmy kontroli → konkretny przebieg**. Budowałbym rozumienie i jawne hipotezy, a nie przekonanie, że wybrane rozwiązanie musi być słuszne. Dzięki temu handoff będzie materiałem do oceny, nie potwierdzaniem wcześniejszych odpowiedzi.

Przed pierwszym pytaniem wklej krótką instrukcję:

> Przygotowujemy się do analizy istniejącego projektu. Na razie nie projektuj architektury ani nie wybieraj technologii. Odpowiadaj krótko, prostym językiem, najwyżej z jedną tabelą lub przykładem. Rozróżniaj treść źródeł, wiedzę inżynierską i własne propozycje. Nie przypisuj ISO konkretnego wymagania bez wskazania fragmentu albo zaznaczenia, że wymaga sprawdzenia. Po odpowiedzi poczekaj na następne pytanie.

1. **Po co nam proces?**

   > Jeden developer wspomagany agentami rozwija oprogramowanie biznesowe. Z czasem gubi zależności, decyzje i aktualny stan pracy. Jakie problemy powinien rozwiązywać jego proces SDLC? Oddziel cel procesu od dokumentów, narzędzi i ceremonii. Po czym poznalibyśmy w praktyce, że proces pomaga, a po czym, że tylko zwiększa koszt pracy?

2. **Jaką rolę może pełnić ISO?**

   > Jak w takim kontekście rozumieć relację między ISO/IEC 29110, cyklem życia oprogramowania, Scrum/Kanban i praktykami inżynierskimi? Co każde z nich opisuje, czego nie rozstrzyga i gdzie mogą się uzupełniać? Wyjaśnij to na jednym przyroście, bez zakładania certyfikacji ani obowiązku wdrożenia wszystkich praktyk.

3. **Jakie informacje naprawdę musimy utrzymywać?**

   > Załóżmy, że realizujemy jedną funkcję programu. Jakie informacje muszą przetrwać zmianę sesji agenta, żeby można było bezpiecznie kontynuować pracę? Rozróżnij potrzebę, wymaganie, plan, kod, test, wynik sprawdzenia i decyzję. Pokaż ich najważniejsze powiązania oraz wyjaśnij, kiedy potrzebujemy identyfikatora i wersji. Nie zakładaj osobnego dokumentu dla każdego pojęcia.

4. **Co można sprawdzać mechanicznie, a co wymaga oceny?**

   > Dla tego zestawu informacji rozdziel trzy odpowiedzialności: operatora, agenta i narzędzia. Jakie błędy można wykrywać jednoznacznymi regułami, jakie wymagają analizy, a jakie decyzji człowieka? Uwzględnij zmianę wymagania, nieaktualny wynik testu i recenzję drugiego agenta. Wskaż również sytuację, w której wszystkie kontrole mechaniczne przechodzą, a wynik nadal jest niepoprawny.

5. **Jak złożyć to w jeden użyteczny przebieg?**

   > Prześledź mały przypadek: operator zleca funkcję, agent zapisuje plan i implementuje ją, wymaganie się zmienia, a po zmianie przychodzi wynik testu starej wersji. Następna sesja ma wznowić pracę. Co powinno zostać zapisane, co można wyliczyć, co wymaga oceny i co operator powinien zobaczyć jako następne działanie? Zaproponuj najmniejszy wystarczający mechanizm wsparcia i wskaż, czego jeszcze nie wiemy, żeby wybierać architekturę.

**Dalej:** podawaj po jednym pytaniu; po piątej odpowiedzi przekaż handoff z poleceniem: „Porównaj swoje hipotezy z dokumentem. Wskaż, co zachowujesz, co korygujesz i czego nadal nie możesz rozstrzygnąć”.
``````

### M09 — Użytkownik — 2026-11-10T14:11:57.428Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 18.

``````text
A mam jeszcze pytanie czy da sie w jakis sposob ustrukturyzowac repo tak zeby pliki normatywne, informacyjne, slownik, rejestry, kod zrodlowy i inne niezbedne artefakty mialy a) swoje konkretne miejsce/folder b) zeby agent nie mogl tworzyc plikow tu i tam jak to sie czesto dzieje zwlaszcza jak zglaszam eksperymenty, demo, prace wdukacyjne. Jak mozna by to skuteczeni rozwiazac?
``````

### M10 — Asystent — 2026-11-10T14:12:00.943Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 21.

``````text
Sprawdzę obecny podział katalogów i kontrole dodawania plików. Na tej podstawie zaproponuję najmniejsze rozwiązanie, które porządkuje artefakty i mechanicznie wykrywa zapis w niewłaściwym miejscu, także dla eksperymentów i lekcji.

``````

### M11 — Asystent — 2026-11-10T14:13:47.394Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 50.

``````text
**Tak. Rekomenduję połączenie trzech rzeczy: ustalonych miejsc artefaktów, osobnych pakietów eksperymentów oraz automatycznej kontroli struktury.** Samo dopisanie zasad do `AGENTS.md` nie wystarczy.

W naszym repo podział katalogów już istnieje. Problem polega na tym, że obecne kontrole nie sprawdzają ogólnie, **czy nowy plik wolno utworzyć właśnie w tym miejscu**. Przykładowo `check_refs.py` pomija `reference/`, gdzie rozrosło się laboratorium.

**1. Każdy artefakt ma miejsce i określoną rolę**

Zachowałbym obecny układ, uzupełniając go o reguły nowych prac:

| Rodzaj informacji | Miejsce |
|---|---|
| Reguły i narzędzia dostarczanego procesu | `template/process/` |
| Wymagania i słownik szablonu | `spec/`, w tym `spec/glossary.md` |
| Plan i decyzje projektu | `project/` |
| Rekordy sprawdzeń i odbiorów | `records/` |
| Generowane widoki i raporty | `reports/` |
| Eksperyment, demo lub lekcja | Jeden wydzielony pakiet, np. `reference/experiments/EXP-001/` |

**Folder określa przeznaczenie, ale nie zatwierdza treści.** Dokument w `spec/` może nadal być propozycją. Potrzebujemy rozróżnienia: czego dotyczy, jaki ma status i skąd wynika jego obowiązywanie. „Normatywne według ISO” i „wiążące lokalnie decyzją Michała” również trzeba rozdzielić.

**2. Eksperyment dostaje własne granice**

Gdy zlecasz „sprawdźmy Flowable” albo „zróbmy lekcję”, agent zakłada jeden pakiet:

```text
reference/experiments/EXP-001/
├── README.md       # cel, zakres, źródła, status, wynik
├── src/            # jeśli powstaje kod
├── tests/          # jeśli potrzebne
└── evidence/       # rzeczywiste wyniki prób
```

Nie trzeba tworzyć pustych katalogów. Nie powstają obok luźne `nowy-plan.md`, `wnioski-final.md` i `demo2.py`.

Wynik eksperymentu może uzasadniać zmianę procesu, ale **nie staje się obowiązującą regułą przez samo zapisanie**.

**3. Reguły sprawdza program**

Mały plik polityki, np. `project/artifacts.toml`, określałby dozwolone miejsca i wzorce. Walidator wykrywałby:

- nowy dokument poza dopuszczonym miejscem;
- niezarejestrowany pakiet eksperymentu;
- drugi zadeklarowany „główny plan” lub słownik tego samego zakresu;
- brak celu i statusu pakietu;
- brak wymaganej podstawy przy wprowadzaniu nowej obowiązującej reguły.

Nie prowadziłbym ręcznej listy każdego pliku. **Rejestrujemy obszary i pakiety; inwentarz generujemy.** Kontrola musi obejmować także nowe pliki nieśledzone, ponieważ sam hook commita ich nie obejmie.

Jest jednak istotna różnica:

| Oczekiwanie | Potrzebny mechanizm |
|---|---|
| Agent dostaje informację, gdzie pisać | Instrukcja i generator pakietu |
| Nieprawidłowe pliki zostają wykryte przed zakończeniem pracy/commitem | Walidator |
| Agent rzeczywiście **nie może zapisać** poza wyznaczonym obszarem | Ograniczenia zapisu w środowisku wykonawczym, obejmujące także shell |

Hook nie daje trzeciej gwarancji. Do codziennych pomyłek zacząłbym od walidatora; twarde ograniczenia dobierałbym do wymaganego zakresu ochrony.

**Nie zaczynałbym od przeprowadzki setek plików.** Najpierw opisałbym obecne miejsca i wyjątki, a zasady zastosował do nowych artefaktów. Szczegóły zapisałem w [przekazaniu, §10](/Users/michal/PycharmProjects/iso-template-agent/reference/process-modeling/process-tool-handoff.md). To propozycja — struktury ani mechanizmów jeszcze nie zmieniłem.

**Dalej:** rekomenduję przygotowanie małej polityki miejsc dla obecnego repo i sprawdzenie jej na kilku poprawnych oraz błędnych przykładach, przed migracją dokumentów.
``````

### M12 — Użytkownik — 2026-11-10T14:46:09.692Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 57.

``````text
Potrzebuje tego dla nowego projektu/boilerplate. Powiedz mi takze czy z twojej wiedzy treningowej widziales takie proby strukturyzowania zapisow cyfrowych w projektach bardziej sformalizowanych? Czy pamietasz jakies workbooki, guideliny?
``````

### M13 — Asystent — 2026-11-10T14:46:22.193Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 62.

``````text
Rozumiem — chodzi o reguły wbudowane od początku w nowy boilerplate, a nie o porządkowanie obecnego repo. Wskażę znane mi podejścia i sprawdzę oficjalne materiały, żeby odróżnić praktyczne przewodniki oraz szablony od samych wymagań standardów.

``````

### M14 — Asystent — 2026-11-10T14:47:03.395Z

Źródło: `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl`, wiersz 83.

``````text
**Tak — znam takie podejścia. Dla nowego boilerplate’u warto zaprojektować od początku „kontrakt artefaktów”: co przechowujemy, gdzie, w jakim celu i jak kontrolujemy zmiany.** To szersze zagadnienie niż estetyczny układ katalogów.

W bardziej sformalizowanych projektach spotkasz je pod nazwami **zarządzanie dokumentacją, zarządzanie konfiguracją, zarządzanie danymi inżynierskimi oraz definiowanie produktów informacji**. Znane mi materiały sprawdziłem też w oficjalnych źródłach.

| Podejście / materiał | Co konkretnie dostarcza | Co wykorzystałbym u nas |
|---|---|---|
| **ECSS — Software Engineering Handbook i DRD** | Przewodnik interpretacji i wdrożenia standardu; dokumenty oczekiwane na przeglądach, wskazówki doboru technik oraz przykład definicji zawartości planu utrzymania. DRD to *Document Requirements Definition*. | **Definicję każdego potrzebnego rodzaju artefaktu**: cel, zawartość, powiązania i moment wykorzystania. Bez kopiowania całego zestawu dokumentacji kosmicznej. [ECSS-E-HB-40A](https://ecss.nl/hbstms/ecss-e-hb-40a-software-engineering-handbook-11-december-2013/) |
| **NASA Software Engineering Handbook — Documentation Guidance** | Wskazówki dotyczące dokumentacji oraz odwołania do szablonów, przykładów i checklist. Część zasobów SPAN jest dostępna tylko użytkownikom NASA. | Dobór dokumentacji do potrzeb projektu i rozróżnienie planu, specyfikacji, procedury oraz raportu. Podlinkowany rozdział pochodzi z wersji B — traktowałbym go jako materiał metodyczny. [Documentation Guidance](https://swehb.nasa.gov/spaces/SWEHBVB/pages/32604351/7.18%2B-%2BDocumentation%2BGuidance) |
| **arc42** | Gotowy szablon dokumentacji architektury: 12 sekcji, objaśnienia, wskazówki i przykłady. | Stałe miejsce dla kontekstu, ograniczeń, decyzji architektonicznych, jakości i słownika. To szablon architektury, nie całego SDLC. [Szablon arc42](https://arc42.org/overview/) |
| **Diátaxis** | Rozdzielenie tutoriali, instrukcji wykonania zadania, dokumentacji referencyjnej i wyjaśnień. | Oddzielenie **nauki procesu od instrukcji jego wykonywania** — dokładnie tego, co mieszało się w naszej rozmowie. To metodyka dokumentacji, nie standard kontroli procesu. [Przewodnik Diátaxis](https://diataxis.fr/start-here/) |

Najbliższe Twojemu problemowi jest **połączenie idei DRD z prostymi regułami repozytorium**. Nie znam jednego z tych przewodników, który sam zapewniałby kompletny boilerplate i skuteczne ograniczenie miejsc zapisu agenta.

Dla nowego projektu proponowałbym taki punkt wyjścia — **to nasz projekt układu, nie układ wymagany przez wymienione źródła**:

```text
process/       reguły pracy, role, wzorce i kontroler struktury
project/       cel, plan, decyzje, ryzyka i punkt wznowienia
spec/          wymagania, słownik i kontrakty
design/        architektura i uzasadnienia rozwiązań
src/           kod produktu
tests/         testy produktu
records/       zapisy wykonania, przeglądów i odbiorów
reports/       generowane widoki
docs/          instrukcje, wyjaśnienia i lekcje
experiments/   odizolowane próby i demonstracje
sources/       materiały źródłowe lub wersjonowane odsyłacze
```

Nie tworzyłbym od razu wszystkich dokumentów. **Boilerplate powinien znać ich dozwolone miejsca, ale tworzyć je dopiero wtedy, gdy są potrzebne.**

Dla każdego rodzaju artefaktu wystarczy krótka definicja:

> **Po co istnieje → gdzie jest źródło kanoniczne → minimalna zawartość → kto może zmieniać → jakie ma powiązania → co sprawdza narzędzie.**

Przykładowo eksperyment ma własny cel, kod i wynik. Jego zakończenie może uzasadnić decyzję projektową, ale nie zmienia automatycznie specyfikacji produktu. Walidator pilnuje miejsca i wymaganych odniesień; człowiek oraz agent oceniają sens treści.

**Moja rekomendacja:** z ECSS zaczerpnąć sposób definiowania artefaktów, z arc42 wybrane elementy architektury, z Diátaxis rozdział treści edukacyjnych. NASA wykorzystać pomocniczo do sprawdzenia zawartości potrzebnych dokumentów. Obowiązkowe pola, reguły ścieżek i ograniczenia zapisu zaprojektować jako osobną, małą warstwę boilerplate’u.

**Dalej:** zacząłbym od jednej tabeli typów artefaktów i ich reguł, a następnie sprawdził ją na zwykłym zadaniu, zmianie wymagania oraz eksperymencie — przed tworzeniem generatora i rozbudowanych szablonów.
``````

### M15 — Użytkownik — 2026-11-10T16:38:16.429Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 6.

``````text
Mam takie teretyczne pytanie. Czy da sie zapisac pelne wymagania naszego procesu/systemu za  pomoca  diagramow? Czy w ogole jest mozliwe teoretycznie objecie prozy wymagani za pomoca wylacznie diagramow?
``````

### M16 — Asystent — 2026-11-10T16:38:45.306Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 11.

``````text
**Teoretycznie tak — dla jasno ograniczonego modelu systemu, jeśli diagramy mają precyzyjnie zdefiniowane znaczenie. Natomiast zwykłymi diagramami trudno zastąpić całość wymagań, ich uzasadnienia i wiedzę o rzeczywistym świecie.** Kluczowa różnica dotyczy nie obrazu i tekstu, lecz **precyzji języka**.

**Diagram może być językiem specyfikacji**

Proza, tabela, równanie i diagram to różne sposoby zapisu informacji. Diagram może określać bardzo dokładnie:

- jakie obiekty istnieją;
- jakie mają relacje;
- jakie stany i przejścia są dozwolone;
- jakie warunki dopuszczają operację;
- co następuje po błędzie.

Ale trzeba ustalić, co oznacza każdy symbol. Strzałka może znaczyć „następuje potem”, „zależy od”, „wywołuje” albo „jest dowodem dla”. Bez jednoznacznej semantyki obraz jedynie przenosi niejasność z prozy na strzałki.

**Na naszym przykładzie**

Możemy narysować:

```mermaid
stateDiagram-v2
    [*] --> Przygotowanie
    Przygotowanie --> DoOdbioru: wymagane kontrole spełnione
    DoOdbioru --> Odebrany: operator przyjmuje
    DoOdbioru --> Przygotowanie: zmieniła się podstawa oceny
```

To pomaga zrozumieć przebieg, ale jeszcze nie określa:

- które kontrole są wymagane i dla jakiego zakresu;
- czy sprawdzono właściwe wersje materiałów;
- co dokładnie obejmuje decyzja operatora;
- co zrobić, jeśli zmiana podstawy i decyzja przyjdą jednocześnie;
- czy ponowienie polecenia tworzy drugą decyzję.

**Można dopisać te reguły do modelu graficznego.** Wtedy jednak potrzebujemy dodatkowych warunków, typów danych, ograniczeń i definicji operacji. Diagram staje się zapisem programu lub formalnej specyfikacji. Nadal jest możliwy, ale niekoniecznie łatwiejszy do czytania.

**„Pełne wymagania” mają dwa różne znaczenia**

| Co chcemy objąć | Czy diagramy mogą wystarczyć? |
|---|---|
| Wszystkie reguły przyjętego, ograniczonego modelu | Tak, przy odpowiednio bogatym języku i jednoznacznej semantyce |
| Wszystkie rzeczywiste potrzeby, sytuacje i ryzyka | Sam sposób zapisu nie zapewnia kompletności; możemy czegoś nie rozpoznać |
| Poprawność modelu względem intencji użytkownika | Diagram jej nie dowodzi — potrzebujemy przykładów, przeglądu i sprawdzenia w użyciu |

Podobnie „operator rozumie następny krok” można zapisać jako etykietę diagramu, lecz etykieta nie definiuje jeszcze, **jak rozpoznamy zrozumienie**.

Dla nas wybrałbym więc **jeden spójny model, przedstawiany kilkoma sposobami**:

- diagramy — struktura i przebieg;
- tabele — reguły i przypadki;
- krótkie definicje — znaczenie pojęć;
- testy — obserwowalne oczekiwania;
- krótka proza — cel, uzasadnienie i granice.

To nie musi oznaczać pięciu ręcznie utrzymywanych kopii. Część widoków można generować ze wspólnego zapisu. Najważniejsza jest zgodność znaczenia między nimi.

**Dalej:** dobrym ćwiczeniem byłoby zapisanie jednej naszej reguły najpierw diagramem, a następnie wskazanie dokładnie, których informacji diagram jeszcze nie wyraża.
``````

### M17 — Użytkownik — 2026-11-10T16:40:59.179Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 18.

``````text
Na bazie tojej wiedzy o diagrmach UML, BPMN, DMN, i innych ktore znasz sprobouj zobrazowac jedna regule i wskazac czego brakuje
``````

### M18 — Asystent — 2026-11-10T16:41:02.313Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 21.

``````text
Wezmę regułę z naszego procesu: **wynik testu starej wersji można zachować w historii, ale nie może zaliczyć sprawdzenia nowej wersji**. Pokażę ją jako przebieg i tabelę decyzji, a następnie wskażę, czego te zapisy jeszcze nie określają.

``````

### M19 — Asystent — 2026-11-10T16:41:38.356Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 30.

``````text
**Pokażmy regułę: „Wynik testu starej podstawy zachowujemy, ale nie zaliczamy nim sprawdzenia nowej podstawy”.** To przykład edukacyjny — nie nowa reguła przyjęta do naszego systemu.

„Podstawa” oznacza tu zestaw wersji: **wymagania, testu i kodu**. Za chwilę zobaczysz, dlaczego samo to zdanie wymaga doprecyzowania.

**1. Diagram sekwencji — co dzieje się między uczestnikami**

Używam Mermaid jako uproszczonego zapisu diagramu sekwencji znanego z UML.

```mermaid
sequenceDiagram
    actor O as Operator
    participant A as Agent
    participant T as Wykonawca testu
    participant S as System procesu
    participant H as Historia wyników

    A->>T: Uruchom test dla podstawy B1
    Note over T: Test trwa
    O->>S: Zatwierdź zmianę wymagania
    S->>S: Bieżąca podstawa staje się B2

    T-->>S: Wynik PASS dla B1
    S->>H: Zachowaj wynik z odniesieniem do B1
    S->>S: Porównaj B1 z bieżącą B2
    S-->>A: Wynik zapisany, ale nie zalicza B2
    S-->>O: Ten wynik nie potwierdza nowej podstawy
```

**Co już wiemy:** wynik nie ginie, jego pochodzenie pozostaje widoczne, a spóźniony PASS nie staje się automatycznie dowodem dla nowej pracy.

**Czego jeszcze nie wiemy:** co dokładnie znaczy „porównaj podstawy” i jak system wybiera odpowiedź.

**2. Tabela decyzji — według jakiej reguły klasyfikujemy wynik**

DMN pozwala opisywać logikę decyzji tabelami. Poniżej szkic takiej tabeli; nie jest jeszcze wykonywalnym modelem DMN. Dla polityki **Unique** reguły nie powinny się nakładać. [Specyfikacja OMG DMN, §8.2](https://www.omg.org/spec/DMN/1.3/PDF)

Zakładamy, że wynik został już poprawnie zidentyfikowany i dopuszczony do zapisu.

| Podstawa wyniku względem bieżącej | Wynik testu | Czy ten wynik może stanowić pozytywny dowód dla bieżącej podstawy? |
|---|---|---|
| Identyczna | PASS | Tak, w zakresie tego sprawdzenia |
| Identyczna | FAIL lub ERROR | Nie |
| Różna | Dowolny | Nie — dotyczy innej podstawy |
| Nie można ustalić | Dowolny | Nie — brak ustalonej podstawy |

To **ocena jednego wyniku**, nie odbiór przyrostu ani stwierdzenie, że wszystkie testy przechodzą. Nadejście starego wyniku również nie powinno samo usuwać nowszego, prawidłowego dowodu.

**3. Co nadal pozostaje nieopisane?**

| Brak | Dlaczego ma znaczenie | Czym można go uzupełnić |
|---|---|---|
| Dokładna definicja podstawy | Zmienić mogły się również konfiguracja, dane lub kryteria oceny | Model danych, typy i reguły identyfikacji |
| Wiarygodność wyniku | Agent może wpisać PASS bez wykonania testu | Kontrakt dostarczenia dowodu i granica zaufania |
| Zmiana podczas porównania | System porówna B1, a przed zapisaniem oceny pojawi się B2 | Model współbieżności i warunek atomowej operacji |
| Ponowne dostarczenie wyniku | Powtórzona wiadomość może utworzyć duplikat | Identyfikator wykonania i kontrakt ponawiania |
| Znaczenie starego FAIL | Błąd starej wersji może nadal występować w nowej | Analiza wpływu; nie wolno automatycznie uznać go za nieistotny |
| Trafność testu | Poprawnie przypięty PASS może pochodzić z bezużytecznego testu | Przegląd oczekiwań, kontrprzykłady i sprawdzenie czułości |

**To nie oznacza, że diagramy nie potrafią wyrazić tych rzeczy.** Wiele braków można zamodelować kolejnymi diagramami i ograniczeniami. Natomiast zapisanie pola „dowód wiarygodny” lub „test adekwatny” nie daje mechanizmu ustalenia jego prawdziwości.

Ten przykład pokazuje różnicę: **diagram sekwencji porządkuje współpracę, tabela decyzji precyzuje wybór, a model danych określa, o czym właściwie podejmujemy decyzję.** Dopiero ich zgodność daje użyteczną specyfikację.

**Dalej:** następnym krokiem byłoby zdefiniowanie „podstawy sprawdzenia” — to obecnie najważniejsze niedopowiedzenie tej jednej reguły.
``````

### M20 — Użytkownik — 2026-11-10T16:44:59.230Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 37.

``````text
Jak to doprecyzujesz?
``````

### M21 — Asystent — 2026-11-10T16:45:32.454Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 42.

``````text
**Zdefiniowałbym „podstawę sprawdzenia” jako niezmienny zapis tego, co sprawdzaliśmy, wobec jakiego oczekiwania i na jakich istotnych danych.** Dzięki temu „test przeszedł” staje się konkretnym stwierdzeniem, którego zakres można ustalić.

To propozycja modelu dla naszego przykładu, jeszcze nie decyzja o implementacji.

**1. Najpierw rozdzielamy cztery rzeczy**

| Pojęcie | Znaczenie |
|---|---|
| **Sprawdzenie** | Co chcemy ustalić, np. „czy licznik poprawnie traktuje myślnik?” |
| **Podstawa** | Dokładne wersje materiałów potrzebnych do tego sprawdzenia |
| **Wykonanie** | Konkretne uruchomienie testu na tej podstawie |
| **Wynik** | Obserwacja z tego wykonania: PASS, FAIL albo ERROR, wraz z dowodem |

Jedno sprawdzenie może mieć wiele wykonań. **Nowe wykonanie nie nadpisuje wcześniejszego wyniku.**

**2. Podstawa ma jawne pola**

Dla naszego przykładu:

```text
Podstawa B1:
  wymaganie:       R1, rewizja 1
  przypadek testowy: T1, rewizja 1
  kod:             konkretna rewizja kodu
  dane testowe:    D1, rewizja 1
  kryterium oceny: K1, rewizja 1
```

Każde odniesienie musi wskazywać zachowaną, jednoznaczną treść. Sama nazwa pliku albo etykieta „aktualny” nie wystarczy.

Nie trzeba przechowywać wszystkiego osobno: jeśli dane i oczekiwany wynik są częścią wersjonowanego testu, odwołanie do testu może identyfikować również je. **Unikamy dwóch ręcznie utrzymywanych zapisów tej samej informacji.**

Konfigurację, środowisko czy wersję biblioteki dodajemy wtedy, gdy wpływają na znaczenie danego sprawdzenia. Zestaw wymaganych składników określamy **przed wykonaniem**, zamiast dobierać go później do otrzymanego wyniku.

**3. „Aktualny” oznacza zgodność z konkretnym celem**

Przykład:

- wymaganie R1@1: `ala-ma` oznacza **jedno słowo**;
- wymaganie R1@2: `ala-ma` oznacza **dwa słowa**;
- stary test oczekujący jednego słowa nadal przechodzi.

Kod i test mogą pozostać identyczne. Zmiana wymagania wystarcza jednak, żeby podstawa była inna:

```text
B1.wymaganie = R1@1
B2.wymaganie = R1@2

B1 ≠ B2
```

Wynik dla B1 pozostaje prawdziwą informacją historyczną. Nie potwierdza B2.

**4. Reguła staje się sprawdzalna**

> Wynik PASS może być rozpatrywany jako pozytywny dowód dla wskazanego sprawdzenia tylko wtedy, gdy jego wykonanie ma ustaloną podstawę zgodną ze wszystkimi wymaganymi składnikami podstawy docelowej.

| Sytuacja | Reakcja |
|---|---|
| Wszystkie wymagane odniesienia zgodne | Wynik kwalifikuje się do dalszego użycia |
| Co najmniej jedno różne | Zachować wynik; nie zaliczać nim nowej podstawy |
| Brakuje wymaganego odniesienia | Oznaczyć „podstawa nieustalona”; nie zgadywać zgodności |

Zgodność sprawdzamy **przy użyciu wyniku**, a nie tylko przy jego zapisaniu. Jeśli podstawa zmieni się w międzyczasie, wcześniejsza kwalifikacja nie wystarcza.

**Pozostaje jedna świadoma granica:** zgodność wersji nie dowodzi, że test jest trafny. Mechanizm odpowiada „czy to wynik dotyczący tych materiałów?”, a przegląd odpowiada „czy to sprawdzenie rzeczywiście wystarcza?”.

**Dalej:** tę regułę można już testować w izolacji na trzech przypadkach z tabeli, bez budowania całego silnika procesu.
``````

### M22 — Użytkownik — 2026-11-10T16:52:17.685Z

Źródło: `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl`, wiersz 49.

``````text
Ja mam taki problem poznawczy. Na bazie naszej rozmowy od "Potrzebuje plik przekazania dla nowego agenta ..." poruszylem wiele tematow i potrzebuje twojej pomocy w zaplanowaniu prac wedlug zaleznosci. Jak bys wyznaczayl kolejnosc prac? Zapisz najpierw verbatim rozmowe od tego momentu do pliku.
``````

## Pochodzenie i kontrola

Katalog źródłowy: `/Users/michal/.codex/sessions/2026/11/10/`. Plik wynikowy nie zależy od zachowania tego katalogu ani plików tymczasowych. SHA-256 poniżej dotyczy bajtów prefiksu źródła do końca wskazanego wiersza, ponieważ log sesji może być dalej dopisywany.

| Plik JSONL | Zakres odczytu | SHA-256 prefiksu do końca zakresu |
| --- | --- | --- |
| `rollout-2026-11-10T13-03-39-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c557-ad06-7443-860c-e8bbad0dfff9.jsonl` | 9–132 | `6a748b8d7cba03cbe5e4e079b6bd3604cc07f5fdf6d40f58c7b2cde350fe4f0e` |
| `rollout-2026-11-10T14-24-14-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c5a1-7405-71a1-b93c-1df224ada6bb.jsonl` | 6–83 | `35d4d75c3b87cc83ed72e226e1607cfa7b3929f39b4bcaf93383a2cbe32ee9f3` |
| `rollout-2026-11-10T17-37-46-01a1683c-f5b2-7581-85b5-97e1fd67e1f7_01a1c652-9ff7-70f1-b918-6c082530355d.jsonl` | 6–49 | `585a3ed64acaf05e603ce0bfe8acf900a8fd1cdb536be293f050b96f2e82e590` |

Kontrola: 22/22 treści po zapisaniu porównano znak w znak z wybranymi wiadomościami JSONL; kolejność zgodna z ich znacznikami czasu. Wybór gałęzi oceniono względem rozmowy dostępnej agentowi, nie na podstawie samej kolejności wszystkich logów.
