# Recenzja modelu informacji pierwszej dostawy

2026-11-10 · A-42 · recenzent modelu informacyjnego SDLC, wymagań i granic automatyzacji.

**Wniosek:** tabela jest użyteczną bazą etapu 2, ale nie należy jeszcze traktować jej jako spójnej podstawy kontraktu kontroli. Przed utrwaleniem reguł etapu 3 poprawić znaczenie przyjęcia decyzji, rozdział osi klasyfikacji oraz źródło wyniku kontroli. Nie potrzeba więcej typów, kolejnej normy, nowego silnika stanów ani nowych diagramów.

## 1. Przedmiot i metoda

- Badany [model](boilerplate-information-model.md): 101 wierszy, SHA-256 `a03a7830051e53fcbf5ba928a293b19bdede4d272e0d0ba90a4e3d90a76eac73`. Nieśledzony plik; HEAD `e953ff1` nie zawiera tej wersji. Zachowano bajtowo [migawkę v1](evidence/boilerplate-information-model-v1.md), aby kolejna edycja nie zniszczyła podstawy recenzji. To materiał historyczny, nie drugie źródło aktywnego modelu. Względne linki migawki zachowują pierwotny kontekst pliku.
- Przyjęta karta v2: SHA-256 `24cf42338ccefb0cd73fe4ea69e1e4acda872404af0ba304074ad7bc208e00e0`; zapis przyjęcia w [rejestrze](../../project/decisions.md#decyzja-przyjęcia-karty-pierwszej-dostawy-boilerplateu--2026-11-10). Nie zmieniano karty ani decyzji.
- Porównanie: [handoff §11–13](process-tool-handoff.md), zwłaszcza §12.2/12.6; [recenzja karty A-38/A-40](boilerplate-first-delivery-review.md), [kontrakt współpracy](../process-simulator/collaboration.md), A-19 w [modelu statycznym §4](../process-map/static-model.md). Odczytano też zmiany planu, rejestru decyzji i briefu oraz rzeczywisty parser ID.
- Metoda: sprawdzenie znaczenia i rozłączności pojęć, źródeł i trwałości, przejście kontrprzykładów, analiza wpływu na przyjęty zakres. Nie jest to nowy audyt ISO ani formalne dowodzenie modelu.
- Recenzent uczestniczył we wcześniejszym projektowaniu handoff i recenzji karty. Odrębna recenzja pracy innego agenta nie oznacza niezależności poznawczej. Powiązanie cytatu decyzji z osobną rozmową autora nie było uwierzytelniane; odczytano dostarczony zapis i hash podstawy.

## 2. Najważniejsze ustalenia

P1 — poprawić przed użyciem reguły w kontrakcie. P2 — doprecyzować model lub zakres przed jego utrwaleniem. Kategorie odnoszą się do dokumentu/propozycji, nie do nieistniejącej implementacji nowego boilerplate’u.

| ID / kategoria / priorytet | Dowód i problem | Skutek / przykład | Minimalne rozwiązanie i warunek zamknięcia |
| --- | --- | --- | --- |
| **M1 — potwierdzony defekt, P1** | §1.4, wiersz 17: obowiązywanie wynika z „rozstrzygniętej decyzji operatora”. Wiersz 27 nazywa `open` pytanie zapisem faktu decyzji; nie rozróżnia wyniku rozstrzygnięcia. | „Nie przyjmuję P1” jest rozstrzygniętą decyzją o rewizji P1, lecz nie czyni jej obowiązującą. Stara zgoda także nie określa samodzielnie, czy obowiązuje po późniejszym zastąpieniu. | Oddzielić sprawę oczekującą na decyzję od rzeczywistego rozstrzygnięcia (mogą być w jednym wpisie/pliku). Wymagać rodzaju i treści rozstrzygnięcia oraz zakresu/podstawy. „Przyjęte” wynika z decyzji przyjmującej, nie dowolnej resolved; aktualne obowiązywanie odróżnić od historycznego przyjęcia. Przejść odmowę P1, przyjęcie P1 i jego późniejsze zastąpienie. Wyraźnie zaznaczyć: odczyt/wyprowadzenie semantyczne przez operatora lub agenta, nie zlecenie automatycznego silnika zgód. |
| **M2 — propozycja do zmiany, P1** | Wiersz 36: wynik walidacji to „widok”; wiersz 39: meldunek poza repo. §6, wiersz 95 rekomenduje brak trwałego zapisu wyniku i ocenę z rozmowy. Jednocześnie §4, wiersz 66 mówi, że stary wynik pozostaje faktem. | Po zamknięciu sesji nowy agent nie ustali z repo, czy kontrola była uruchomiona, jaka polityka była podstawą i jaki wynik faktycznie zgłoszono. Ponowne uruchomienie na zmienionym drzewie daje nową obserwację, nie odtwarza starej. To osłabia główny cel pamięci repo i przeczy traktowaniu meldunku jako samej prezentacji źródeł. | Rekomenduję minimalny trwały zapis w już przewidzianych zapisach wykonania: polecenie/zakres, używana podstawa i wersja narzędzia, wynik, ograniczenia lub fakt niewykonania. Meldunek pokazuje ten zapis. Wynik walidatora jest szczególnym wynikiem wykonania; jego formatowana prezentacja jest widokiem. Walidator może nadal tylko czytać i wypisywać wynik; zachowanie go jest czynnością wykonawcy. Bez pełnego archiwum logów, manifestów, automatycznej aktualności P3 i uwierzytelnienia. To rekomendacja do projektu kontraktu; jeśli autor uzna ją za zmianę przyjętej granicy, ma przedłożyć minimalne rozstrzygnięcie, nie wprowadzać go ukradkiem. Sprawdzenie: nowa sesja odczytuje ostatnią kontrolę i jej granice bez historii czatu. |
| **M3 — potwierdzony defekt, P2** | §1.3 określa jedną z pięciu „klas mocy”: ustalenie, propozycja, zapis faktu, produkt pracy, widok. §2 dodaje też „propozycja/plan” i „narzędzie w wersji”, nie należące do tego zbioru. | Przyjęte wymaganie jest jednocześnie produktem pracy i ustaleniem; raport może zawierać fakt wykonania i prezentację. Klasy nie są rozłączne i mieszają rolę informacji, cykl życia oraz moc obowiązywania. Słownik §12.6 celowo te osie rozdziela. | Zastąpić wspólny enum prostymi, odrębnymi kolumnami: rodzaj/rola informacji, stan właściwy dla danego rodzaju, źródło i zakres obowiązywania (gdy dotyczy). Nie wszystkie informacje mają status „przyjęte”. Wskazać, które wiersze są specjalizacją lub widokiem tej samej informacji: np. wynik walidacji względem wyniku sprawdzenia, a dokument wymagania względem WP. 15 wierszy nie oznacza 15 oddzielnych encji, plików lub rejestrów. Sprawdzenie na wymaganiu, wyniku kontroli i raporcie: bez przymusowej klasyfikacji do jednej sprzecznej kategorii. |
| **M4 — brak rozstrzygnięcia, P2** | §5, wiersz 75 trafnie zauważa niejasność „widoku stanu” w przyjętej karcie, ale następnie §6 nakazuje potraktować go jako wyłączenie w etapie 3. | Zauważona niejednoznaczność nie jest zgodą na usunięcie części przyjętej podstawy. Kontrakt niższego poziomu nie powinien po cichu rozstrzygać zakresu. Sam termin „widok” nie wymaga osobnego generatora ani GUI. | Przygotować krótką interpretację z wpływem na Z1–Z5/S1–S4: rekomendacja to tekstowy wynik walidatora i istniejący punkt wznowienia, bez osobnego generatora mapy projektu. Oznaczyć ją jako propozycję objaśnienia. Jeżeli zmienia znaczenie przyjętej karty, potrzebna decyzja Michała przed zastosowaniem; jeśli tylko doprecyzowuje, wskazać konkretną podstawę. Nie edytować przypiętej karty bez zachowania przyjętej rewizji i rozliczenia zmiany. |

M2 nie wynika z wymagania archiwizowania każdego wywołania narzędzia. Dotyczy minimalnego zapisu kontroli, na którą powołuje się zakończenie pracy, i jawnego braku kontroli. Samo powtórzenie tekstu rozmowy nie może stać się drugim ręcznym źródłem wyniku.

## 3. Co jest trafne i gdzie nie rozszerzać pracy

- Reużycie słownika, tabela cel/zakres/źródło/właściciel/relacje oraz oddzielenie formatu plików od modelu logicznego są właściwe.
- Relacje źródłowe po stronie zależnej i wyliczanie odwrotnych odsyłaczy ograniczają rozjazdy; nie wymagają osobnej bazy grafowej.
- P0/P1 dobrze ilustruje granicę zastosowania wyniku. Nie jest to jeszcze wdrożenie mechanizmu B1/B2 ani P3 i autor to zaznacza.
- Rejestr może łączyć zlecenia, pytania i decyzje. Potrzebują różnych znaczeń, niekoniecznie różnych plików.
- Brak ERD nie jest usterką. Nie zalecam nowych diagramów, rozszerzania liczby typów ani nowego schematu ID, dopóki istniejące przykłady nie wykażą potrzeby.
- „Nie znalazłem dwóch źródeł” to wynik sprawdzenia tabeli, nie dowód kompletności i spójności modelu. Wynik kontroli ma obecnie raczej lukę trwałego źródła niż dwa źródła. Propozycję z §6 trzeba ocenić niezależnie od liczby wierszy.

**Do rozstrzygnięcia w istniejącym kroku modelowania, bez nowej maszyny stanów:** zlecenie jest historycznym zdarzeniem/upoważnieniem, a jego bieżący stan jest informacją o zastosowaniu. Wiersz 26 nie wskazuje, kto i na jakiej podstawie nadaje `completed`. Oddzielić zakończenie pracy przez agenta od odbioru operatora oraz zachować treść wcześniejszego zlecenia przy zastąpieniu. Otwarte pytanie powinno wskazywać, czego dotyczy/blokuje, a nie być rzekomo wykonaną decyzją. Konkretna składnia pozostaje etapowi 3.

Nie wymagamy mechanicznego rozpoznawania prawdziwości zgód. Rekord cytatu lub pole decyzji nadal nie stanowi uwierzytelnienia. Reguła wyprowadzania statusu to znaczenie informacji; jej automatyzacja nie została zlecona przez przyjęcie karty.

## 4. Sprawdzenie twierdzenia o D-100

**Rzeczywiście uruchomiono** istniejący `Model` i parser Markdown na tymczasowej próbce, bez zmiany repozytorium lub reguł:

```text
ids_in('D-10')  => ['D-10']
ids_in('D-99')  => ['D-99']
ids_in('D-100') => []
nagłówki próbki D-10 i D-100 => sparsowano tylko ['D-10']
```

Podstawa: `template/process/tools/id.toml` wiersz 94 (`D-\d{2}`), `model.py` wiersze 179–182 (fullmatch) i 273–275 (granice dopasowania). **D-100 nie jest obsługiwane, ale nie zostaje rozpoznane jako D-10.** Teza o kolizji z meldunku jest nieprawdziwa dla sprawdzonych ścieżek parsera/skanera. Zapis decyzji prozą zachowuje treść, ale nie jest elementem D obsługiwanym przez obecny model śladu; nie należy sugerować, że zielona kontrola obejmuje ten zapis tak jak rekord D-nn.

Nie naprawiamy parsera w tym zadaniu. Doprecyzować wyjaśnienie autora i zachować jawne ograniczenie kontroli. Decyzji nie usuwać i nie przenumerowywać. Do odtworzenia można użyć `python3 -B`, zaimportować `Model, _markdown` z `template/process/tools/model.py`, przekazać opisane trzy ciągi i plik próbki z dwoma nagłówkami. Sama próbka nie jest wymagana do pracy po restarcie: jej pełna zawartość to `### D-10 Existing`, `- status: resolved`, pusty wiersz, `### D-100 New`, `- status: resolved`.

## 5. Zalecana kolejność i instrukcja dla autora

1. Poprawić model w tym samym pliku i rozliczyć M1–M4, zachowując wcześniejszą wersję jako podstawę recenzji. Wynik: osie rozdzielone, odmowa nie nadaje przyjęcia, fakty wykonania mają miejsce, otwarta interpretacja widoku nie udaje wyłączenia.
2. Na skorygowanym modelu przygotować **projekt** kontraktu etapu 3: miejsca i reguły, wejścia/wyjścia, mała tabela przypadków, jawne wyjątki i odłożone wcześniej kombinacje. Autor nie wybiera sam zmian przyjętego zakresu; potrzebne rozstrzygnięcia zbiera w jednym krótkim wniosku.
3. Przed kodem odczytać kontrakt i rozliczyć uwagi/rozstrzygnięcia; implementacja TDD pozostaje osobnym zleceniem. Bez automatycznego importu całego obecnego szablonu, parsera D, Flowable lub nowej architektury zgód.

Właściciel korekty i projektu: autor modelu. Właściciel zmiany przyjętego zakresu: Michał. Zlecenie obecnej recenzji nie upoważnia recenzenta do zmiany modelu autora, karty, decyzji, implementacji lub commita. Gotowe polecenie dla autora zostanie podane na końcu odpowiedzi użytkownikowi; nie wysyłano go do odrębnej sesji.

## 6. Kontrole i ograniczenia

Przejścia odmowa/przyjęcie/zastąpienie i wznowienie bez rozmowy są analizą dokumentacyjną, nie testem zaimplementowanego boilerplate’u. Wykonano opisany test istniejącego parsera; `make check`: 265 elementów, 0 błędów, 2 wcześniejsze W1 (MIG-01/02); `git diff --check` bez błędów; 7/7 ścieżek lokalnych raportu istnieje. Hashe modelu autora, migawki oraz przyjętej karty zgodne. Wyniki zapisano w Z-130. Ograniczenie niezależności z §1 pozostaje aktualne.
