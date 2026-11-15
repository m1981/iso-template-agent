# Projekt kontraktu organizacji i kontroli — etap 3

2026-11-10 · A-43 · **wersja robocza 1, projekt do recenzji i przyjęcia przez operatora; nie obowiązuje i nie jest zleceniem implementacji.** Etap 3 z [§11.2 przekazania](process-tool-handoff.md#112-zależności-i-wyniki-etapów).

Podstawa:
- [karta v2](boilerplate-first-delivery-card.md) (przyjęta, SHA-256 `24cf4233…08e00e0`),
- [model informacji v2](boilerplate-information-model.md).

Oznaczenia: **[P]** propozycja tego projektu; **[ZK]** reguła wynikająca z decyzji „zapis kontroli”, przyjętej 2026-11-15; od tej chwili bezwarunkowa część projektu ([rejestr](../../project/decisions.md#doprecyzowanie-karty-boilerplateu-widok-stanu-i-zapis-kontroli--2026-11-15)).

## 1. Co tu jest zdefiniowane, a co gdzie indziej

| Dokument | Definiuje | Nie definiuje |
| --- | --- | --- |
| Karta v2 | zakres Z1–Z5, gwarancję poziomu 1, znaczenie kodów `LOCATION`, `UNCLASSIFIED`, `DECLARATION_CONFLICT`, `PACKAGE_UNKNOWN`, `PACKAGE_FIELD_MISSING`, `DUPLICATE_CANONICAL`, `POLICY_CHANGED`, `POLICY_BASIS_MISSING`, wyniki `pass`/`fail`/`incomplete`/`error`, scenariusze S1–S4 jako kryteria, obowiązek meldunku | miejsca, składnię, pierwszeństwo, kody wyjścia |
| Model v2 | znaczenie rodzajów informacji, źródła kanoniczne, właścicieli, stany, przyjęcie i obowiązywanie | reguły walidatora |
| **Ten kontrakt** | początkową treść polityki (§2), reguły operacyjne C-01–C-20 (§3), dodatkowe kody `UNREADABLE`, `RESUME_MISSING`, `BROKEN_REFERENCE` | niczego z dwóch wierszy wyżej. Odsyła do nich |
| Recenzje | uwagi | wymagań do implementacji |

Każda reguła ma tu jedno miejsce definicji i przykład sprawdzający. Gdy przykład karty wystarcza, kolumna przykładu podaje ID scenariusza zamiast powtarzać oczekiwanie. Przy sprzeczności z kartą obowiązuje karta.

## 2. Początkowa treść polityki [P]

Ta tabela jest jedynym miejscem definicji domyślnej polityki, dopóki nie powstanie jej plik (etap 4). Od tej chwili źródłem jest plik polityki, a tabela staje się historią projektu. Nazwy ścieżek i pól są po angielsku, zgodnie z regułą warstwy maszynowej obecnego szablonu (D-17).

| Rodzaj (model §3) | Miejsce | Kanoniczne dla zakresu „projekt” |
| --- | --- | --- |
| Instrukcja agenta i kolejność startu | `AGENTS.md` | tak |
| Cel i zakres projektu | `project/goal.md` | tak |
| Rejestr decyzji i zleceń | `project/decisions.md` | tak |
| Plan i zadania | `project/plan.md` | tak |
| Punkt wznowienia | `project/resume.md` | tak |
| Podstawa polityki | `project/policy-basis` | tak |
| Polityka artefaktów (kandydat) | `process/artifact-policy.toml` | tak |
| Walidator | `process/tools/**` | — |
| Wymagania i kryteria | `spec/requirements.md` | tak |
| Słownik | `spec/glossary.md` | tak |
| Kod produktu | `src/**` | — |
| Testy produktu | `tests/**` | — |
| Zapisy wykonania, w tym wyniki kontroli | `records/checks.md` | tak |
| Dokumentacja: rodzaje `note`, `guide` | `docs/**` — kilka rodzajów, więc wymaga deklaracji | — |
| Pakiety prób | `experiments/<ID>/**` z opisem `experiments/<ID>/PACKAGE.md` | — |
| Pliki w korzeniu | tylko `README.md`, `AGENTS.md`, `.gitignore` | — |
| Wyłączenia z badania | `build/**`, `.cache/**` (lista jawna, rozszerzana tylko zmianą polityki) | — |
| Deklarowalne pliki | rozszerzenie `.md` | — |

## 3. Reguły

| ID | Reguła — jedyne miejsce definicji | Podstawa | Przykład sprawdzający: wejście → oczekiwanie |
| --- | --- | --- | --- |
| **C-01** Katalog główny | Walidator ocenia katalog wskazany argumentem, domyślnie bieżący. Katalog musi zawierać plik polityki; bez niego wynik `error`. Innych źródeł reguł nie przyjmuje, np. flag nadpisujących politykę | karta Z2 | Uruchomienie w `src/` bez pliku polityki → `error`, kod wyjścia 3 |
| **C-02** Zbiór badanych plików | Wszystkie pliki pod katalogiem głównym, śledzone i nieśledzone, z wyjątkiem `.git/` i wyłączeń z polityki użytej do oceny (C-11). `.gitignore` nie jest czytany | karta Z2; A-38 §3 | `build/a.bin` (wyłączone) → nie badany; `node_modules/x.js` (niewyłączone, bez reguły) → `LOCATION` |
| **C-03** Linki symboliczne | Link jest oceniany jako plik pod własną ścieżką; walidator nie podąża za nim | A-38 §3 | `docs/l.md` → `../x` z deklaracją `note` → klasyfikowany po `docs/l.md`; cel `../x` nie jest badany |
| **C-04** Nakładanie reguł | Wygrywa reguła o najdłuższym stałym prefiksie ścieżki. Dwie równie szczegółowe reguły pasujące do jednej ścieżki z różnymi rodzajami oznaczają niepoprawną politykę → `error` | A-38 §3 | `docs/**` i `docs/api/**` → plik `docs/api/x.md` dostaje regułę `docs/api/**`. Dwie reguły `docs/**` z różnymi rodzajami → `error` |
| **C-05** Deklaracja | Dotyczy tylko plików deklarowalnych (§2). Pola logiczne: `kind`, `scope`, `package`, `canonical`. Blok na początku pliku; [P] nośnik: blok front matter `---`. Ostateczną składnię wybiera agent w etapie 4 bez zmiany znaczenia pól. Plik bez bloku nie ma deklaracji. Pliki niedeklarowalne klasyfikuje tylko ścieżka | karta §4.1; A-38 §3 | `docs/n.md` z `kind: note` → klasyfikowany; `docs/n.md` bez bloku → `UNCLASSIFIED` (= S1.5); `docs/x.png` → zawsze `UNCLASSIFIED`, bo nie da się go zadeklarować |
| **C-06** Plik nieczytelny | Jeśli klasyfikacja wymaga deklaracji, a pliku nie da się odczytać → `UNREADABLE`, wynik `fail`. Jeśli wystarcza ścieżka → bez wpływu | A-38 §3 | `docs/n.md` bez prawa odczytu → `UNREADABLE`; `src/a.py` bez prawa odczytu → bez naruszenia |
| **C-07** Pakiet | Pakiet to katalog `experiments/<ID>/` z plikiem `PACKAGE.md`. ID to nazwa katalogu. Pola wymagane: `goal`, `kind` (`experiment`, `demo`, `lesson`), `mandate` (odniesienie do zlecenia, sprawdzana tylko obecność), `status` (`open`, `closed`); `conclusion` wymagane przy `closed`. Katalog bez `PACKAGE.md` → `PACKAGE_FIELD_MISSING` dla wszystkich pól | karta Z3, §4.1; model §3 | = S2.1, S2.5; `experiments/EXP-3/` bez `PACKAGE.md` → `PACKAGE_FIELD_MISSING`; `status: closed` bez `conclusion` → `PACKAGE_FIELD_MISSING: conclusion` |
| **C-08** Kanoniczność | Polityka przypisuje parze (rodzaj, zakres) najwyżej jedną ścieżkę kanoniczną. Plik z `canonical: true` pod inną ścieżką → `DUPLICATE_CANONICAL` z obiema ścieżkami | karta §4.1; model §4 | = S1.4; `spec/glossary.md` z `canonical: true` → bez naruszenia |
| **C-09** Punkt wznowienia | `project/resume.md` musi istnieć; brak → `RESUME_MISSING`. Każdy lokalny odsyłacz Markdown do pliku musi się rozwiązywać; inaczej `BROKEN_REFERENCE` z celem. Kotwic się nie sprawdza | karta Z4, S3.2 | Odsyłacz do `project/plan.md` (istnieje) → OK; do `project/old.md` (brak) → `BROKEN_REFERENCE` |
| **C-10** Podstawa polityki | `project/policy-basis` zawiera identyfikator commita. Podstawa się rozwiązuje, gdy commit istnieje i zawiera plik polityki. Kandydat jest zgodny, gdy jest bajtowo równy treści polityki w podstawie. Kto i kiedy zapisuje odniesienie: model §3 | karta §4.2; model §3 | = S4.1–S4.4; podstawa wskazuje nieistniejący commit → `POLICY_BASIS_MISSING` (= S4.3) |
| **C-11** Pierwszeństwo wyników | Po kolei, pierwszy pasujący warunek decyduje: (1) `error`, gdy nie da się wczytać polityki do oceny (podstawy, a przy jej braku kandydata) albo katalog główny jest niepoprawny; (2) `incomplete`, gdy brak podstawy, a kandydat jest wczytany; naruszenia według kandydata są wtedy informacyjne; (3) `fail`, gdy są naruszenia według podstawy albo kandydat różni się od podstawy; (4) `pass`. Uszkodzony kandydat przy poprawnej podstawie nie daje `error`: ocena według podstawy, `POLICY_CHANGED` i informacja „ocena kandydata niewykonalna” | karta §4.2; A-40 §5 pkt 1 | Brak podstawy i uszkodzony kandydat → `error`. Brak podstawy, kandydat poprawny, 2 naruszenia → `incomplete`. Podstawa poprawna, kandydat uszkodzony → `fail` z `POLICY_CHANGED` |
| **C-12** Kody wyjścia | `pass` 0, `fail` 1, `incomplete` 2, `error` 3 | A-38 §3 | `incomplete` → proces kończy się kodem 2 |
| **C-13** Wynik tekstowy | Pierwszy wiersz: podstawa (commit albo „brak”), stan kandydata (zgodny, różny, nieczytelny), wersja walidatora. Potem naruszenia posortowane po ścieżce: kod, ścieżka, reguła, propozycja albo „brak propozycji”. Ostatni wiersz: `wynik: <wynik> (<liczba naruszeń>)` | karta §5 (przykład ilustracyjny) | patrz przykład pod tabelą |
| **C-14** Zapis wyniku kontroli **[ZK]** | Na końcu pracy agent dopisuje do `records/checks.md` jeden wpis: data, odniesienie do zlecenia, polecenie, HEAD i to, czy były niezacommitowane zmiany, podstawa, stan kandydata, wersja walidatora, wynik i naruszenia (kody i ścieżki), ograniczenia. Zamiast wyniku: „nie uruchomiono” z powodem albo `error` z komunikatem. Wpisów się nie edytuje | model §3 (M2) | Praca nad zleceniem kończy się bez uruchomienia → wpis „nie uruchomiono: brak środowiska”. Nowa sesja odczytuje go z repozytorium, bez historii rozmowy |
| **C-15** Kolejność końca pracy i ponowienie | Kolejność: (1) aktualizacja punktu wznowienia, (2) walidacja, (3) dopisanie wpisu C-14 [ZK], (4) meldunek. „Zmiana plików” z karty Z5c oznacza zmianę dowolnego badanego pliku (C-02) po kroku (2), z wyjątkiem dopisania wpisu C-14, więc nie powstaje pętla. Punkt wznowienia odsyła do `records/checks.md` jako pliku, więc nie wymaga aktualizacji po każdym wpisie | karta Z5c, S3.4; A-40 §5 pkt 2 | Zmiana `docs/n.md` po walidacji → ponowienie. Samo dopisanie wpisu do `records/checks.md` → bez ponowienia |
| **C-16** Meldunek wskazuje zapis **[ZK]** | Meldunek wymagany przez kartę Z5c wskazuje wpis C-14 i powtarza jego wiersz wyniku | karta Z5c; model §3 | Meldunek: „Kontrola: `fail` (2), wpis z 2026-11-10 w `records/checks.md`” |
| **C-17** Wyjątki | Wyjątek w polityce dopuszcza konkretną ścieżkę bez pasującej reguły i wymaga pola `reason`. Wyjątek bez powodu oznacza niepoprawną politykę → `error` | karta Z1 | `LICENSE` z `reason` → dozwolony; ten sam wyjątek bez `reason` → `error` |
| **C-18** Start pustego projektu | Boilerplate dostarcza tylko `AGENTS.md`, plik polityki z treścią §2, walidator, `project/resume.md` ze szkieletem bez odsyłaczy oraz `README.md`. Pozostałe pliki powstają, gdy są potrzebne. Do przyjęcia polityki i zapisu podstawy wynik to `incomplete` | karta §4, S4.3; A-38 §3 | Świeżo utworzony projekt → `incomplete`, kod 2, bez innych naruszeń |
| **C-19** Test i osąd w S2.3 | Test walidatora sprawdza tylko: notatka z `kind: note` bez `package` w `docs/` → `pass`. Ocena, czy treść powinna należeć do pakietu, nie wchodzi do testów walidatora; liczy ją próba użycia (karta §8) | karta S2.3; A-40 §5 pkt 2 | `docs/wynik.md` z `kind: note`, treścią opisującą EXP-002 → `pass` |
| **C-20** Wpis zlecenia i rozstrzygnięcia | Wpis w `project/decisions.md` ma pola z modelu §2: zlecenie (cytat, data, stan), sprawa (przedmiot i rewizja, co blokuje, propozycja, stan), rozstrzygnięcie (cytat, data, przedmiot i rewizja, rodzaj, zakres). Walidator nie sprawdza treści wpisów | model §2 | Odmowa P1: rozstrzygnięcie `reject` → P1 nie jest przyjęta. Wynik przy podstawie P0 bez zmian (= S4.2) |

Przykład dla C-13:

```text
podstawa: 3f2a1c9 · kandydat: różny · walidator 0.1.0
LOCATION         docs/note.md  deklaruje pakiet EXP-002  → experiments/EXP-002/
POLICY_CHANGED   process/artifact-policy.toml  1 zmiana  → wymaga decyzji operatora
wynik: fail (2)
```

## 4. Odwzorowanie kryteriów karty na reguły

Oczekiwane reakcje pozostają w karcie §5; tu są tylko reguły, które je realizują.

| Scenariusze karty | Reguły |
| --- | --- |
| S1.1–S1.6 | C-02, C-04, C-05, C-08, C-13 |
| S2.1–S2.5 | C-05, C-07 |
| S2.3 | C-19 |
| S2.6–S2.7 | poza walidatorem; instrukcja (karta Z5b) |
| S3.1–S3.2 | C-09 |
| S3.3–S3.4 | C-14 [ZK], C-15, C-16 [ZK] |
| S4.1–S4.5 | C-10, C-11, C-12 |

## 5. Do rozstrzygnięcia przed przyjęciem kontraktu

- **Decyzja „widok stanu”** — przyjęta 2026-11-15: kontrakt nie ma reguł generatora.
- **Decyzja „zapis kontroli”** — przyjęta 2026-11-15: C-14–C-16 obowiązują w projekcie bez warunku.
- **Przyjęcie kontraktu przez operatora** po recenzji, zanim reguły zaczną obowiązywać (§11.2, etap 3).
- **Miejsce kodu boilerplate’u** (karta §9) — przed etapem 4.

## 6. Rozliczenie spraw przekazanych do etapu 3

| Sprawa | Źródło | Reguła |
| --- | --- | --- |
| Format deklaracji i identyfikatorów | A-38 §3 | C-05, C-07 |
| Nakładanie wzorców | A-38 §3 | C-04 |
| Wyłączenia build/cache bez całego `.gitignore` | A-38 §3 | C-02, §2 |
| Nieczytelne pliki, błędna polityka, linki symboliczne | A-38 §3 | C-06, C-11, C-03 |
| Kody wyjścia | A-38 §3 | C-12 |
| Start pustego projektu | A-38 §3 | C-18 |
| Testy na rzeczywiście nowym projekcie | A-38 §3 | bez nowej reguły; obowiązuje karta §8 |
| Pierwszeństwo przy zbiegu stanów | A-40 §5 pkt 1 | C-11 |
| Test a osąd w S2.3; ponowienie bez pętli | A-40 §5 pkt 2 | C-19, C-15 |
| Nośnik odniesienia do podstawy | model v1 §6 | C-10 |
| Trwały zapis wyniku kontroli | model v1 §6, A-42 M2 | C-14, C-16 [ZK] |
| „Widok stanu” | model v1 §6, A-42 M4 | decyzja „widok stanu”, bez reguły |
| Format wpisu zlecenia | model v1 §6 | C-20 |

Przegląd autora, bez niezależnej recenzji, implementacji i testów. Przykłady są przejściami dokumentacyjnymi. Kontrole zapisu: Z-131.
