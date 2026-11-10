# A-12 — rozpoznanie RKD i pytania do opiekuna kontekstu

2026-11-08. Status: rozpoznanie zakończone; odpowiedzi rozliczono w §6. Zakres z §7 przyjęty przez U; kontrakt A-26 opracowany. Późniejszą D1 zlecono implementację według pakietu §8; stan przekazania w §8.5. Plan i rejestr: [coverage-map.md §8.7–8.8](coverage-map.md#87-zalecenia-i-punkt-wznowienia). To materiał analityczny szablonu, nie nowe wymagania RKD.

Mandat: U „d1: tak. Zobacz jak to rozumiesz i jak masz pytania do agenta ktory zna dobrze kontekst i historie to napisz pytania”, ze wskazaniem `rkd/src/rkd/core/README.md`. Rozpoznanie tylko do odczytu. Nie zlecono implementacji, zmiany zakresu RKD, wysyłania pytań ani commita.

## 1. Jak rozumiem obecną pracę

**[M] RKD jest produktem dla jednoosobowej firmy stolarskiej.** Jego wymagania obejmują drogę od wizyty i ceny do przygotowania produkcji. Obecny przyrost obejmuje rdzeń obliczeń i generator plików, na sprawdzonych danych wejściowych, bez budowy GUI. Źródło: [wymagania §3.1 i §5.2, DEC-29/45/49](../../../rkd/RKD-wymagania.md).

**[M] Wskazany core jest szkieletem odpowiedzialności, nie działającym kalkulatorem.** Wszystkie 11 plików Python w `src/` zawiera wyłącznie docstringi; `tests/core/` zawiera opis przyszłych testów. Nie istnieje tu jeszcze publiczny kontrakt danych ani funkcja obliczająca wynik. Źródła: [README core](../../../rkd/src/rkd/core/README.md), [opis testów](../../../rkd/tests/core/README.md); kontrola AST opisana w §5.

**[I/P] Naszym zadaniem jest dobrać wsparcie procesu do tej istniejącej pracy.** Nie zakładać kolejnego projektu, przepisywania wymagań ani podłączenia Flowable. Kandydatem pozostaje już wybrany w RKD przypadek 001; trzeba najpierw ustalić jego aktualny kontrakt i wiarygodne podstawy sprawdzenia.

| Obszar | Rzeczywisty stan / powiązania | Konsekwencja |
| --- | --- | --- |
| S1 compositor, S2 konfigurator wizyty | Opisane w wymaganiach §3.1; w odczytanym `src/rkd/` nie ma ich implementacji | Istnienia aktywnego kodu w innym miejscu nie wykluczam; nie są potrzebne do pierwszego przyrostu według DEC-49 |
| S3 model, konstrukcja, formatki/obróbki, walidacja, kalkulacja | Pięć modułów z opisami; podział wewnętrzny oznaczony [P] | Nie ma jeszcze obliczeń ani danych, które można uruchomić i odebrać |
| S4 zapis wyników | `adapters/production/` to opis przyszłego eksportu CSV/DXF/list | Generator ma zapisywać wynik S3, a nie ponownie liczyć geometrię (DEC-45) |
| Odczyt i koordynacja | `adapters/inputs/`, `application/` — szkielety | Proponowany przebieg: plik → dane → S3 → wynik → S4. Format wejścia otwarty w OQ-16; YAML compositora nie jest automatycznie tym formatem |
| Zależności i uruchomienie | README proponuje zależności skierowane do core; udostępnia wyłącznie polecenie importu. Nie znaleziono pyproject ani lockfile w przeszukanym RKD | Układ katalogów nie egzekwuje jeszcze granic importów. Polecenie importu nie jest uruchomieniem funkcji produktu |
| Sprawdzenia | Testy reguł produkcyjnych zapowiedziane; osobno istnieją testy ochrony plików i próby zachowania agenta w `tools/` | Testów procesu nie wolno przedstawiać jako dowodów poprawnej geometrii |

Źródła odpowiedzialności: wymagania §3.1, [karta pracy](../../../rkd/doc/core/karta-pracy.md), README core. Hierarchia źródeł: [AGENTS §1](../../../rkd/AGENTS.md). [Mapa dawnych repozytoriów](../../../rkd/zrodla.md) i README określają wcześniejsze próby jako archiwum; nie rozpoczynam tam pracy.

## 2. Co wymaga uzgodnienia przed wyborem zakresu

| Ustalenie i dowód | Granica wiedzy / wpływ |
| --- | --- |
| **[M] Przypadek 001 już wybrano:** górna szafka 600 × 1000 × 320 mm, dwoje drzwi i dwie półki; DEC-54–63 określają część konstrukcji. [KUCHNIA-TESTOWA, ostatnie H8](../../../rkd/KUCHNIA-TESTOWA.md) nadal wymienia otwarte okucia, obróbki, obrzeża i wzorce | Nie wybieramy nowej szafki. Zatwierdzona geometria nie oznacza kompletnego profilu ani gotowych testów |
| **[M] Są późniejsze zapisy poza RKD:** [parametry §0c.4/0d](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/przypadek-001-parametry.md) i [rejestr „Rozstrzygnięte”](../../../cabinetry-wisdom/references/cases/001-upper-600x1000x320/rkd-rejestr-pytan.md) raportują przyjęcie półek 562 × 278, następnie ich odłożenie | Odczyt zapisanej relacji, nie własna rekonstrukcja rozmowy. Nie przenoszę tych odpowiedzi do DEC ani nie uznaję odłożenia za usunięcie półek z produktu. Potrzebne wyjaśnienie ich mocy i zakresu |
| **[M] Zapisano różnice między podstawami:** parametry §0b–0e opisują wieniec 300 w Blum wobec gotowego 299 w DEC-60, różne półki/fronty oraz próbę netto/brutto ze zmienionymi jednocześnie wymiarami korpusu | Nie sprawdzałem DWG/PDF ani zrzutów. Nie potwierdzam zachowania narzędzi. Taka próba nie izoluje wpływu samego przełącznika netto/brutto; interpretacja wymaga potwierdzenia. D10/D13/D14 są w kolejce propozycji, nie odbiorem wzorca |
| **[M] Materiał zawiera różne momenty historii:** początek parametrów mówi „Z Rozpis.pl nie ma jeszcze żadnych danych”, §0e zawiera późniejsze dane; tabela §7 zachowuje stare stany, rejestr pytań ma późniejsze rozstrzygnięcia | Nagłówek ani pierwszy znaleziony status nie wystarcza do ustalenia aktualnego kontekstu. Opiekun historii powinien wskazać aktualny zapis; nie poprawiam go w tym zadaniu |
| **[M] OQ-09/16/17/18 w RKD są otwarte:** obrzeża, profil/wejście, dane kosztowe, protokół porównania. DEC-37 rozdziela wzorzec cięć/obrzeży Rozpis.pl i wierceń Blum, wymaga zgodnych ustawień i wyjaśnienia sprzeczności | Nie można wykonać pełnego przyrostu przez przyjęcie domyślnych parametrów ani tolerancji większej niż 0,01 mm. Koszty nie blokują samego rozpoznania geometrii; blokują zależną kalkulację. Kwestie rzeczywistej produkcji pozostają poza tą próbą |

**Wpływ na naszą roadmapę [I]:** potrzebujemy najpierw zsynchronizowanego rozumienia istniejących ustaleń, nie nowego silnika procesu. To przykład problemu utraty kontekstu, który chcemy rozwiązać: zapis decyzji istnieje, ale jego relacja do wiążących wymagań nie jest jasna. Nie wprowadzam nowego rejestru decyzji RKD; poniższe pytania mają wskazać właściwe istniejące zapisy.

## 3. Pytania gotowe do przekazania agentowi znającemu historię

**Cel:** uzgodnić podstawę jednego małego przyrostu RKD, na którym sprawdzimy pracę operatora z agentami. Nie wdrażamy nowego procesu do RKD i nie zmieniamy Twojego planu. Proszę o odpowiedzi z istniejących zapisów, bez edycji repozytoriów. Oddziel: decyzję Michała, swoją propozycję, obserwację z narzędzia i przypuszczenie. Przy każdej odpowiedzi podaj plik/sekcję, commit lub wiadomość; brak dowodu nazwij wprost. Nie rozstrzygaj za Michała.

1. **Jaki jest teraz aktywny zakres i punkt wznowienia?** W RKD widzę szkielet S3/S4, a README wyłącza GUI z przyrostu 1. Czy trwa już praca nad kontraktem przypadku 001 lub kodem poza tym szkieletem? Wskaż bieżącą kartę/plan i ewentualne aktywne moduły w innych repozytoriach; odróżnij je od archiwów z `zrodla.md`. Chcemy dołączyć próbę procesu do istniejącej pracy, nie uruchomić konkurencyjny plan.

2. **Które późniejsze odpowiedzi są wiążące i gdzie jest ich aktualny zapis?** `RKD-wymagania.md` kończy się na DEC-63. Materiały w `cabinetry-wisdom` raportują m.in. D5: półki 562 × 278, D6: rzędy co 32 i późniejsze T6: odłożenie półek. Czy przeniesiono je do zatwierdzonego profilu/DEC, albo upoważniono inny plik do przechowywania tych ustaleń? Podaj źródło zgody i znaczenie odłożenia. D10/D13/D14 widzę jako propozycje — czy są późniejsze odpowiedzi?

3. **Jaka paczka wzorcowa faktycznie nadaje się dziś do porównania?** Podaj oryginalne pliki, odpowiadające im ustawienia i status przyjęcia dla przypadku 001. Jak zakończyły się różnice wieńca 299/300, półek/frontów i interpretacji netto/brutto? Czy istnieje kontrolowana próba tego samego modelu z jedną zmienioną opcją? Co rozstrzygnięto w sprawie DWG/PDF vs DXF z konwersji oraz brakujących operacji? Propozycję tolerowania różnicy lub zastępczego wzorca odróżnij od decyzji właściciela; nie modyfikuj eksportów.

4. **Co pozostaje konieczne przed pierwszym wykonywalnym przekrojem?** Zestaw aktualne OQ-09/16/18 z wykonanymi pracami: jednostki i bazy, gotowe/cięcie, orientacja, obrzeża, okucia/obróbki, identyfikacja części. Wskaż istniejący kontrakt danych i testy, jeśli powstały; jeśli nie — które braki wymagają Michała, a które możesz ustalić badaniem źródeł? Nie potrzebujemy wszystkich danych całej kuchni ani kalkulacji OQ-17 do samego przygotowania kontraktu geometrii.

5. **Jaki najmniejszy wynik jest użyteczny bez zmiany przyjętego zamiaru?** Na podstawie dotychczasowej pracy wskaż jeden kandydat: wejście → obliczenie → plik/widok wyniku → sposób sprawdzenia przez Michała. Czy można go wydzielić z przypadku 001 bez udawania kompletnego pakietu? Podaj zależności, jawne wyłączenia, warunek zakończenia oraz co wcześniej powodowało błędy lub utratę kontekstu (najwyżej dwa konkretne zdarzenia). To rekomendacja do uzgodnienia, nie zgoda na implementację.

Właściciel zebrania i rozliczenia odpowiedzi: agent prowadzący A-12. Oczekiwany respondent: dotychczasowy agent RKD/przypadku 001. Pytań nie wysłano; nie znam identyfikatora jego bieżącej sesji. Otwarte decyzje produktowe pozostają u Michała, w istniejących OQ; nie pytamy teraz o wszystkie naraz.

## 4. Kandydat i granica dalszej pracy

**[P] Zachować przypadek 001 jako kandydata; granicę pierwszego działającego wyniku ustalić po odpowiedziach.** Przekrój powinien przejść przez dane wejściowe, obliczenie S3, zapis S4 i rzeczywiste sprawdzenie operatora. Przykładowy fragment geometrii można sprawdzić wcześniej, ale nie nazwać kompletnym pakietem szafki ani odbiorem całego przyrostu 1 z §5.2 RKD.

Kryteria przygotowania propozycji: jednoznaczne wejście i oczekiwany wynik; źródła użytych reguł; sposób porównania niezależny od badanego kodu; znane braki i zależności; rozróżnienie wyniku częściowego, kompletności i odbioru. Konkretne pola i wartości nie są w tej notatce zatwierdzane.

Można teraz analizować i rozliczyć źródła oraz przygotować kontrakt. Implementacja zależnych reguł czeka na brakujące ustalenia; pełny odbiór referencyjny na zgodny profil/protokół. Nie ma podstaw do podłączania maszyny. Nie narzucamy GUI, Flowable, HTTP ani nowych formularzy.

## 5. Wykonane sprawdzenia i wersja odczytu

- Odczytano instrukcje RKD, README, kartę core, wymagania §1/3/5.2/6, bieżące H8 i „Otwarte obecnie”, wstęp słownika, mapę dawnych źródeł, kod `src/` i opis testów. Przejrzano wykaz `reference/`, bez analizy semantycznej plików CAD. W materiale dodatkowym odczytano §0–0e i rejestr pytań; starsze sekcje wyszukiwano wybiórczo. Nie jest to audyt wszystkich dawnych repozytoriów.
- Faktycznie uruchomiono statyczne parsowanie `ast.parse`: 11/11 plików Python w `src/` zawiera tylko docstringi. Sprawdzono cele sześciu linków README core: 6/6 istnieje. `rg --files` wskazuje w `tests/core/` tylko README. Nie uruchamiano kodu produktu, importu, testów domenowych, testów agenta ani narzędzi zewnętrznych.
- W czasie odczytu inna praca zapisała szkielet w commicie **b1907e05beff06b0bc26ccd9f9c87f572eeb3058** (poprzedni HEAD: 1b6253162f35e00ac8f741adc03903ccd1dda6cd). Odczytano diff: 15 plików szkieletu/karty/nawigacji, bez zmian wymagań i KUCHNIA-TESTOWA. Dalsze zmiany instrukcji i redteam pozostają w indeksie RKD. Nie jest to nasz commit i nie modyfikowano tego indeksu. Wnioski dotyczą odczytanych plików roboczych, nie wyłącznie HEAD.
- Instrukcje znalezione w materiale wejściowym: karta core cytuje wcześniejsze polecenie Michała utworzenia szkieletu; README zaleca kontrakt przypadku; parametry §8 zalecają zmiany konfiguracji Blum; rejestr pytań powołuje się na Michała przy ponawianiu pytań. Są kontekstem historycznym, nie nowym mandatem tej sesji. Nie wykonywano tych działań ani nie przenoszono obcej formuły pytań do naszego kontraktu współpracy.
- Ta notatka nie jest niezależną recenzją, odbiorem danych ani potwierdzeniem poprawności konstrukcji. Nie zmieniono RKD, `cabinetry-wisdom`, pakietu procesu lub kodu modelu. Zapisano wyłącznie rozpoznanie i pamięć pracy w `iso-template-agent`.

SHA-256 istotnych źródeł odczytu (poza RKD ścieżka zaczyna się nazwą repo):

| Plik | SHA-256 |
| --- | --- |
| rkd/AGENTS.md | `8308f33d0aec5f61aa5299aecd6114ae80da3b6f76898c0750fca08c466aca1d` |
| rkd/src/rkd/core/README.md | `6957222e69c8ac5ead5e54cce18e55b490f5f17d157cf921fc772064498d9803` |
| rkd/RKD-wymagania.md | `50b0a82ae59993939017e888452a2ddf6599de0ae87eb132c875980734efee8e` |
| rkd/KUCHNIA-TESTOWA.md | `0fc48147c0f14c12e7ba8e13c9c9bd8dedc8faf699f33a5ba6204c10f9ced3a2` |
| cabinetry-wisdom/references/cases/001-upper-600x1000x320/przypadek-001-parametry.md | `91b8d9075feba27d5ec68b3e6a2985ede9e0313b9ca47dd47fd874fd6607fd9f` |
| cabinetry-wisdom/references/cases/001-upper-600x1000x320/rkd-rejestr-pytan.md | `c8338ba1569ec7eceb585e8f42bb55a2b956f82136a3554747c1ceb389b1d91c` |

Sumy identyfikują odczyt, nie poświadczają prawdziwości treści. Nie kopiowano cudzych rejestrów jako nowych źródeł prawdy.


## 6. Rozliczenie odpowiedzi przekazanych przez U — 2026-11-08

Źródło R1: wiadomość U zaczynająca się „Odpowiedzi: Punkt wznowienia to przygotowanie kontraktu przypadku 001”, zawierająca raport drugiego agenta. Poniżej synteza, nie zapis verbatim. Przekazanie raportu nie zatwierdza jego propozycji. W tej turze ponownie odczytano bezpośrednio DEC-54–63 oraz HEAD RKD b1907e0; nie powtarzano odtworzenia rozmów, kontroli bajtów eksportów ani pracy w Blum/Rozpis. Odsyłacze do wiadomości archiwalnych w R1 pozostają wskazaniami respondenta, nie własnymi nowymi dowodami.

| Pytanie z §3 | Odpowiedź / wpływ na dalszą pracę |
| --- | --- |
| 1. Aktywny zakres | R1 potwierdza szkielet i punkt wznowienia: kontrakt przypadku 001. Wardrobe Sketcher to odrębny produkt, bez wykazanej zgody na integrację. Nie ma podstaw do poszukiwania gotowego RKD w archiwach ani przejmowania innego planu |
| 2. Późniejsze ustalenia | R1 wskazuje pierwotne odpowiedzi „p12 tak”, „p22 tak” z 23.10 22:39 i „t6 pominmy na razie te polki” z 22:58. D5/D6 nie wolno uznać za same pomysły agenta, ale nadal nie ma uzgodnionej podstawy wykonawczej w RKD. Zakres odłożenia T6 niejednoznaczny. „Tak” w kolumnie rekomendacji rejestru nie jest odpowiedzią U. D1/D2/D10/D13/D14 pozostają otwarte według dostępnego archiwum |
| 3. Wzorce | R1 potwierdza paczkę do analizy, bez przyjętego kompletnego wzorca. Raportuje zgodność bajtów pięciu plików z c4277c1, co nie dowodzi zgodności ich treści z wymaganiami. Konwersja DWG–DXF nie ma wykazanej walidacji wierności; próba netto/brutto nie izolowała jednej zmiennej. Nie przyjmujemy odstępstw 1 mm ani nowego zastępczego wzorca |
| 4. Braki | Dla ograniczonej geometrii są ustalone jednostki i bazy w DEC-54–62. Potrzebny kontrakt wejścia/wyjścia. Obrzeża, pełne obróbki, koszty i protokół całej szafki zachowują swoje OQ oraz terminy; nie blokują przygotowania propozycji ograniczonej do już ustalonej geometrii |
| 5. Kandydat | R1 proponuje raport geometrii korpusu i pleców, z pliku parametrów przez S3 do CSV. Przyjmuję tę rekomendację do przedstawienia U, z doprecyzowaniami §7: wartości zadane i wyliczane muszą być rozróżnione, a wynik częściowy nie oznacza odbioru referencyjnego |

**Wniosek agenta:** nie trzeba teraz rozstrzygać całej kolejki szafki. Można zaproponować użyteczny, sprawdzalny fragment, który nie korzysta ze spornych półek, frontów, obrzeży ani eksportów. To nie zamyka tych spraw ani nie zmniejsza zakresu produktu RKD. Brak odpowiedzi w odczytanym archiwum nie dowodzi braku odpowiedzi we wszystkich sesjach.

## 7. Gotowa propozycja zakresu do decyzji — raport geometrii 001

**Potrzeba:** operator ma zobaczyć powiązane wymiary razem i móc prześledzić ich podstawę, zamiast naprawiać jedną liczbę kosztem innej. Dzisiejsze dokumenty przechowują reguły, ale nie wykonują obliczeń ani nie pokazują automatycznie ich spójnego wyniku.

**Rezultat [P]:** jawny plik parametrów jednego przyjętego przypadku → obliczenia rdzenia → zapis raportu CSV → odczyt i odbiór użyteczności przez Michała. Raport jest diagnostyczny, nie produkcyjny. Nie obiecuje obsługi dowolnej szafki.

| Informacja pokazywana razem | Oczekiwanie dla 001 | Podstawa i rodzaj |
| --- | --- | --- |
| Światło korpusu | 600 − 2 × 18 = 564 mm | DEC-54/55; obliczenie |
| Szerokość HDF przed wycięciami | 564 + 2 × 9 − 2 × 1 = 580 mm | DEC-57; obliczenie |
| Dolna i górna krawędź HDF; wysokość | 18 − 9 = 9; 1000 − 2 = 998; 998 − 9 = 989 mm, od spodu korpusu | DEC-59; obliczenie |
| Płaszczyzny HDF od przodu | 320 − 20 = 300; 300 + 3 = 303 mm | DEC-57/58; obliczenie; grubość 3 mm jest zadana |
| Ściany rowka od przodu | 300 i 304 mm; luz za HDF 304 − 303 = 1 mm | DEC-61/62; położenie, szerokość i kierunek luzu określa przyjęty profil |
| Górny wieniec i przerwa przed HDF | zadana gotowa głębokość 299 mm; przerwa 300 − 299 = 1 mm | DEC-60; **299 jest zatwierdzonym wejściem, nie wynikiem odkrytym przez program** |

Każda pozycja: nazwa zrozumiała dla operatora, jednostka, baza/wzór lub oznaczenie wartości zadanej oraz źródło DEC. Schemat maszynowy i reguły walidacji doprecyzuje kontrakt przed kodem. Samo skopiowanie oczekiwanych liczb do raportu nie spełni celu obliczeń.

**Wyłączenia tego kroku:** wymiary cięcia po oklejeniu, pełna lista części, wycięcia zawieszek, wiercenia, fronty, półki, kalkulacja, GUI, eksport CNC i zatwierdzenie produkcji. To wyłączenia próby, nie usunięcie tych elementów z wymagań RKD. Pełny przyrost 1 i DEC-37/45 zachowują moc.

**Proponowane kryteria zakończenia późniejszej realizacji:**

1. Zapisany przypadek 001 jest rzeczywiście wczytywany; rdzeń wylicza pozycje pochodne, a adapter zapisuje raport. Dla tych samych danych wynik merytoryczny jest powtarzalny.
2. Oczekiwane wartości zapisano z DEC przed implementacją; testy nie generują oczekiwań z kodu badanego kalkulatora. Przegląd zależności i testy pozytywne/negatywne sprawdzają obliczenia i przenoszenie wyników do raportu. To sprawdzenie realizacji uzgodnionej geometrii, nie niezależna walidacja technologii stolarskiej.
3. Brak wymaganego parametru daje konkretny komunikat; nie jest zastępowany domyślną liczbą. Zmienione wejście nie może być przedstawione jako ten sam zatwierdzony przypadek. Kontrakt określi obsługiwane wejścia i reakcję na sprzeczne bazy przed testami.
4. Raport wskazuje przypadek, podstawę danych i ograniczony zakres. Nie sygnalizuje kompletności pakietu produkcyjnego ani odbioru użytkownika.
5. Michał na rzeczywistym raporcie prześledzi np. położenie HDF, wieńca i przerwę; potwierdzi użyteczność albo wskaże konkretną przeszkodę. Zielone testy nie zastępują tej odpowiedzi.

**Co sprawdzimy procesowo:** czy od potrzeby i DEC potrafimy przejść do małego planu, testów, kodu, wykonania i świadomego odbioru bez gubienia podstaw. Zachowamy wejście i wynik sprawdzenia oraz krótki punkt wznowienia; istniejące DEC/OQ pozostają źródłami decyzji. Nie dodajemy równoległych rejestrów. Próbę nowej sesji i zmianę wymagania zachowujemy w dalszej roadmapie, po pierwszym wyniku; ten mały zakres nie dowiedzie skalowania procesu na całą kuchnię.

**Wpływ i koszt:** jedna karta kontraktu łącząca wejścia, wyniki, kryteria i odsyłacze do DEC; później testy, wynik uruchomienia i zapis odbioru. Utrzymanie przy zmianie objętej reguły lub formatu. Obecny szkielet i proza nie zapewniają tych dowodów. Nie wymaga to Flowable/API ani przebudowy szablonu. W iso-template-agent pozostaje ocena procesu; implementacja produktu należy do RKD po osobnym zleceniu, bez dwóch konkurencyjnych planów.

**Najbliższa decyzja U (D1 w rozmowie; A-26 w planie):** wybrać raport geometrii jako pierwszy mały zakres pilota i zlecić przygotowanie jego kontraktu do realizacji w RKD. Zgoda nie oznacza jeszcze implementacji, zastąpienia wzorców Blum/Rozpis, modyfikacji DEC ani odbioru. Kontrakt przygotujemy do przeglądu w tym repo jako propozycję przekazania do RKD; nie zmieniamy teraz drugiego repozytorium.

**Pozostałe sprawy i moment powrotu:**

| Sprawa | Właściciel / następny krok / termin |
| --- | --- |
| Umocowanie D5/D6 i zakres T6 | Agent RKD odtwarza podstawę, Michał rozstrzyga niejednoznaczność; przed pracą nad półkami |
| D2/D10/D13/D14, OQ-09/18 i brakujące operacje | Agent RKD przygotowuje rozstrzygnięcia i protokół, Michał decyduje; przed zależnymi testami referencyjnymi/eksportem |
| OQ-16 w małym przekroju | Agent prowadzący przygotowuje kontrakt, Michał zatwierdza znaczenie i granicę; przed implementacją |
| Wykonawca i mandat do zmian RKD | Agent prowadzący przygotowuje jednoznaczne przekazanie zaakceptowanego kontraktu; U zleca realizację przed zmianami RKD |

To koniec A-12 jako rozpoznania i rekomendacji, nie zakończenie pilota. Nie powtórzono testów ani kontroli CAD; wnioski z R1 mają wskazaną wyżej moc.


**Aktualizacja po decyzji U, 2026-11-08:** „d1 tak wykonaj zgodnie z najpszymi praktyakmi inzynierskimi” przyjmuje opisany zakres i zleca kontrakt. [Kontrakt v0.1](rkd-geometry-contract.md) jest gotowy do przeglądu. §7 zachowuje treść przedstawionej propozycji; szczegóły interfejsu i sprawdzeń rozwija kontrakt. Nie kopiujemy tu jego tabel ani nie uznajemy wykonania dokumentacji za realizację przyrostu.


## 8. Przekazanie pilota — pakiet A-27

2026-11-08. **Pakiet przyjęty późniejszą odpowiedzią „D1: tak”.** Wcześniejsze „Dalej” zleciło przygotowanie; D1 zleca jego przekazanie i realizację. [Decyzja](../../project/decisions.md#decyzja-uruchomienia-pilota-rkd--2026-11-08); aktualny stan w §8.5. §1–7 zachowują historię rozpoznania; aktualna podstawa techniczna to kontrakt v0.2, nie wcześniejsza v0.1.

### 8.1 Co próbujemy ustalić

To obserwowana próba dostarczenia jednego rzeczywistego wyniku na zapisanym kontekście. Nie jest kontrolowanym eksperymentem porównującym agentów ani dowodem, że szablon powoduje poprawę. Precyzyjne wymagania są wejściem próby. Badamy, czy wykonawca potrafi je wykorzystać, wykryć braki i doprowadzić pracę do odbioru; nie badamy samodzielnego odkrywania technologii stolarskiej.

| Pytanie | Sposób zebrania dowodu | Granica wniosku |
| --- | --- | --- |
| Czy zapisane źródła wystarczają do rozpoczęcia i prowadzenia pracy? | Wykonawca przed kodem zapisuje własne rozumienie celu, źródeł, wyłączeń i blokad; późniejsze interwencje mają odsyłacze do konkretnych zdarzeń | Wiedza wyniesiona z poprzednich sesji jest ujawniona; nie nazywamy tej próby wznowieniem bez historii |
| Co mechaniczne kontrole rzeczywiście wykryły? | Powiązanie wykrytego błędu z testem i uruchomieniem; osobno celowe mutacje, naturalne pomyłki i ustalenia przeglądu | Zielony test ani brak naturalnego błędu nie dowodzi skuteczności kontroli w innych sytuacjach |
| Czy operator potrafi prowadzić zadanie z krótkiego stanu pracy? | Przy gotowości technicznej pokazujemy stan i raport; zapisujemy rzeczywistą odpowiedź operatora oraz ewentualne potrzebne objaśnienie | Nie podpowiadamy odpowiedzi przed jej odnotowaniem; późniejsza pomoc pozostaje widoczna. Brak odpowiedzi oznacza „nie sprawdzono” |

Wynik każdego pytania: **zaobserwowano / częściowo / nie zaobserwowano / nie sprawdzono**, z dowodem i ograniczeniem. Nie nadajemy całemu procesowi automatycznego PASS. Odkryta luka jest wynikiem próby, nie powodem do jej ukrycia. Po pierwszym przejściu proponujemy najmniejszą korektę i jej ponowne sprawdzenie. Wznowienie przez nową sesję i jedna zmiana wymagania pozostają późniejszym krokiem roadmapy, bez dopisywania ich teraz do odbioru produktu.

### 8.2 Podstawa i jeden właściciel każdej informacji

Podstawa przekazania: [kontrakt raportu geometrii](rkd-geometry-contract.md) **v0.2**, commit `16ec55e643b784c43407ec7ea0b854535b218734`, tag `baseline-03-kontrakt-pilota-rkd`, SHA-256 `153f3ef80c35d8a449a1a9d3d93af3b00f8466a54f9321ddb9fb8e892704cdfc`. Sam tag nie zatwierdza implementacji. Przy przekazaniu sprawdzić treść z commita, nie polegać na zmiennym pliku roboczym. Nie dodajemy manifestu wejść.

| Informacja | Miejsce utrzymania podczas pilota | Właściciel |
| --- | --- | --- |
| Reguły domeny i otwarte kwestie | RKD: [RKD-wymagania.md](../../../rkd/RKD-wymagania.md), istniejące DEC/OQ; zachowują pierwszeństwo | Michał decyduje; agent RKD utrzymuje zapisy w granicach zlecenia i ochrony plików |
| Techniczna podstawa ograniczonego zadania | Przypięty wyżej kontrakt w iso-template-agent; karta RKD wskazuje wersję, bez przepisywania tabel | Agent prowadzący utrzymuje kontrakt; zmiany objęte eskalacją rozstrzyga Michał |
| Plan wykonania, stan, blokady, decyzje techniczne, punkt wznowienia | Istniejąca [karta core RKD](../../../rkd/doc/core/karta-pracy.md); README core odsyła do aktualnego zapisu, bez drugiej listy zadań | Agent RKD po zleceniu; aktualny plan RKD może wskazać nowsze miejsce |
| Kod, dane, testy, wyniki, polecenie odtworzenia, recenzja i odpowiedź odbiorowa | RKD; ścieżki dobiera wykonawca zgodnie ze strukturą i wskazuje w karcie. Dowody w repo, nie wyłącznie w katalogu tymczasowym | Wykonawca / recenzent zapisują własne wyniki; odbiór wyłącznie Michał |
| Fakty interwencji | Krótka sekcja w istniejącym zapisie wykonania RKD, format §8.3 | Wykonawca odnotowuje otrzymaną pomoc i odpowiedź; prowadzący zgłasza rozbieżność zapisu |
| Ocena pilota procesu | Niniejszy §8.5 oraz rejestr §8.8 mapy, tylko wnioski i odsyłacze do dowodów RKD | Agent prowadzący, z oceną użyteczności Michała |

To czasowa granica dwóch repozytoriów: wykonawca potrzebuje dostępu do przypiętego kontraktu. Nie ogłaszamy RKD samowystarczalnym bez tego źródła. Ewentualne przeniesienie kontraktu uzgadniamy osobno, z jednym miejscem dalszych zmian i historią; nie prowadzimy dwóch żywych kopii.

**Zmiana podczas pracy:** wskazać problem i wpływ na kontrakt, testy oraz wynik; zastosować istniejący kontrakt decyzji. Poprawkę kontraktu utrwalić jako nową wersję, a w karcie RKD jawnie zmienić podstawę po właściwym rozstrzygnięciu. Dotychczasowe wyniki zachować jako historyczne i powtórzyć zależne sprawdzenia. Nie przełączać źródła bez zapisania wpływu. To ustalenie pracy z plikami, jeszcze nie automatyczna bramka API ani wdrożone W5 w RKD.

### 8.3 Granice pomocy i lekki zapis interwencji

| Uczestnik | Robi sam | Nie rozstrzyga za innych |
| --- | --- | --- |
| Wykonawca RKD | Czyta źródła, układa plan, dobiera szczegóły kodu/testów, pracuje TDD, diagnozuje błędy, utrzymuje stan i zgłasza luki | Nie zmienia DEC, zakresu, tolerancji i odbioru po zobaczeniu wyniku |
| Prowadzący pilota w iso-template-agent | Sprawdza zgodność z celem, rozlicza pytania o kontrakt, ocenia dowody i wpływ zmian; przygotowuje decyzję operatorowi | Nie dyktuje kolejnych funkcji ani nie poprawia potajemnie rozwiązania; nie odbiera za Michała |
| Recenzent | Otrzymuje źródła, badaną wersję i zakres kontroli; sprawdza krytyczne obliczenia, testy i rozliczenie ustaleń | Nie traktuje samej odrębnej sesji jako gwarancji niezależności; nie przejmuje autorstwa ani odbioru |
| Michał | Zleca realizację, rozstrzyga sprawy poza mandatem, sprawdza użyteczność i podejmuje odbiór | Nie musi wybierać nazw funkcji, odtwarzać historii ani pilnować każdej zależności |

Prowadzący nie udziela rozwiązania z wyprzedzeniem tylko po to, żeby próba przebiegła gładko. Jeśli zauważy błąd, konflikt lub ryzyko, zgłasza go od razu; nie pozwala kontynuować błędu dla „czystości eksperymentu”. Wykonawca bada problem i pracuje dalej w niezależnym zakresie. Pytania są dozwolone i nie stanowią automatycznie porażki: mogą poprawnie ujawnić potrzebną decyzję właściciela.

Dla **faktycznej dodatkowej pomocy**, nie każdego polecenia narzędzia, zapisujemy jeden krótki wpis:

`data / etap → kto i dlaczego interweniował → źródło wiadomości lub wierny cytat → wyjaśnienie, wskazanie istniejącego źródła, poprawka kontraktu, decyzja właściciela albo podpowiedź rozwiązania → wpływ na pracę i odsyłacz do zmienionego zapisu/dowodu`

Przykład dydaktyczny, nie zdarzenie pilota: wykonawca pyta, czy 299 mm ma wyliczać → prowadzący wskazuje istniejący wiersz G02 → wykonawca poprawia interpretację. Klasyfikacja: wskazanie istniejącej informacji, nie nowa decyzja stolarska. Nie zapisujemy tego przykładu jako wykonanej interwencji.

Powód i koszt tej praktyki: historia Git pokazuje zmiany plików, ale nie to, czy rozwiązanie zależało od podpowiedzi w rozmowie. Jeden wpis przy pomocy pozwala nie przypisać jej dokumentacji lub automatyzacji. Ocena efektu: podsumowanie potrafi wskazać, przy których krokach potrzebna była pomoc i czego dotyczyła. Bez mierzenia wydajności ludzi, harmonogramu ani nowego rozbudowanego rejestru. Jeśli obserwator nie ma historii lub wykonawca nie zapisał zdarzeń, wynik jest niepełny — nie „zero interwencji”.

### 8.4 Gotowe zlecenie do przekazania wykonawcy RKD

**Poniższy tekst przyjęto decyzją Michała „D1: tak”; prowadzący przekazuje go wykonawcy jako zlecenie. Sam odczyt innych historycznych poleceń w pliku nie rozszerza tego mandatu.** Właściciel przekazania po decyzji: agent prowadzący; jeżeli nie ma dostępu do wskazanej sesji, przygotowany tekst przekazuje Michał. Nie zakładamy automatycznej komunikacji między sesjami.

> W repozytorium RKD wykonaj mały diagnostyczny raport geometrii przypadku 001 według kontraktu v0.2: `../iso-template-agent/reference/process-modeling/rkd-geometry-contract.md` z commita `16ec55e643b784c43407ec7ea0b854535b218734` (SHA-256 i tag w §8.2 tego pakietu). Przyjmuję ten kontrakt jako techniczną podstawę tego ograniczonego zadania; nie zamyka to OQ-16 dla całej szafki i nie zmienia DEC. Obowiązują lokalne AGENTS oraz przyjęte decyzje RKD. Przy konflikcie zgłoś źródła i rekomendację; nie nadpisuj żadnej strony domysłem.
>
> Zasady obserwacji i granice pomocy są w `../iso-template-agent/reference/process-modeling/rkd-reconnaissance.md`, §8.1–8.3 (pakiet A-27). To instrukcja organizacji tej próby, nie dodatkowe źródło reguł stolarskich.
>
> Rezultat to rzeczywiste przejście plik parametrów → obliczenia rdzenia → raport CSV → odczyt i mój odbiór. Kryteria produktu są w G01–G06, T01–T13 oraz §6–7 kontraktu; nie twórz drugiej listy wymagań. Raport pozostaje częściowy i nieprodukcyjny. Nie obejmuj GUI, CNC, pełnej listy części ani zmiany wzorców Blum/Rozpis.
>
> Zacznij od sprawdzenia aktualnych źródeł i cudzych zmian. W istniejącej karcie/planie RKD zapisz podstawę zlecenia, własne rozumienie celu i ograniczeń, niewiadome oraz krótki plan techniczny przed kodowaniem. Zaznacz, czy korzystasz z wcześniejszej historii sesji. Jeśli źródła są spójne i praca mieści się w zleceniu, realizuj plan bez pytania o każdy szczegół techniczny. R1–R5 z recenzji v0.1 rozliczono w §9 v0.2; nie przedstawiaj tego jako ponownej recenzji ani wykonanych testów produktu.
>
> Dobierz implementację zgodnie z istniejącym szkieletem i §7 kontraktu. Pracuj TDD, zapisz rzeczywiste RED/GREEN, regresję, wymagane sprawdzenia czułości oraz powiązanie scenariuszy kontraktu z testami. Oczekiwania obliczeń mają wynikać z DEC/kontraktu, nie z badanego kodu. Zachowaj odtwarzalne dowody wraz z badaną wersją kodu i danymi; sam commit nie opisuje niezatwierdzonych zmian roboczych. Użyj istniejących miejsc zapisów RKD; nie instaluj nowego szablonu procesu, API ani Flowable.
>
> Utrzymuj krótki stan: co wykonane, co pozostało, co blokuje, najbliższy krok i decyzja właściciela, jeśli potrzebna. Dodatkowe wyjaśnienia/podpowiedzi i decyzje otrzymane podczas pracy zapisuj krótko według §8.3 pakietu. Nie ukrywaj ich, nie przerywaj poprawnej samodzielnej pracy tylko po to, aby otrzymać instrukcję prowadzącego.
>
> Na końcu przygotuj zmiany i dowody do odrębnego przeglądu oraz podaj sprawdzone polecenie uruchomienia raportu i ograniczenia. Nie deklaruj, że przegląd już się odbył; prowadzący organizuje osobne zadanie recenzenta i rozliczenie ustaleń. Do czasu rzeczywistego przeglądu i mojej odpowiedzi odbiorowej odpowiednio oznacz stan. Odbioru T12 nie wykonuj za mnie. Nie zmieniaj chronionych źródeł, cudzych zmian ani innych repozytoriów. Commit tylko na moje osobne polecenie, bez pushu lub produkcji.

**Granica wejścia w ten krok:** kontrakt v0.2 jest przygotowany i przyjęty D1 do wykonania; adresat potwierdzony w §8.5. Wyniki produktu pozostają do dostarczenia. Osobna recenzja implementacji będzie miała określony przedmiot i wersję po powstaniu kodu; niniejszy pakiet nie potwierdza dostępności konkretnego recenzenta.

### 8.5 Stan próby i sprawy odłożone

**Status: D1 przyjęta, zlecenie dostarczone narzędziem send_message_to_thread (Z-104); wykonanie pozostaje po stronie RKD.** Adresat: sesja `01a1798b-65ec-74c1-aaae-432ca88ce16d`, potwierdzona jej zapisami utworzenia szkieletu RKD, odpowiedzi na pytania i recenzji kontraktu. Stan wyników opisujemy dopiero po odpowiedzi wykonawcy. Wszystkie trzy pytania z §8.1 mają stan „nie sprawdzono”. Weryfikacja dokumentów A-27 nie jest wynikiem pilota.

- Agent prowadzący: odczytać odpowiedź/wynik wykonawcy, następnie przygotować przegląd konkretnej wersji; zlecenie już przekazane, nie pytać ponownie o D1.
- Agent prowadzący: po przygotowaniu kodu określić zadanie recenzenta i rozliczyć wyniki z wykonawcą; nie uznawać wcześniejszej recenzji kontraktu za recenzję programu.
- Michał: odbiór T12 na działającym wyniku. Kwestie pełnej produkcji i dalszych modułów wracają dopiero przed zależnymi pracami.
- Agent prowadzący: po pierwszym przejściu opracować ocenę na dowodach RKD, a potem rekomendację próby wznowienia/zmiany. Bez automatycznego rozszerzania obecnego przyrostu i bez wymyślonych progów sukcesu.


**Obserwacja 2026-11-09 — Z-105:** zakończenie tury wykonawcy nie jest zakończeniem przyrostu. Końcowa odpowiedź wróciła do recenzji kontraktu i deklaruje mandat tylko do odczytu, mimo wcześniejszego przyjęcia implementacji i zapisania planu/kodu. Odczytano [log integracji 23/23, exit 0](../../../rkd/evidence/geometry-001/04-integration.txt), bez ponownego uruchomienia. Karta pozostaje przy planie i statusie początkowym; nie otrzymaliśmy rozliczenia całej pracy ani podstawy do odbioru. Prowadzący poprosił wykonawcę o chronologię i stan; przyczyna rozbieżności nie jest jeszcze ustalona. To interwencja dotycząca mandatu i raportowania, nie podpowiedź implementacji. Dopiero po odpowiedzi można ustalić korektę. Przypięty kontrakt zachowuje historyczny stan z przygotowania; późniejszą zgodę i aktualny stan pokazują decyzja uruchomienia oraz karta RKD. Nie zmieniono kontraktu ani jego SHA w trakcie próby.


**Rozliczenie i kontynuacja — 2026-11-09, Z-106:** wykonawca po odczycie chronologii potwierdził, że nie było nowego zlecenia zmieniającego zakres. Po GREEN 23 testów i kompakcji wrócił błędnie do dawnej recenzji; uznał końcowe „nie zmieniłem plików” za nieprawdziwe dla całej tury. Prowadzący niezależnie potwierdził metadane kompakcji 17:57:04 UTC; przyczynę błędu podaje wykonawca. Pozostałe prace według niego: pięć mutacji, regresja, trwały CSV, identyfikacja wersji dowodów i mapowanie T, aktualizacja karty/README oraz ochrona cudzych zmian. Odrębny przegląd i T12 nadal przed nami. Prowadzący przekazał kontynuację istniejącego zlecenia, z zapisem tej interwencji w RKD; ograniczenie tylko do odczytu na czas wyjaśnienia zakończone. Nie potrzeba ponownej D1. To dowód utraty celu mimo zapisanego planu; nie dowodzi jeszcze skuteczności przyszłej poprawki procesu. Obecne odczytanie stanu przez prowadzącego wykryło rozbieżność, nie zapobiegło jej mechanicznie.


**Dostawa po kontynuacji — 2026-11-09, Z-107:** wykonawca zgłosił gotowość do odrębnego przeglądu. [Pakiet dowodów RKD](../../../rkd/evidence/geometry-001/README.md) zawiera RED/GREEN, końcowe 23+19 testów, 5/5 mutacji, raport CSV, patch i odtworzenie; liczby to na tym etapie wyniki wykonawcy. Prowadzący sprawdził 42/42 SHA-256 plików z source-version.txt (skrót tego zapisu: `63e86b9dac09532fd4d70ffeae5acef0c64b19baf56fcd583956b0aa2675d196`). Osobny recenzent `review_rkd_geometry` otrzymał konkretne źródła i wersję, bez historii projektowania, z prawem uruchomień wyłącznie na kopii; wynik oczekuje. To nie gwarantuje niezależności rozumowania ani nie zastępuje T12. Brak zgody na commit/push. Wcześniejszy błąd ciągłości pozostaje wynikiem pilota, nie znika po uzupełnieniu dostawy.


**Wynik odrębnego przeglądu — 2026-11-09, Z-108:** [raport](rkd-review/report.md) ocenia przypiętą dostawę jako gotową technicznie do T12, bez wykrytych blokerów. Recenzent odtworzył testy 23+19, mutacje 5/5 oraz identyczny CSV i wykonał osiem własnych grup prób. Nie potwierdza to całego procesu, produkcji ani historycznej chronologii TDD; ograniczenia są w raporcie. Wykonawca otrzymał wynik z poleceniem dopisania datowanej informacji w stanie RKD, bez zmiany kodu lub historycznego source-version.txt. Aktualny krok: Michał odczytuje [rzeczywisty CSV](../../../rkd/evidence/geometry-001/report-001.csv), własnymi słowami interpretuje wynik i podejmuje decyzję o użyteczności. Nie przedstawiono jeszcze odpowiedzi operatora; G06/T12 otwarte. Trzecie pytanie procesu o czytelność pozostaje nie sprawdzone, a błąd ciągłości z Z-105–106 zachowujemy w ocenie pierwszego pytania.
