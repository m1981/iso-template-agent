# Recenzja karty pierwszej dostawy boilerplate’u

2026-11-10 · A-38 · rola: recenzent wymagań, modelu informacji i granic dostawy SDLC. Zlecenie U: „zrob review tego co agent dostarczyl”.

**Bieżący wynik: v2 została ponownie odczytana; R1–R4 zamknięte na poziomie karty, rekomendacja przyjęcia v2 do dalszego projektowania — §5 poniżej. Decyzja D1 nadal należy do Michała.**

**Historyczny wniosek dla v1: kierunek poziomu 1 jest uzasadniony, ale nie rekomenduję przyjęcia całej karty v1 i jej §5 jako kryteriów bez korekty R1–R3.** R4 doprecyzowuje sposób użycia walidatora. Nie potrzeba zmiany stosu, nowego modelu całego procesu ani mechanizmu zgód. Poprawki należą do autora; operator nadal podejmuje jedną decyzję o gotowym zakresie.

## 1. Podstawa i granice recenzji

- Badany plik: [karta](boilerplate-first-delivery-card.md), robocza v1, 123 wiersze, SHA-256 `7549fdce3461ea73b7549bc60b92ae731d20c6d00e063636a05ce8b7ca679ea3`. Jest nieśledzony: sam HEAD nie identyfikuje tej dostawy.
- HEAD repo przy odczycie: `e953ff1ba2a9c624f751c3863a570f9623f04fae`, tag `baseline-04-przekazanie-boilerplate`. Odczytano również niezacommitowane dodatki A-37/Z-125, brief i odsyłacz w handoff; nie zmieniono tych historycznych zapisów ani karty autora.
- Źródła oceny: [handoff §11–13](process-tool-handoff.md), [kontrakt D-78](../process-simulator/collaboration.md), [AGENTS procesu P-01/P-05/P-08](../../template/process/AGENTS.md), bieżący mandat recenzji. To recenzja spełnienia naszych ustaleń, nie ocena pełnej zgodności ISO.
- Autor karty jest inną sesją. Niniejszy recenzent wcześniej opracowywał handoff i ma wspólny kontekst; odrębna recenzja karty nie jest dowodem niezależności poznawczej ani formalnym VER/VAL/ACC.
- Nie ma kodu nowego walidatora. Poniższe kontrprzykłady są przejściami dokumentacyjnymi, nie uruchomionymi testami lub dowodami defektu implementacji. Nie odtwarzano mandatu drugiej sesji z jej pełnego dziennika: jej relacja o poleceniu przygotowania karty nie została tu niezależnie uwierzytelniona. Nie stwierdzam samowolnego zlecenia na podstawie samego braku tego dziennika.

## 2. Ustalenia

Priorytet P1: usunąć niejednoznaczność gwarancji przed przyjęciem kryteriów. P2: poprawić instrukcję lub sposób użycia przed przyjęciem karty. „Defekt” poniżej oznacza defekt treści dokumentu, nie błąd istniejącego programu.

| ID / kategoria / priorytet | Problem i dowód | Skutek / kontrprzykład | Minimalna poprawka i sprawdzenie zamknięcia |
| --- | --- | --- | --- |
| **R1 — brak, P1** | Karta Z1/Z2 oraz S1.4/S2.2 (wiersze 37–38, 54–56) obiecuje rozpoznanie duplikatu tego samego zakresu i pliku eksperymentu poza pakietem, ale nie określa obserwowalnego źródła typu, zakresu ani przynależności. Poziom 1/S1.2 obiecuje również proponowane miejsce bez warunku rozpoznania typu. | Plik `docs/note.md` pasuje do dozwolonej ścieżki notatek. Z samych bajtów/ścieżki nie wiadomo, czy to zwykła notatka, czy wynik próby EXP-002, który powinien leżeć w pakiecie. Drugi słownik można wykryć na deklaracjach, lecz nie na samym zamiarze autora. Różne implementacje mogą inaczej zaliczyć S2.2. | Już w karcie ograniczyć gwarancję do jawnie zadeklarowanego typu/zakresu/pakietu i reguł ścieżek. Wskazać, co następuje przy brakującej, sprzecznej lub niejednoznacznej deklaracji — brak klasyfikacji nie ma udawać pełnego sprawdzenia. Proponowane miejsce tylko, gdy da się je wyznaczyć. Dokładną składnię pozostawić etapom 2–3. Dodać przykład w dozwolonym ogólnie katalogu z deklaracją przynależności do eksperymentu oraz przypadek bez takiej deklaracji; nie obiecywać odgadywania intencji. |
| **R2 — brak, P1** | S3.3 (wiersz 61) wymaga różnicy polityki i „nie traktuje zmiany jako zatwierdzonej”, a nie wskazuje podstawy porównania, polityki stosowanej do oceny ani końcowego wyniku. Z1 mówi o jednym pliku polityki; §7 wyłącza mechanizm tożsamości i zgód. | P0 zabrania pliku, kandydat P1 go dopuszcza. Ocena według P1 może dać PASS z ostrzeżeniem, a według P0 naruszenie. Oba zachowania mieszczą się w obecnym tekście. Pierwszy projekt bez historii nie ma jeszcze oczywistego poprzednika do diffu; HEAD też nie oznacza automatycznie przyjętej polityki. | Opisać wejście „wskazana podstawa polityki” i odrębnego kandydata. Wynik podaje używaną wersję i ograniczenie: nie ocenia uprawnienia do zmiany. Wybrać reakcję dla zmiany i braku podstawy, w tym pierwszego uruchomienia; brak podstawy nie daje pełnego PASS. To porównanie jawnych wersji, nie nowy system akceptacji. Przejść P0/P1, brak podstawy i zatwierdzone wcześniej P1; szczegóły nośnika pozostawić etapowi 3. |
| **R3 — potwierdzony defekt dokumentu, P2** | Z5 (wiersz 41) mówi ogólnie, że wynik próby nie zmienia specyfikacji bez decyzji. Jest szersze niż S2.4/P-08 o zmianie zatwierdzonego wymagania i niż D-78 oraz handoff §12.5–12.6, które zachowują autonomię techniczną w mandacie. | Agent po zleconym eksperymencie technicznym poprawia roboczy opis formatu, nie zmieniając zatwierdzonego zakresu, ryzyka czy zobowiązań. Literalne Z5 wymaga zgody także tutaj, choć wcześniejszy kontrakt pozwala agentowi dobrać środki. Powstają zbędne pytania do operatora. | Zastąpić zdaniem: „Wynik próby nie zatwierdza zmiany. Agent aktualizuje materiały w granicach mandatu; zmiana przyjętych ustaleń lub spraw z listy eskalacji wymaga decyzji operatora”. Przejść dwa przypadki: techniczne doprecyzowanie robocze i zmiana zatwierdzonego wymagania. Zachować kontrolę wpływu bez zgody na każdą edycję specyfikacji. |
| **R4 — brak, P2** | §3/§10 uzasadnia wystarczalność poziomu 1 zgodą na commit (wiersze 31, 121). Z5 i rola wykonawcy wymagają uruchomienia walidatora, lecz nie określają obowiązkowego pokazania wyniku/błędu/braku uruchomienia przy zakończeniu pracy. | Zakaz samodzielnego commita nie powoduje wykonania kontroli ani jej odczytu przez operatora. Agent może pominąć instrukcję i poprosić o commit, a operator nadal musi o kontroli pamiętać. Karta uczciwie zaznacza, że walidator działa tylko po uruchomieniu; luka dotyczy uzasadnienia i domknięcia użytkowego. | Zachować poziom 1 jako świadomie ograniczoną próbę. Dopisać do instrukcji meldunek zakończenia: polecenie, używana polityka, wynik i znane ograniczenia; niewykonanie/awaria jawnie oznaczone. Zmiana plików objętych kontrolą po wyniku wymaga ponownego uruchomienia przed zgłoszeniem zakończenia, jako instrukcja bez automatu P3. W próbie użycia sprawdzić, czy operator widzi brak wyniku bez pytania. Nie przedstawiać tego jako technicznej blokady, a „tani hook później” jako niezweryfikowaną hipotezę kosztu. |

R1 i R2 nie wymagają teraz pełnego schematu danych. Karta ma jedynie ustalić granicę obietnicy i oczekiwaną reakcję, aby późniejsze decyzje implementacyjne nie zmieniły po cichu zakresu zatwierdzonego przez Michała.

## 3. Co zachować i czego teraz nie dokładać

- Czytelny rozdział wykrywania, odmowy commita i blokady zapisu; pierwszy poziom nadal jest rozsądną rekomendacją.
- Walidator tylko odczytuje, obejmuje nieśledzone pliki; nie wymaga wdrażania API, Flowable lub tożsamości.
- Trzy scenariusze i rozdział testów mechanicznych od próby odtworzenia kontekstu. Przypadki S1–S3 są dobrą podstawą po korekcie granic.
- Jedno źródło polityki, jawne wyjątki, wydzielona próba, punkt wznowienia i zachowanie decyzji operatora o zakresie.
- Oddzielenie rozpoznania użyteczności od późniejszej oceny przy uzgodnionych progach. Liczba zmian polityki/wyjątków w §8 jest tylko przybliżeniem nakładu: w protokole etapu 5 uwzględnić także aktualizacje zwykłych zapisów i potrzebne interwencje. Nie otwierać osobnego projektu pomiarowego.

**Doprecyzowania na etapy 2–3, nie dodatkowe blokery karty:** format deklaracji i identyfikatorów, nakładanie wzorców, dokładne wyłączenia build/cache (nie utożsamiać automatycznie z całym `.gitignore`), zachowanie wobec nieczytelnych plików/błędnej polityki i linków symbolicznych, kody wyjścia, start pustego projektu. Wskazany zakres trzeba testować na rzeczywiście nowym projekcie, bez ukrytej zależności od zawartości tego laboratorium.

Miejsce implementacji można rozstrzygnąć później, lecz przed przyjęciem kontraktu zależnego od konkretnych narzędzi obecnego szablonu. P-08 może stanowić wzorzec instrukcji nowego projektu; samo odesłanie do obecnego repo nie dowodzi, że nowy boilerplate go dostarcza. Nie importować przy okazji wszystkich bramek ani planu MS-01/gtd2.

Nie traktuję braku ochrony przed celowym obejściem, aktualności dowodów P3, CNC lub pełnej niezależności recenzenta jako usterki tej karty: są jawnie poza zakresem. Nie żądam hooka lub sandboxa jako warunku pierwszej dostawy.

## 4. Wykonane kontrole i domknięcie

Wykonano odczyt karty, diff trzech plików ciągłości i przejście R1–R4 na opisanych kontrprzykładach. To przegląd dokumentacyjny. Uruchomiono `make check`: 265 elementów, 0 błędów, dwa wcześniejsze W1 (MIG-01/02). Sprawdzono 4/4 ścieżki lokalnych linków raportu i `git diff --check`; potwierdzono niezmienność SHA-256 karty. Wynik w Z-126. Zielone make check nie potwierdza semantyki karty, a check_refs pomija reference/.

**Właściciel korekt: autor karty. Następny krok:** opracować v2 z rozliczeniem R1–R4 i oznaczyć, jakie zmiany kryteriów wymagają decyzji Michała. **Warunek zamknięcia recenzji:** podana podstawa i zakres wykrywania, jednoznaczne przypadki P0/P1/brak podstawy, zachowane D-78, wynik kontroli widoczny w meldunku; ponowny odczyt zmienionych fragmentów. Zgoda na recenzję nie jest zgodą na implementację, commita ani przyjęciem D1.


## 5. Ponowny odczyt v2 — A-40

2026-11-10 · badany plik [karty v2](boilerplate-first-delivery-card.md), SHA-256 `24cf42338ccefb0cd73fe4ea69e1e4acda872404af0ba304074ad7bc208e00e0`. Rzeczywiście przeczytano zmienione §1–11 i porównano je z zachowaną v1, R1–R4 oraz granicą etapów 1/2/3 w handoff. Zmiana v1 → v2: 100 dodanych i 37 usuniętych wierszy. Karta autora pozostała niezmieniona.

**Wniosek: zamykam R1–R4 jako uwagi do karty pierwszej dostawy. Rekomenduję przyjęcie v2 jako podstawy dalszego projektowania.** To nie jest zatwierdzenie przez Michała, odbiór działającego produktu ani stwierdzenie gotowości kompletnej specyfikacji do kodowania. Szczegóły słusznie pozostają w etapach 2–3; nie wprowadzamy kolejnej rundy rozbudowy karty.

| Uwaga | Sprawdzenie dokumentacyjne i wynik | Status |
| --- | --- | --- |
| R1 | §4.1 i S1.5–S1.6/S2.2–S2.4 rozdzielają dane jawne od zamiaru autora. `docs/note.md` z deklaracją pakietu ma naruszenie; bez deklaracji może przejść jako zwykła notatka. Brak rozpoznania przy wymaganej deklaracji nie daje pass. Brak propozycji miejsca jest jawny. | Zamknięta; zawężenie do deklaracji jest widoczną granicą D1, nie gwarancją wykrycia wszystkich błędnie umieszczonych treści |
| R2 | §4.2/S4 wskazują podstawę i kandydata, ocenę według podstawy oraz jej wersję w wyniku. P0 zabrania/P1 dopuszcza → fail; brak podstawy → incomplete; nieczytelna polityka → error; przyjęte i wskazane P1 może dać pass przy braku naruszeń. Wynik informacyjny kandydata nie zastępuje oceny podstawowej. | Zamknięta na poziomie zakresu. Związek podstawy z decyzją utrzymuje człowiek/agent; walidator nie uwierzytelnia tego związku i karta to mówi |
| R3 | Z5b i S2.6–S2.7 odróżniają zmianę roboczą w mandacie od zmiany zatwierdzonego wymagania. P-08 jest wzorcem, nie rzekomo już dostarczoną funkcją nowego boilerplate’u. | Zamknięta; autonomia D-78 zachowana |
| R4 | Z5c/S3.3–S3.4 wymagają jawnego meldunku, również przy awarii lub braku uruchomienia, oraz ponowienia po zmianie. §3 nie wywodzi kontroli ze zgody na commit. §8 obejmuje widoczność braku wyniku. | Zamknięta; obowiązek jest instrukcją sprawdzaną w próbie użycia, bez obietnicy egzekwowania |

### Dwa doprecyzowania do już przewidzianego kontraktu etapu 3

Nie blokują decyzji o zakresie, ale muszą wejść do przyszłej tabeli reguł i testów. Właściciel: autor kontraktu; moment: przed implementacją.

1. **Zbieg stanów:** określić pierwszeństwo wyników, np. brak podstawy razem z uszkodzonym kandydatem, oraz czy błąd dodatkowej oceny kandydata przesłania wynik możliwy do uzyskania według poprawnej podstawy. V2 podaje pojedyncze sytuacje; etap 3 ma ustalić ich kombinacje. Nie trzeba dodawać mechanizmu zgód.
2. **Rozdział testu od osądu w S2.3:** wynik `pass` dla poprawnej zwykłej notatki bez deklaracji da się przetestować mechanicznie; ocena, że jej treść powinna należeć do eksperymentu, jest poza walidatorem. W etapie 3 rozdzielić te dwa sprawdzenia (obecna etykieta to tylko „ocena”). Ustalić też zakres ponowienia z Z5c: zmiana wejść objętych kontrolą wymaga ponowienia; samo wyświetlenie/utrwalenie wyniku nie może wywoływać niekończącej się pętli meldunków.

### Zachowanie podstawy recenzji

Z-127 trafnie podaje, że v1 nie była w Git, ale hash **identyfikuje bajty, nie przechowuje ich i nie pozwala ich odtworzyć**. Pozostawienie jedynej kopii w katalogu tymczasowym było brakiem trwałości dowodu przeglądu. Recenzent odnalazł podany scratchpad, potwierdził pełny SHA-256 z A-38 i skopiował bajtowo v1 do [historycznej migawki](evidence/boilerplate-first-delivery-card-v1.md). Nie usunięto kopii tymczasowej.

Migawka jest wyłącznie materiałem dowodowym v1, nie drugą aktywną kartą. Jej odnośniki względne zachowano jako część oryginalnych bajtów; odnoszą się do pierwotnego położenia karty, nie są mapą czytania katalogu evidence. Aktywna propozycja pozostaje w `boilerplate-first-delivery-card.md`. To naprawa archiwizacji istniejącego dokumentu, bez nowej polityki zatwierdzania lub commita.

Wyniki kontroli zapisu i niezmienności karty: Z-128. Nie wykonano testów nowego walidatora, implementacji, renderowania Mermaid, kontaktu z inną sesją ani decyzji D1 za operatora. Ograniczenie niezależności z §1 nadal obowiązuje.
