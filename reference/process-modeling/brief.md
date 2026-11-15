# Brief: wykonywalny model procesu operator–agenci

2026-10-29 · D-83 · propozycja do uzgodnienia z istniejącym zakresem `iso-model-state`; nie nowa obowiązująca instrukcja procesu.

## Punkt wznowienia

**Bieżący stan toru boilerplate’u — A-44, 2026-11-15 (wejście dla nowej sesji):** przyjęte: [karta v2](boilerplate-first-delivery-card.md) jako podstawa projektowania (nagłówek karty nadal mówi „propozycja” — obowiązuje zapis w rejestrze) oraz [decyzje „widok stanu” i „zapis kontroli”](../../project/decisions.md#doprecyzowanie-karty-boilerplateu-widok-stanu-i-zapis-kontroli--2026-11-15). Gotowe, nieprzyjęte: [model informacji v2](boilerplate-information-model.md) i [projekt kontraktu etapu 3](boilerplate-control-contract.md) (C-01–C-20). Kolejność czytania: karta → model → kontrakt; recenzje A-38/A-40/A-42 zawierają uwagi, nie wymagania. **Brak aktywnego zlecenia.** Rekomendowany następny krok: niezależna recenzja projektu kontraktu, potem przyjęcie go przez Michała; etap 4 (implementacja) i wybór miejsca kodu wymagają osobnego zlecenia. Pakiet A-37–A-45 utrwalony w commicie „docs: utrwal karte, model i projekt kontraktu boilerplate (D-87)” na polecenie U (A-45); push nie wykonany. Plan/rejestr: A-44–45/Z-132–133.

**Wynik A-43, 2026-11-10:** [model informacji v2](boilerplate-information-model.md) po recenzji A-42 (rozliczenie M1–M4 w §7; v1 w evidence/) oraz [projekt kontraktu etapu 3](boilerplate-control-contract.md): treść polityki, reguły C-01–C-20 z przykładami. **Czekają na Michała:** [decyzje „widok stanu” i „zapis kontroli”](../../project/decisions.md#doprecyzowanie-karty-boilerplateu-widok-stanu-i-zapis-kontroli--2026-11-15); do tego czasu reguły C-14–C-16 są warunkowe. **Następne:** recenzja projektu kontraktu, potem przyjęcie przez operatora; implementacja (etap 4) wymaga osobnego zlecenia. Plan/rejestr: A-43/Z-131.

**Recenzja modelu — A-42 zakończone, 2026-11-10:** [raport A-41](boilerplate-information-model-review.md). M1–M4: oddzielić rozstrzygnięcie od przyjęcia i osie statusów, zaprojektować minimalny trwały ślad wyniku, nie ustanawiać wyłączenia widoku bez rozliczenia wpływu. Najbliższa rekomendacja dla autora: korekta modelu i rozliczenie uwag, następnie projekt kontraktu etapu 3 po zleceniu. Karta v2 i jej przyjęcie pozostają bez zmian; recenzja nie zleca implementacji. Kopia modelu v1 zachowana w evidence/. A-42/Z-130; D-100 okazało się nieobsługiwane, nie kolidujące z D-10 — bez naprawy parsera w tym zakresie.

**Wynik A-41 — D1 przyjęta, model v1, 2026-11-10:** Michał przyjął [kartę v2](boilerplate-first-delivery-card.md) jako podstawę dalszego projektowania ([zapis decyzji](../../project/decisions.md#decyzja-przyjęcia-karty-pierwszej-dostawy-boilerplateu--2026-11-10)). Etap 2 wykonany: [model informacji i źródeł](boilerplate-information-model.md) — 15 typów, źródło kanoniczne, właściciel, klasa mocy i relacje dla S1–S4. **Następne:** etap 3, kontrakt organizacji i kontroli, z listą z §6 modelu (doprecyzowania A-38/A-40 i nowe sprawy); wymaga zlecenia. Bez implementacji i commita. Plan/rejestr: A-41/Z-129.

**Recenzja — A-40 zakończone, 2026-11-10:** [ponowny odczyt v2, raport §5](boilerplate-first-delivery-review.md#5-ponowny-odczyt-v2--a-40). R1–R4 zamknięte na poziomie karty; rekomendowane przyjęcie v2 do dalszego projektowania, D1 nadal oczekuje Michała. Po decyzji najbliższy rezultat to etap 2 — minimalny model informacji i źródeł; bez zlecenia implementacji. Szczegóły kombinacji wyników/testu S2.3 pozostają w już przewidzianym etapie 3 u autora kontraktu. Odzyskano v1 i zachowano jako migawkę w evidence/; aktywna karta v2 niezmieniona. Plan/rejestr A-40/Z-128.

**Wynik A-39 — karta v2 (zakończone), 2026-11-10:** [karta pierwszej dostawy v2](boilerplate-first-delivery-card.md) po recenzji A-38; rozliczenie R1–R4 w §11 karty. Poziom 1 (wykrywanie) zachowany; walidator klasyfikuje tylko z jawnych danych (§4.1) i ocenia według przyjętej podstawy polityki (§4.2); meldunek zakończenia zawsze pokazuje wynik walidacji, awarię albo „nie uruchomiono”. **Następne:** ponowny odczyt zmienionych fragmentów przez recenzenta, potem decyzja Michała D1 o zakresie i gwarancji. Bez D1 etap 2 nie startuje. Plan/rejestr: A-39/Z-127.

**Recenzja — A-38 zakończone, 2026-11-10:** [raport karty v1](boilerplate-first-delivery-review.md). Kierunek wykrywania zachowany; przed przyjęciem całych kryteriów rekomendowane poprawki R1–R3 (dane klasyfikacji, podstawa polityki, autonomia D-78) oraz doprecyzowanie meldunku R4. Następny rezultat: autor przygotowuje v2 i rozlicza uwagi, po zleceniu korekty; potem ponowny odczyt zmienionych fragmentów. D1 pozostaje nierozstrzygnięte, nie przyjęto ani odrzucono karty za Michała. A-38/Z-126; karta autora bez zmian, bez implementacji i commita.

**Wynik A-37 — karta v1, zastąpiona przez v2 (A-39), 2026-11-10:** [karta pierwszej dostawy boilerplate’u](boilerplate-first-delivery-card.md): rekomendowana gwarancja to wykrywanie (walidator katalogu roboczego, także plików nieśledzonych), zakres Z1–Z5, scenariusze S1–S3. **Czeka na decyzję Michała D1** o zakresie i gwarancji; bez niej etap 2 z §11.2 nie startuje. Plan/rejestr: A-37/Z-125.

**Utrwalenie i odpowiedź — A-36, 2026-11-10:** [sześć spraw i momenty decyzji, §13 przekazania](process-tool-handoff.md#13-odpowiedź-na-sześć-otwartych-spraw-nowego-agenta). U zlecił commit i etykietę; punkt odniesienia pakietu A-32–36: `baseline-04-przekazanie-boilerplate`. Tag oznacza dokumentację, nie przyjęcie propozycji lub odbiór. Rekomendacje: wykrywanie nieprawidłowych miejsc w pierwszej dostawie, repo jako źródło prawdy; Q1/Q3, niezależność, miary i zakres safety-critical doprecyzowane bez rozstrzygania za U. Dalej karta pierwszej dostawy po zleceniu; pozostałe pytania przed zależną pracą według §13. Rejestr A-36/Z-124. Bez wiadomości do odrębnej sesji lub zmiany toru RKD.

**Bieżący wynik — A-35 zakończone, 2026-11-10:** [dwie mapy i wspólny słownik, §12 handoff](process-tool-handoff.md#12-wspólne-znaczenie-dwóch-map-boilerplateu). U zlecił doprecyzowanie węzłów/strzałek; 22 pojęcia, 36 relacji i 6 przykładów sprawdzone dokumentacyjnie, wyłącznie Mermaid bez obrazów. To model pojęciowy, nie przyjęcie architektury, reguł plików lub implementacji. Następna rekomendacja: karta pierwszej dostawy nowego boilerplate’u, korzystająca z tego słownika; wymaga zlecenia. Plan/rejestr: A-35/Z-122–123. A-34 zachowuje źródłowy dialog i kolejność; RKD pozostaje odrębnym torem.

**Aktualne przekazanie — A-34 zakończone, 2026-11-10:** najpierw zapisano [22 wiadomości verbatim](boilerplate-conversation-verbatim.md), następnie [kolejność prac w §11 handoff](process-tool-handoff.md#11-kolejność-prac-po-doprecyzowaniu-nowy-boilerplate). Doprecyzowanie U: nowy projekt/boilerplate, nie migracja obecnego repo. Rekomendowany następny rezultat to karta pierwszej dostawy; etapy 1–5 pozostają propozycją bez zlecenia wykonania. Pytania rozgrzewające i diagramy są pomocnicze, pełny silnik aktualności dowodów odłożony. Jedyny plan/rejestr: mapa §8.7–8.8, A-34/Z-120–121. Tor RKD poniżej pozostaje odrębny i bez zmiany mandatu.

**Dopowiedzenie o porządku repo — A-33, 2026-11-10:** [przekazanie §10](process-tool-handoff.md#10-uzupełnienie-miejsca-artefaktów-i-kontrola-przyrostu-plików) zawiera analizę obecnych kontroli i rekomendację polityki miejsc artefaktów. Analiza zakończona; nie wdrożono nowych reguł ani migracji. Ewentualny projekt polityki wymaga zlecenia; nie uruchamia go samo znalezienie tej propozycji. Rejestr: Z-119.

**Przekazanie kontekstu procesu/narzędzia — 2026-11-10, A-32 zakończone:** [plik dla nowego agenta](process-tool-handoff.md) opisuje cel, przebieg sesji i powroty do trzonu, wersje źródeł, kolejność czytania oraz materiały do pominięcia na starcie. To przekazanie do uporządkowania modelu i przygotowania rekomendacji, nie zlecenie implementacji lub przejęcia RKD. Jedyny plan/rejestr: mapa §8.7–8.8, A-32/Z-117–118. Proponowana pierwsza praca odbiorcy jest w §6 przekazania; wykonanie wymaga rzeczywistego polecenia Michała. Stan odrębnego toru produktu poniżej pozostaje zachowany.

Aktualizacja2026-11-10: **A-31 zakończone — pakiet zapisany w08eaa12, gotowy prompt z briefem i mapą czytania; nie wysłano zlecenia.** [Przekazanie wykonawcy](rkd-v0.3-handoff.md). Kontrakt v0.3 przygotowany, realizacja do zlecenia przez Michała. Wymiary gotowe pozostają takie same; operator chce zadawać odstęp1 i obliczać wieniec299. [Nowy kontrakt](rkd-geometry-contract-v0.3.md), [mandat i decyzja wykonawcza](../../project/decisions.md#zmiana-raportu-rkd-odstęp-jako-wejście--2026-11-09). Nie uruchamiać implementacji tylko na podstawie historycznego zlecenia v0.2.

- **Jedyny plan/rejestr laboratorium:** [mapa §8.7–8.8](coverage-map.md#87-zalecenia-i-punkt-wznowienia), A-28–31, Z-103–116. Następny krok: Michał może wkleić gotowy prompt wykonawcy RKD; po rzeczywistym zleceniu wykonawca aktualizuje własną kartę i realizuje v0.3. Przygotowanie pliku ani commit nie oznaczają dostarczenia polecenia; kod nadal przy v0.2.
- **Produkt i dowody:** [karta RKD](../../../rkd/doc/core/karta-pracy.md), [historyczny pakiet wykonania v0.2](../../../rkd/evidence/geometry-001/README.md), [odrębny przegląd](rkd-review/report.md). PASS techniczny v0.2:23+19 testów,5 mutacji i8 grup prób R. T12/G06 nadal otwarte; nie wymuszać odbioru starego kierunku obliczeń ani przenosić pass na nową wersję.
- **Źródła:** v0.2 na `16ec55e643b784c43407ec7ea0b854535b218734`, tag `baseline-03-kontrakt-pilota-rkd`, pozostaje bez zmian. v0.3 jest dokumentem zmian do tej podstawy; przygotowano schema2 i nowe kryteria, bez implementacji i odrębnej recenzji produktu.
- **Rozumienie konstrukcji:** [analiza §8–11](rkd-construction-reading.md#8-doprecyzowanie-rowków-i-montażu-po-nowych-obrazach-użytkownika). Operator potwierdził rowki i rachunek, potem wskazał preferencję zmiany kierunku obliczeń. Objaśnienia A-29 są pomocą przed późniejszą próbą czytelności; nie przedstawiać jej jako odczytu bez podpowiedzi. Pełna droga montażu względem okuć i dane produkcyjne pozostają niesprawdzone.
- **Ciągłość i odpowiedzialność:** wykonawca RKD `01a1798b-65ec-74c1-aaae-432ca88ce16d`; błąd wznowienia po kompakcji i jego rozliczenie Z-105–106. Prowadzący przygotowuje/przekazuje podstawę i obserwuje proces; stan implementacji prowadzi RKD. Odbiór należy do Michała.
- **Granice:** bez commita/pushu, produkcji i zmiany DEC. Nie nadpisywać starego CSV, logów ani przeglądu. Nowa realizacja ma własne dowody. Otwarte OQ przed zależnymi pracami, bez rozszerzenia pilota o pełną szafkę lub nowe przypadki.

## Zamiar i granice systemu — jedna strona

2026-11-08 · A-18 · synteza do dalszej specyfikacji. **Ustalenia użytkownika zachowują moc źródeł; propozycje poniżej nie są jeszcze zatwierdzonym zakresem implementacji.** Punkt powrotu sprzed opracowania: `baseline-02-przed-specyfikacja-systemu` → `6df1c90`.

**Po co — ustalone:** operator ma prowadzić pracę z agentami bez pamiętania wszystkich ustaleń, zależności i wyników. Ma widzieć wykonane i pozostałe prace, blokady, podstawy ocen oraz najbliższą decyzję; kolejna sesja ma móc wznowić pracę z utrzymywanych zapisów. Kierunek praktyczny: przyrostowe dostarczanie oprogramowania i przyszły pilot Kitchen, bez celu certyfikacyjnego. [D-81](../../project/decisions.md#d-81-minimalny-proces-do-sprawdzenia-w-kitchen-cadcam), [opis pracy](../KITCHEN-MINIMAL-PROCESS.md).

**Co projektujemy — synteza agenta:** system wspomagający prowadzenie procesu: utrzymuje stan pracy i powiązane podstawy, przyjmuje polecenia, sprawdza jawne warunki oraz pokazuje dalsze działania. Kitchen jest przyszłym projektem korzystającym ze wsparcia. Szablon, L1, model referencyjny, PY-01 i Flowable pozostają odrębnymi źródłami doświadczeń; ich suma nie jest gotowym systemem. [Mapa pojęć §2](../process-map/concepts-and-context.md#2-nasze-produkty-próby-i-narzędzia).

| Uczestnik | Odpowiedzialność w projektowanym systemie |
| --- | --- |
| **Operator — ustalone** | Określa zamiar; zatwierdza zmianę zakresu, przyjęcie ryzyka, odbiór przyrostu i wydanie. Milczenie nie zatwierdza niczego. |
| **Agent — ustalone** | Dobiera rozwiązania techniczne i wykonuje pracę w zatwierdzonym zakresie; utrzymuje zapisy, zgłasza brakujące decyzje, może recenzować w osobnym zadaniu. Nie odbiera za operatora. |
| **System — proponowana granica** | Przechowuje lub jednoznacznie wskazuje informacje, kontroluje uprawnione operacje i spójność wersji, wylicza blokady/gotowość oraz zachowuje historię decyzji i ich podstaw. |
| **Narzędzia wykonawcze — proponowana granica** | Dostarczają wyniki kontroli/kodu/Git przez określony interfejs. Sposób integracji nie został wybrany; zapis wyniku i samo wykonanie pozostają różnymi czynnościami. |

Podstawa delegowania: [D-78 / kontrakt](../process-simulator/collaboration.md#zamiar-i-delegowanie), [kontrakt odbioru §1 — ustalenia U1/U2](../process-map/acceptance-contract.md#1-mandat-i-granica). API oznacza tu granicę poleceń i odczytów, nie decyzję o HTTP, serwerze ani bazie.

**Zakres do opisania — rekomendacja, nie lista zleconych funkcji:** zlecenie i plan pracy → produkty/rewizje/powiązania → wyniki i oceny → decyzje → widok stanu i wznowienie. Dla każdej informacji trzeba wskazać źródło prawdy, właściciela, dozwolone zmiany i sposób odczytu. Mapa projektu i karta przyrostu mają przedstawiać te informacje, a nie tworzyć dodatkowe ręczne rejestry.

**Granice:** mechanika obiegu oraz formalne warunki są przedmiotem systemu; osąd treści pozostaje pracą operatora/agentów. Cały SDLC, automatyczne wykonywanie pracy przez agentów, uruchomienie produkcji CNC i kompletna obsługa wydań nie stają się zlecone przez ten opis. ISO jest źródłem doboru praktyk, nie gotowym schematem bazy ani programem. Flowable/Python i postać interfejsu pozostają wyborem do uzasadnienia potrzebami.

**Otwarte przed odpowiednim krokiem — nie blokują opisu zamiaru:**

| Sprawa | Podstawa / następny krok / właściciel |
| --- | --- |
| Pierwszy działający zakres: ćwiczenie czy obsługa rzeczywistej pracy? | Agent proponuje ograniczony przekrój i kryteria; operator wybiera przed implementacją. Obecne demo nie jest takim wyborem. |
| Gdzie leży wiążący stan? | Obecnie P-01 wskazuje repozytorium. Agent przygotuje podział informacji; operator rozstrzygnie ewentualną zmianę przed projektowaniem trwałego zapisu. |
| Różne kontrakty prototypów | Agent opisze wspólne oczekiwania dla zastosowania zmiany, ponowień i odbioru. Delegowanie już ustalone nie wymaga ponownej zgody; odmienność PY-01 nie zmienia kontraktu współpracy. Rzeczywistą zmianę ustalenia rozstrzyga operator przed połączeniem rozwiązań. [A-17](../process-map/flowable-trial/python-comparison.md#3-funkcje-które-można-rzeczywiście-wywołać). |
| Tożsamość, rozdział autora/recenzenta i integracje | Agent wskaże wymagane kontrole oraz granicę zaufania; operator rozstrzygnie otwarte ryzyka przed operacyjnymi zgodami i podłączeniem wykonawców. Rola tekstowa nie jest mechanizmem tożsamości. |

**Koniec tego kroku:** cel, odpowiedzialności, granice i niewiadome mają źródła oraz właścicieli; nie wybrano ukradkiem stosu ani nie przepisano planu drugiego repo. **Następna rekomendacja:** mały model informacji dla jednego przekroju, z ponownym użyciem istniejących definicji i jawnymi różnicami. Jedyny plan wykonania pozostaje w [mapie §8.7](coverage-map.md#87-zalecenia-i-punkt-wznowienia).

## Orientacja po F5 — 2026-11-07

Cel użytkownika pozostaje praktyczny: przewidywalnie dostarczać oprogramowanie z agentami, bez utrzymywania zależności i decyzji w pamięci operatora; docelowo sprawdzić to na Kitchen CAD/CAM. W tej sesji rozwijaliśmy środki do osiągnięcia tego celu, nie sam produkt Kitchen.

Droga: recenzja i dwie naprawy kontroli szablonu → lekcja L1/TextStats → mapy ról, produktów, śladu i granic kontroli → kontrakty API/przejść, wywiad vcs-lite i porównania metod → mapowanie istniejącego modelu i audyt wymagań/DoD → ograniczona próba Flowable F1–F5. Materiały objaśniające, propozycje i wyniki wykonania mają różną moc; samo ich istnienie nie wdraża procesu.

- **iso-template-agent:** szablon instrukcji, dokumentów i kontroli repozytorium; tutaj także laboratorium edukacyjne i Flowable w reference/.
- **iso-model-state:** osobny projekt modelowania zachowania/badań formalnych, analizowany i mapowany w tej sesji; F5 nie zmienia jego planu ani nie zamyka jego dowodów. Bieżącego stanu drugiego repo nie aktualizowano podczas tego podsumowania.
- **Kitchen CAD/CAM:** przyszły sprawdzian użyteczności procesu; w tej sesji nie wykonano jego pełnego przyrostu ani integracji z silnikiem.

Udowodniono technicznie wybrane zachowania oraz trwałe wznowienie jednej sprawy. Nie wykazano jeszcze, że operator prowadzi dzięki temu rzeczywisty projekt sprawniej i z mniejszym obciążeniem. Najbliższa praca pozostaje oceną konkretnego raportu, bez automatycznej rozbudowy modelu, API lub UI. Ta orientacja nie jest nowym planem; statusy pozostają w mapie §8.7.


## Widok orientacyjny po A-02 — 2026-10-30

To skrót drogi rozumowania i aktualnego problemu, nie dokładna oś czasu tworzenia plików ani nowy plan. Wiążąca kolejność nadal w PLAN/STAN modelu. Zasadnicza luka: znana lista operacji i poprawne wybrane przebiegi nie dowodzą zachowania wszystkich ich kombinacji w przyjętych granicach. Zamknięcie G5 usuwa sprzeczność kryteriów, ale nie zamyka tej luki.

```mermaid
flowchart TD
    A["Problem: utrata kontekstu i narastająca złożoność"] --> B["Lekcja L1 i diagramy: zrozumieć produkty, role i bramki"]
    B --> C["Model wykonywalny i E2: reguły oraz testy"]
    C --> D["E3.5: wspólna relacja 28 przejść i wybrane przebiegi"]
    D --> E["TERAZ: brakuje dowodów dla całych przebiegów w zadanych granicach"]
    D -. "audyt dokumentacji" .-> F["A-01 i A-02: doprecyzowane wymagania oraz rozliczenie G5"]
    F -. "jasne kryteria dowodu" .-> E
    E --> G["Najbliżej: dziedzina komend, granice i uzasadnienie redukcji"]
    G --> H["E3: bezpieczeństwo i możliwość kontynuacji; przegląd i odbiór"]
    H --> I["E4 i E5: odtworzenie historii, zastosowanie i ocena użyteczności"]
    classDef current fill:#fff0cc,stroke:#9b6500,color:#202020
    class E current
```

Proponowany kierunek, zgodny z aktualnym planem:

1. **Domknąć opis badania:** jakie polecenia i argumenty wolno generować, skąd zaczyna się badanie, co oznacza osiągnięcie granicy i które uproszczenia są poprawne. Rezultat: specyfikacja badania oceniona przez R przed kodem; limit badania nie może udawać odmowy procesu. Nie powiększać rodziny S10 bez wykazanej luki.
2. **Wykonać pozostałe dowody E3:** badać przyjęte właściwości właściwymi metodami w tych granicach, wykryć wymagane mutanty, zapisać ograniczenia i poddać wynik niezależnemu przeglądowi. Rezultat: rozliczone kryteria E3 i konkretna podstawa odbioru U; jeden udany przebieg nie zastępuje tego dowodu.
3. **Wrócić do zastosowania według E4/E5:** odtworzyć historię projektu, następnie sprawdzić wsparcie pracy operatora i wznowienie przez agenta. Rezultat: dowód, że proces pomaga wskazać stan, blokady i następną decyzję. Nie rozpoczynamy nowego API ani pilota Kitchen bez rozpoznania jego modułów i właściwego zlecenia.

Ograniczona kontrola S10 jest już opisana w bieżącym raporcie modelu, lecz nie dowodzi całego P1/P2/P6 ani AC03. To odczyt cudzej dostawy, nie nowe uruchomienie. D-91 prosi o przedstawienie kierunku; nie zleca tu wykonania kroków 1–3. A-03 pozostaje propozycją w jedynym planie §8.7.

## Cel i efekt dla operatora

Operator ma móc ustalić z utrzymywanego stanu: **co wykonano, na jakiej podstawie, co jest nieaktualne, co blokuje następny krok i jaka decyzja należy do niego**. Agent ma podejmować pracę z tych zapisów, a narzędzie odmawiać działań naruszających jawne reguły.

Wynikiem całej pracy ma być sprawdzony, wykonywalny model uzgodnionego zakresu procesu wraz z czytelnymi widokami i dowodami jego ograniczeń. „Kompletny” oznacza rozliczenie wszystkich elementów i zachowań w zatwierdzonej granicy. Nie oznacza odtworzenia każdej interpretacji ISO ani wszystkich sytuacji rzeczywistego projektu.

## Co już istnieje — stan odczytu 2026-10-29

| Materiał | Fakty istotne dla tej pracy | Ograniczenie |
| --- | --- | --- |
| [Model procesu](../../../iso-model-state/model/process.yaml) i [plan](../../../iso-model-state/PLAN.md) | Model v0.7, wykonawca Python, scenariusze WIT1–WIT5 i własny DoD | Nie należy rozpoczynać konkurencyjnego silnika |
| [Stan badań i decyzje](../../../iso-model-state/docs/STAN.md) | Badania TLC wybranych fragmentów, dalszy zakres formalizacji otwarty; próba vcs-lite zamknięta z ograniczeniami przez DEC-PRO-016 | W tej pracy odczytano zapisy, nie powtórzono testów; zamknięcie próby nie oznacza spełnienia całego DoD |
| [Model encji](../process-map/static-model.md), [przejście W02](../process-map/worked-transition.md), [kontrakt odbioru](../process-map/acceptance-contract.md) | Materiał do porównania pojęć, przejść i granicy decyzji | Propozycje i przykłady; nie cały wdrożony proces ani jeden wspólny schemat |
| [Lekcja L1](../process-simulator/README.md) | Działająca edukacyjna ilustracja powstawania przyrostu | Nie zastępuje WIT3/WIT5 wykonawcy `iso-model-state` ani rzeczywistych dowodów projektu |

Pierwszy odczyt roboczych plików `iso-model-state` wykonano przy HEAD `0bf7addff2242e2dea2c12515c18b397dc6aa2e1`; repozytorium miało niezapisane zmiany, m.in. w planie i stanie. Końcowy odczyt planu uwzględnił DEC-PRO-016 i powrót do E3. To nie jest analiza wyłącznie wskazanego commita ani zamrożona kopia wszystkich źródeł. Skrót SHA-256 odczytanego `model/process.yaml`: `2d329822e239555c1642d0a5a20aae0eb28fee17a6f2ff13968e48d7f428fc07`. Przed realizacją trzeba ponownie ustalić wersję wejścia.

## Zakres proponowanego rezultatu

1. **Granica i pojęcia:** aktorzy i uprawnienia; przyrost i wydanie; plan; wymaganie; produkt pracy i jego rewizja; zależność; wykonanie; wynik kontroli; pytanie; decyzja. Mapowanie na istniejące typy modelu, bez automatycznego dodawania encji dla każdego pojęcia.
2. **Zachowanie:** dozwolone operacje, warunki, efekty i odmowy; iteracja, poprawka, zmiana oraz wznowienie. Cykl produktu pracy, cykl wykonania i cykl decyzji nie są jednym statusem.
3. **Reguły przekrojowe:** ślad w obu kierunkach, wpływ zmiany, aktualność dowodów, zachowanie historycznych odbiorów, brak zgody i konflikty kontekstu.
4. **Wykonanie i sprawdzenie:** obecny wykonawca, testy, ograniczone badanie przestrzeni stanów oraz odtworzenie rzeczywistych zdarzeń. Powiązanie z rzeczywistymi dowodami tylko w wybranym, uzgodnionym przekroju.
5. **Widoki i obsługa:** statyczne encje, przejścia oraz przebieg konkretnej instancji z blokadami, decyzjami i powiązaniami. Widok nie staje się drugim ręcznie utrzymywanym stanem.

Poza zakresem: certyfikacja, automatyczny osąd poprawności reguł domenowych, automatyczny odbiór, metryki wydajności/czasu pracy i predykcje harmonogramu, nowy uniwersalny system workflow, domyślne wdrożenie API, sterowanie CNC i produkcja. Zabezpieczenia przed celowym fałszowaniem wymagają osobnego modelu zagrożeń; nie uznajemy ich za zbędne ani wykonane przez etykietę autora.

## Dlaczego obecne mechanizmy nie wystarczają

| Potrzeba lub ryzyko | Minimalny mechanizm uzupełniający | Dowód działania | Koszt utrzymania | Decyzja operatora |
| --- | --- | --- | --- | --- |
| Diagramy, kontrakt odbioru i model używają częściowo innych granic; osobne zielone kontrole nie rozstrzygają różnicy | Mapa pojęć i zachowań do istniejącego modelu, źródła i testu | Każda różnica ma rozstrzygnięcie albo jawne wyłączenie | Aktualizacja przy zmianie zakresu/reguły | Zatwierdzenie granicy i zmian znaczenia |
| Przykładowe ścieżki nie badają wszystkich interakcji | Uzupełnić istniejące badania własności i kontrprzykładów w określonych granicach | Raport narzędzia, granice, wykryte mutacje, rozliczone przykłady | Utrzymanie własności i małych konfiguracji | Zgoda na zmianę zakresu badania, jeśli potrzebna |
| `tests_ok` i `checks_ok` są w modelu założeniami, a nie dowodami uruchomienia | Jawnie oznaczyć abstrakcję; dla wybranego rzeczywistego przebiegu powiązać wynik z badaną wersją i wykonaniem | Zmiana wejścia unieważnia gotowość; deklaracja bez dowodu nie wystarcza w tym przebiegu | Powiązanie dowodów przy kontroli lub zmianie | Wybór operacyjnego zakresu; bez narzucania manifestów wejść |
| Autor może powtórzyć błąd we własnych testach | Recenzja kontrprzykładów i osobne odtworzenie dowodów według karty | Własne przypadki recenzenta i rozliczone ustalenia | Dwie recenzje na granicach etapu, nie każda czynność | Rozstrzygnięcie sporu o zakres lub ryzyko |
| Model może być spójny, lecz nie pomagać w codziennej pracy | Próba operatora i wznowienie przez nową sesję na istniejących zapisach | Poprawnie ustalony stan, blokady i następny krok | Jedna reprezentatywna próba; zapis konkretnych problemów | Odbiór użyteczności |

## Kolejność całej pracy i punkty zakończenia

To propozycja uporządkowania istniejących prac, nie polecenie przestawienia planu w drugim repozytorium.

| Krok | Rezultat | Warunek zakończenia | Relacja do istniejącego planu |
| --- | --- | --- | --- |
| 1. Uzgodnić granicę i mapę luk | Zestaw: element/operacja/własność → źródło → realizacja → brak/wyłączenie; porównanie kryteriów | Operator rozstrzyga zmiany zakresu; brak ukrytych sprzeczności kryteriów | Uznaje zakończone E1/E2, uwzględnia N1–N3 i wyniki zamkniętej próby vcs-lite |
| 2. Domknąć zachowanie w tej granicy | Uzupełniony model, kontrakty, testy i wyniki badań; widoki z tych samych danych | Każda luka w zakresie ma realizację i dowód; recenzja rozliczona | Kontynuacja odpowiednich prac E3, bez restartowania E1/E2 |
| 3. Sprawdzić użyteczność i gotowość operacyjną | Odtworzenie historii, próba wznowienia, wybrany przekrój rzeczywistych dowodów i pakiet odbioru | Spełnione uzgodnione kryteria oraz osobny odbiór operatora | Wykorzystuje wyniki prób i E4/E5; API nadal wymaga wykazanej potrzeby |

Technicznie: model YAML i wykonawca Python pozostają punktem wyjścia; TLA+/TLC służy badaniu wybranych własności, a nie wykonaniu decyzji człowieka. ER i diagramy stanów opisują strukturę oraz zachowanie. Scenariusze pokazują konkretne ścieżki. Nie wybieramy teraz nowych frameworków, bazy ani protokołu API. Szczegóły: [karta](work-card.md), [DoD](acceptance.md).

## Źródła i ich moc

- **Zlecenie użytkownika / D-83:** przygotowanie dokumentów; D-78 określa współpracę, D-81 zachowuje kierunek Kitchen. [Rejestr](../../project/decisions.md).
- **Wiążące ustalenia drugiego projektu:** [karta celu](../../../iso-model-state/docs/KARTA-CELU-I-ZAKRESU.md), [plan i DoD](../../../iso-model-state/PLAN.md), model, własności, interpretacje i decyzje według [katalogu](../../../iso-model-state/docs/KATALOG.md). Niniejszy brief ich nie nadpisuje.
- **Źródło normatywne do interpretacji:** ISO/IEC 29110, lokalne rozdziały 6 (PM), 7 (SI), 9 (produkty pracy); konwencje diagramów w rozdziale 4 §4.2. [Rozdziały](../../../iso-29110-5-1/chapters). Przeniesienie do reguł programu jest decyzją interpretacyjną z uzasadnieniem, a nie dowolnym dopisaniem wymogu normy.
- **Materiały pomocnicze:** [porównanie kontraktów](../process-map/api-contract-comparison.md) i [próba karty zmiany](../process-map/change-card-check.md). Historyczne analizy nie potwierdzają bieżącego stanu innego repozytorium.

## Sprawy do rozstrzygnięcia w odpowiednim momencie

| Sprawa | Właściciel i następny krok | Kiedy potrzebna |
| --- | --- | --- |
| Dokładna granica kompletności oraz zgodność tego DoD z już przyjętym | Agent przygotowuje mapowanie i jedną rekomendację do decyzji operatora | Przed zmianą zakresu implementacji |
| Starsze kryteria prób a wyłączenie pomiaru czasu/wydajności w tej rozmowie | Agent wskazuje różnicę; operator rozstrzyga zmianę, jeśli dotyczy przyjętych kryteriów | Przy uzgodnieniu kryteriów kolejnej próby, bez cichej zmiany poprzednich |
| Zakres rzeczywistych dowodów i sposób przypisania decyzji | Agent wykorzystuje istniejącą próbę vcs-lite, identyfikuje brak do pokrycia | Przed wyborem adaptera lub nowej próby; model symbolicznego aktora nie jest uwierzytelnieniem |
| Funkcja Kitchen, środowisko, dane, skutki dla bezpieczeństwa i integracja CNC | Agent rozpoznaje moduły; operator podejmuje potrzebne decyzje | Przed wyborem przyrostu Kitchen; kwestie produkcji przed rzeczywistą produkcją |

## Dziennik decyzji agenta i punkt wznowienia

- **A1, 2026-10-29:** pakiet zapisuję w `reference/process-modeling/`, z odnośnikami z istniejącej mapy i punktu wznowienia. Powód: to propozycja pracy nad modelem, nie aktywacja nowych reguł szablonu.
- **A2, 2026-10-29:** zachowuję obecny model i jego wykonawcę jako bazę i mapuję nowe kryteria do istniejącego DoD. Powód: uniknięcie konkurencyjnej implementacji procesu i ponawiania wykonanej pracy.

**Stan:** trzy dokumenty przygotowane; realizacja całego przedsięwzięcia nie jest tym samym co wykonanie tego zlecenia. Kryteria są propozycją, a nie potwierdzeniem spełnienia.

**Sprawdzenie dokumentacji, 2026-10-29:** `make check` — kod 0, 249 elementów, 0 błędów; ostrzeżenia W1 dla MIG-01/MIG-02 oraz W2 dla D-83 bez powiązanego commita. Osobno sprawdzono istnienie 88 lokalnych odnośników i domknięcie bloków kodu w trzech nowych dokumentach, indeksie mapy i rejestrze postępu: 0 błędów. `git diff --check` bez błędów. Kontrola odnośników sprawdza pliki, nie kotwice ani prawdziwość treści. Nie uruchamiano testów niezmienionego kodu, TLC ani symulatora. Nie wykonano recenzji przez subagenta, commita lub zmian w drugim repozytorium.

**Aktualizacja po poleceniu „commit(y), a następnie Dalej”, 2026-10-29:** pakiet zapisany w `d6f932d`. Wykonano [mapowanie kryteriów i luk](coverage-map.md), odtworzono pięć WIT i trzy próby diagnostyczne na kopii. Wyniki i ich ograniczenia są w mapie; nie ponawiano całego E2/E3. To wykonanie analizy, nie odbiór AC ani zmiana reguł drugiego repozytorium.

**Kontynuacja D-84:** zapisano przed wykonaniem [plan i kryteria cyklu wydań](release-cycle-plan.md), następnie opracowano [kontrakt W01–W07](release-cycle.md), wykonano próby i osobną recenzję. [Raport](release-cycle-report.md): RC-01–07 spełnione technicznie, 36/36 oczekiwań odtworzonych przez R i sześć dodatkowych przebiegów R. Model v0.7 bez zmian; cały E3 nadal otwarty.

**Wykonanie D-86, 2026-10-30:** [audyt wymagań i kryteriów](coverage-map.md#8-audyt-wymagań-i-kryteriów-2026-10-30) zapisany. D-87 porządkuje dalszą pamięć pracy; bieżący punkt wznowienia jest na początku tego briefu, a plan i rejestr wykonania tylko w mapie §8.7–8.8.
