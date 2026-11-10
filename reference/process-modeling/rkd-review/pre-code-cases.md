# Własne przypadki przed czytaniem implementacji

2026-11-09. Wybrane po lekturze DEC-54–62 i kontraktu v0.2, przed odczytem kodu i testów:

1. Liczby równoważne (6e2, 600.000 z ponad 28 cyframi) muszą dać identyczny CSV; bardzo mała dodatnia różnica musi być unsupported_case, bez zaokrąglenia. G01/G03, rozszerzenie danych T06/T07.
2. Jednoczesny zły typ wymiaru oraz nieobsługiwane metadane: invalid_type ma pierwszeństwo. Ujemny wymiar przy błędnej jednostce: wartości metadanych przed zgodnością przypadku. G04.
3. Nieobiektowe dimensions z powtórzonym polem albo uszkodzona końcówka JSON: sprawdzić pierwszeństwo parsowania nad strukturą. G01/G04.
4. Istniejące wyjście jako symlink, także wiszący, i hardlink do wejścia: output_exists, zachowane dane. G05.
5. Dwa rzeczywiste procesy do jednego nowego celu: jeden sukces, jedna odmowa, kompletny CSV. G05/T09.
6. Błąd zapisu po częściowym zapisie oraz błąd końcowego opublikowania: bez częściowego celu i bez fałszywego sukcesu. G05/T09.
7. Porównać niezależnie komplet 13 wierszy, etykiet, źródeł i bazy; obliczyć zapisane expression z podstawieniami, nie funkcją produktu. G02/G03.
8. Dodatkowy syntetyczny rachunek zmieniający osobno t, b, D, g i ct, aby rozróżnić wspólne wartości i znaki; pozostaje testem czystego obliczenia, nie nowym zaakceptowanym przypadkiem CLI. G02/T11.

To przegląd tej wersji, nie odbiór operatora. Nie rozszerza obsługiwanego profilu.
