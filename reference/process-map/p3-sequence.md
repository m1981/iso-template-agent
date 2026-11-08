# P3 na diagramach sekwencji — kto robi co i na jakiej podstawie

2026-11-08 · A-25. Czytaj kolejno **1 → 2 → 3**, w każdym diagramie od góry do dołu. Numeracja strzałek jest lokalna dla diagramu; nie oznacza kolejności wszystkich czynności w projekcie. Ciągła strzałka pokazuje polecenie/odczyt, przerywana odpowiedź. [Notacja Mermaid](https://mermaid.js.org/syntax/sequenceDiagram.html).

**Diagramy 1–2 przedstawiają proponowane powiązanie narzędzi. Diagram 3 pokazuje badanie, które rzeczywiście wykonaliśmy.** API oznacza logiczny interfejs procesu, nie decyzję o HTTP. CI oznacza koordynację wykonania; runner może być lokalny. W tej sesji nie uruchomiono testu aplikacji TextStats przez takie API/CI.

## Uczestnicy i ich odpowiedzialność

| Uczestnik | Co robi / przechowuje | Czego nie zastępuje |
| --- | --- | --- |
| Operator | Zamiar, zmiana zakresu, przyjęcie ryzyka, odbiór i wydanie | Nie potwierdza ręcznie każdego rzetelnego zapisu wyniku |
| Agent | Analiza, kod, testy, utrzymanie spójności, przygotowanie decyzji | Nie odbiera za operatora |
| Pliki projektu | Wymagania, plan, kryteria, kod i testy; logiczne produkty mogą współdzielić plik | Nazwa pliku nie jest tożsamością konkretnej rewizji |
| Git | Zachowane wersje i historia zmian | Commit nie oznacza akceptacji produktu ani dowodu uruchomienia; autor commita nie jest dowodem uprawnienia |
| Rejestry procesu | Zlecenia, zamrożone podstawy prób, wyniki, decyzje i potwierdzenia żądań | To logiczne rekordy; nie przesądzamy osobnej bazy ani osobnego pliku dla każdego typu |
| CI / runner | Pobiera wskazane wejścia, wykonuje test, tworzy raport | Zielony job nie rozstrzyga odbioru ani zastosowania do nowszego wymagania |
| Zachowany dowód | Raport i metadane wykonania, dostępne w niezmienionej postaci | Sam zmienny URL ani sam SHA kodu nie identyfikują całego wykonania |
| Adapter wyniku | Odczytuje raport; sprawdza/podaje pochodzenie i wiązanie z próbą; zgłasza wynik | Nie może zmienić starej podstawy na latest |
| API procesu | Kontroluje polecenie, zapisuje fakty, wylicza zastosowanie wyniku | Nie wykonuje osądu domenowego ani nie stwarza wiarygodności logu |
| Widok/karta | Pokazuje wynik, ocenioną podstawę, aktualne braki i następny krok | Jest odczytem, nie drugim ręcznym rejestrem |
| Recenzent — warunkowo | Osobne zadanie oceny treści/testów/modelu, jeśli wymaga tego zlecenie lub ryzyko | Nie uczestniczy obowiązkowo w każdym zapisie wyniku; drugi agent nie gwarantuje niezależności rozumowania. W A-24 osobnej recenzji nie było |
| TLC + runner badania | Sprawdzają formalny model i klasyfikują wyniki badania | Nie są uczestnikami docelowej obsługi każdego wyniku testu |

Pliki, rejestry, dowody i Git to różne **odpowiedzialności**, nie cztery konkurencyjne źródła tych samych informacji. Zgodnie z P-01 repozytorium pozostaje wiążącym źródłem artefaktów; CI może dostarczać materiał, lecz wybór jego wiążącej retencji/importu nadal wymaga rozwiązania Q1/Q3/Q4. Na diagramach „rejestry” oznaczają logiczny zapis w tej granicy, bez wyboru backendu. Rozdzielenie linii nie nakazuje mikroserwisów.

## 1. Skąd bierze się stary test i nowa potrzeba

**Kontekst przed P3 — propozycja integracji, nie zakres dowodu TLC.** Symboliczne C2/C3 oznaczają dwie zachowane wersje. Dla przykładu zakładamy wcześniejsze jawne zlecenie odpowiednich commitów; diagram nie daje agentowi stałej zgody na commit/push. Nie pokazujemy zdalnego pushu ani webhooka.

```mermaid
sequenceDiagram
    autonumber
    actor U as Operator
    participant A as Agent
    participant F as Pliki projektu
    participant G as Git
    participant P as API procesu
    participant R as Rejestry procesu
    participant C as CI / runner

    Note over U,C: PRZYKŁAD — przygotowanie poza modelem P3
    U->>A: Zlecam uzgodniony zakres: a-b ma dać 2
    A->>F: Utrzymuje wymaganie, plan, kryterium, kod i test
    opt Osobne jawne zlecenie commita
        U->>A: Zapisz przygotowany zestaw w Git
        A->>G: Commit materiałów C2
    end
    A->>P: Zarejestruj próbę run-2 na zachowanej podstawie
    P->>R: Zlecenie, rewizje wejść, kryterium oczekujące 2
    R-->>P: Próba zarejestrowana jako running
    P-->>A: Identyfikator run-2 i jej podstawa
    A->>C: Wykonaj run-2 na wskazanych wejściach
    C->>G: Pobierz zachowane materiały C2
    G-->>C: Wymaganie, kod, test i kryteria wskazanych rewizji
    Note over C: Test starego zestawu trwa
    U->>A: Zatwierdzam zmianę zakresu: a-b ma dać 1
    A->>P: Zapisz rzeczywistą decyzję operatora i jej zakres
    P->>R: Zachowaj decyzję — bez zmiany run-2
    A->>F: Aktualizuje wymaganie, plan, kryterium, kod i test
    Note over A,G: Nowy zestaw C3 zostaje zachowany zgodnie z mandatem
    A->>P: Udostępnij aktualną podstawę po uzgodnionej zmianie
    P->>R: Bieżąca podstawa C3, nowa wersja kontroli
    Note over R,C: run-2 nadal dotyczy C2 i oczekiwanego wyniku 2
```

Sposób rejestracji próby i zastosowania decyzji jest tu objaśnieniem otoczenia. P3 zaczyna się z wcześniej zarejestrowaną próbą; nie implementuje tych operacji. Przypisanie C2 musi obejmować wszystkie istotne wejścia, także środowisko/dane spoza Git, jeżeli wpływają na wynik. Sam commit nie wystarczy automatycznie do odtworzenia wykonania.

## 2. Spóźniony wynik, aktualny widok i ponowienie

**Rdzeń zachowania z kontraktu P3; transport i podział narzędzi proponowane.** Nazwy `run-2`, `q-1`, C2/C3 są przykładowe. Odtworzenie P3-T01/P3-T06 dotyczy symbolicznych akcji, nie wywołań rzeczywistego CI lub HTTP.

```mermaid
sequenceDiagram
    autonumber
    participant C as CI / runner
    participant E as Zachowany dowód
    participant A as Adapter wyniku
    participant P as API procesu
    participant R as Rejestry procesu
    participant V as Karta operatora
    actor U as Operator

    Note over C,U: C2 oczekuje 2, bieżąca C3 oczekuje 1
    C->>E: Zachowaj raport run-2: otrzymano 2, PASS dla C2
    C-->>A: Wynik run-2 jest dostępny
    A->>E: Odczytaj raport, metadane i pochodzenie
    E-->>A: Zachowany dowód dla C2
    A->>P: Odczytaj próbę i wersję kontroli
    P->>R: Pobierz run-2 oraz bieżący kontekst
    R-->>P: run-2 na C2, bieżąca C3, token t
    P-->>A: Podstawa próby i aktualny token t
    A->>P: record_check_result — q-1, run-2, PASS, dowód, token t
    Note over P,R: Uprawnienie, replay, token, próba, podstawa, dowód<br/>Warunki zmienne sprawdzone przy zatwierdzeniu
    P->>R: Atomowo: wynik C2, completed run-2, potwierdzenie q-1
    R-->>P: Zapis utrwalony, token t+1
    alt Odpowiedź dociera
        P-->>A: recorded — identyfikator wyniku C2
    else Odpowiedź ginie po zapisie
        P--xA: Brak potwierdzenia u klienta
        A->>P: Powtórz dokładnie q-1 z tym samym tokenem t
        P->>P: Sprawdź uprawnienie także przy ponowieniu
        P->>R: Odczytaj potwierdzenie q-1 i porównaj treść
        R-->>P: Ten sam zapisany wynik
        P-->>A: Poprzednie potwierdzenie — bez drugiego wyniku
    end
    U->>V: Pokaż aktualny stan przyrostu
    V->>P: Odczytaj bieżącą podstawę, wyniki i blokady
    P->>R: Odczytaj aktualny kontekst
    R-->>P: PASS dla C2, brak sprawdzenia C3
    P-->>V: Stary wynik zachowany, C3 nadal niesprawdzona
    V-->>U: Agent ma sprawdzić C3, teraz nie potrzeba Twojej decyzji
```

**Najważniejsze rozróżnienie:** `recorded` mówi „zapisaliśmy wynik tej próby”. Nie mówi „nowa wersja spełnia wymaganie” ani „operator odebrał przyrost”.

Odmowy niewrysowane w główną ścieżkę: brak uprawnień/pochodzenia, nieznana próba, zły dowód i niedozwolone pola nie tworzą wyniku; stary token **nowego** żądania daje CONFLICT. Wtedy odczytujemy stan i tworzymy nowe ID, zachowując starą podstawę dowodu. Natomiast po utracie odpowiedzi ponawiamy **to samo ID i treść**. W obu przypadkach nie zmieniamy wyniku na „dotyczy latest”.

Wariant, który model wykrył jako błąd: API zapisuje „PASS dla C3” z dowodu run-2/C2 (`latest_basis`). Wariant ponowienia: API sprawdza stary token przed rozpoznaniem q-1 i błędnie odmawia (`token_before_replay`). Pełne źródła: [kontrakt §11](worked-transition.md#11-p3--zapis-spóźnionego-wyniku-po-zmianie-podstawy), [mapa](p3-formal-map.md), [raport i kontrprzykłady](p3-tla/report.md).

## 3. Co faktycznie zrobiliśmy w tej sesji

```mermaid
sequenceDiagram
    autonumber
    actor U as Operator
    participant A as Agent autor
    participant F as Pliki modelu i oczekiwań
    participant T as Runner badania + TLC
    participant E as Pliki dowodów i raportu
    participant G as Git

    U->>A: Wykonaj ograniczoną próbę P3
    A->>F: Kontrakt, model, konfiguracje, własności i mutacje
    A->>T: Sprawdź konfiguracje i oczekiwane kontrprzykłady
    T->>F: Odczytaj konkretną wersję modelu
    T->>E: Zapisz logi, konfiguracje, kopie źródeł i SHA-256
    T-->>A: 26 kontroli, 26 świadków, 6 wykrytych mutacji
    A->>E: Wyjaśnij wynik, korekty modelu oraz granice
    A-->>U: Raport — bez dowodu działania realnego API i CI
    U->>A: Zrób commit
    A->>G: Commit 02b1752 z modelem i dowodami
    Note over U,G: Nie było produkcyjnego runnera TextStats, odbioru produktu ani osobnej recenzji
```

Pierwsza wersja monitorów zawierała błąd wykryty mutacjami, naprawiony przed końcową serią. Diagram 3 streszcza finalny przebieg; historię korekt zachowuje raport. Brakująca integracja, metoda pochodzenia i trwałość nie stają się wdrożone przez narysowanie strzałki.

## Obrazy i sprawdzenie

Jeśli podgląd Mermaid nie jest dostępny, otwórz obrazy: [1 — przygotowanie](p3-sequence/01-preparation.png), [2 — wynik i ponowienie](p3-sequence/02-result.png), [3 — wykonane badanie](p3-sequence/03-model-check.png). Źródłem jest tekst Mermaid powyżej; obrazy są wygenerowanym widokiem.

Sprawdzenie 2026-11-08: 3/3 diagramy wyrenderowane lokalnym Mermaid CLI 11.17.0 / Mermaid 11.17.2 i obejrzane. Poprawiono średniki w etykietach, które parser traktował jak separatory poleceń. Pierwszy start przeglądarki zablokował sandbox; render ponowiono z właściwym uprawnieniem. Przegląd autora porównał kolejność kontroli, zachowanie podstawy i replay z kontraktem §11.3–11.5. Nie wykonywano nowego CI/API ani ponownej serii TLC. Odtworzenie obrazów: `mmdc -i p3-sequence.md -o <katalog>/view.png -p <lokalna-konfiguracja-przegladarki.json> -w 2300`; pliki tymczasowe nie są potrzebne do odczytu dokumentu.
