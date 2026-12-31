[← Lidlomix Pro](../README.md)　|　**Polski** · [English](en.md) · [Deutsch](de.md) · [Français](fr.md) · [Italiano](it.md) · [Español](es.md)

# Jak działa Lidlomix Pro

**Monsieur Cuisine Connect · stan na 31 grudnia 2026 r.**

Lidlomix Pro to niezależna aplikacja na Androida dla wybranych modeli Connect. Opisujemy zachowanie wersji testowej i wyniki własnych prób. Kod źródłowy pozostaje prywatny. Przykłady nie definiują publicznego API.

## Z jakich części składa się system

| Element | Zadanie | Co warto sprawdzić osobno |
| --- | --- | --- |
| Ekran startowy na Connect | Daje wybór między fabryczną aplikacją Monsieur Cuisine a Pro. | Pojawienie się menu potwierdza uruchomienie interfejsu. Odczyty z urządzenia wymagają osobnego sprawdzenia. |
| Lidlomix Pro | Aplikację napisaliśmy w języku Rust. Pro pobiera z lokalnej bazy SQLite wyniki potrzebne na danym ekranie. Silnik przepisów pilnuje kolejności etapów. | Zainstalowany katalog działa offline. Pobranie aktualizacji wymaga połączenia z internetem. |
| Telefon z Androidem | Otwiera przepis w formacie JSON, sprawdza go i przesyła do sparowanego robota przez lokalną sieć Wi-Fi. | Do pobrania aplikacji i do parowania służą dwa różne kody QR. Odebrany przepis trafia do szkiców. |
| Moduł Connect | Pośredniczy między Pro a sprzętem. Udostępnia m.in. masę, temperaturę i stan pokrywy. | Ma własny numer wersji. Przy ocenie wyniku liczą się model, wersja fabrycznej aplikacji MC oraz wersje Pro i modułu. |
| Instalator USB i Diagnostyka | Instalator dla Windows sprawdza zgodność i instaluje pakiet. Diagnostyka zbiera wyniki prób. | Raport można przygotować także po nieudanej instalacji. Sam zapis pakietu nie potwierdza działania po restarcie. |

[Architektura aplikacji na Connect](https://headlost.github.io/blog-lidlomix-pro/technika.html) · [Historia katalogu i importu](https://headlost.github.io/blog-lidlomix-pro/poczatki.html) · [Aktualizacje](https://headlost.github.io/blog-lidlomix-pro/aktualizacje.html)

**Jak porównywać wersje.** Pro i instalator USB mają wspólny numer wydania. Moduł Connect, aplikacja telefonu i bazy przepisów mają własne numery. Aktualizacja samego Pro z poziomu robota nie aktualizuje modułu Connect.

## Co dzieje się z przepisem

1. **Przygotowanie.** Jeśli korzystasz z ChatGPT, zdjęcie lub tekst przekazujesz tej usłudze. Sprawdzasz odczytane ilości i zapisujesz przepis jako plik JSON. Przeglądanie już pobranego katalogu nie wymaga ChatGPT.
2. **Przesłanie.** Telefon wysyła wybrany przepis do sparowanego Connecta. Na robocie możesz go sprawdzić w „Przepisach w przygotowaniu”. Samo przesłanie nie uruchamia programu.
3. **Wykonanie.** Instrukcja wymaga potwierdzenia. Przy ważeniu cel z przepisu i bieżący pomiar to dwie osobne wartości. Krok programu ma własne nastawy, m.in. czas, temperaturę, prędkość i kierunek obrotów.

### Przykład przejścia między krokami

W teście silnika przepisów **cel wynosi 500 g**. Po tarowaniu symulowana waga wskazuje 0 g, a po dodaniu obciążenia 500 g. Pięć sekund później program nadal czeka na potwierdzenie. Pauza i wznowienie zachowują pomiar. Po potwierdzeniu masy pojawia się następny krok. Czeka na Start, a prędkość symulowanego silnika nadal wynosi zero.

## Co sprawdziliśmy lokalnie

**31.12.2026 · Pro 0.33.3 · Windows.** Wszystkie 31 testów silnika przepisów oraz 5 wybranych testów aplikacji zakończyło się powodzeniem. Poniżej przykłady z tej serii. W próbie przesyłania obie strony działały na jednym komputerze. Nie używaliśmy fizycznego telefonu ani robota.

| Przypadek | Zaobserwowany wynik |
| --- | --- |
| Import jednego poprawnego bloku JSON, potem dwóch bloków naraz | Aplikacja odczytała pojedynczy przepis i odrzuciła niejednoznaczne wejście. |
| Brak wymaganej nastawy programu | Walidator silnika odrzucił niekompletny krok. |
| Powtórne przesłanie identycznego przepisu | Dopóki szkic był na liście, pozostał jeden egzemplarz. Po usunięciu go z listy aplikacja znów przyjęła przepis. |
| Nieprawidłowe dane parowania, potem poprawne parowanie i przesłanie przepisu | Pierwsza próba parowania zakończyła się odmową. W drugiej próbie powstał szkic ze zdjęciem, składnikami i krokami. |
| Dwukrotne potwierdzenie tej samej instrukcji | Pierwsze potwierdzenie przesunęło przepis z kroku 1 do 2. Drugie pozostawiło go w kroku 2. |
| Stop na granicy dwóch programów | Po zatrzymaniu i przesunięciu zegara modelu o 30 sekund drugi program się nie uruchomił. |

## Jak czytać wyniki z urządzeń

- **[B2 i C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/lidlomix-pro-0-24-0.html).** Na B2 potwierdzono odbiór danych ze sterownika. Na C3 podczas jednej z pierwszych prób zegar odliczał czas przy nieruchomym nożu. W kolejnej próbie osoba przy urządzeniu potwierdziła pięć sekund mieszania i zatrzymanie silnika.
- **[Pomiar na C3](https://headlost.github.io/blog-lidlomix-pro/lidlomix-pro-0-24-0.html).** Zmierzono po 60 odstępów między zapytaniami o masę przed zmianą i po niej. Średnia spadła z 641 do 120 ms. Kilka zapytań może zwrócić ten sam odczyt. Z tych danych nie da się wyznaczyć dokładności wagi ani czasu reakcji czujnika.
- **[USB i Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/#instalacja).** Trwają testy. Wyniki z wcześniejszych B2 i C3 dotyczą konkretnych egzemplarzy. W dniu sporządzenia opisu brakuje potwierdzenia tej wersji na urządzeniach. Pakiet dla Connect nie obsługuje modelu Smart.

## Jak przekazać użyteczną obserwację

Na [forum](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html) podaj model i wersje MC, Pro oraz modułu Connect. Opisz wykonaną czynność, oczekiwany efekt i rzeczywisty wynik. Oddziel to, co pokazał ekran, od tego, co udało się zaobserwować na urządzeniu. Pomiń numery seryjne, dane konta, nazwy sieci i kody QR. Raporty techniczne wysyłaj z Diagnostyki w strefie testerów. Nie dołączaj ich do publicznych zgłoszeń na GitHubie.
