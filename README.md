# Lidlomix Pro · Monsieur Cuisine Connect

Lidlomix Pro to niezależna aplikacja na wybrane modele Monsieur Cuisine Connect. Na ekranie startowym wybierasz aplikację fabryczną lub Pro. W Pro możesz przeglądać przepisy offline, przesłać własny przepis z telefonu i gotować krok po kroku z instrukcjami na ekranie robota.

**[Dokumentacja techniczna](technika/pl.md)** · **[Technical overview](technika/en.md)** · [Deutsch](technika/de.md) · [Français](technika/fr.md) · [Italiano](technika/it.md) · [Español](technika/es.md)

To publiczne repozytorium dokumentacji, historii testów i serwisu społeczności. Kod źródłowy aplikacji i instalatora pozostaje prywatny. Z tego repozytorium nie da się zbudować pakietu dla robota.

## Co sprawdziliśmy

| Zakres | Wynik | Gdzie sprawdzić |
| --- | --- | --- |
| Connect B2 i C3 · Pro 0.24.0 | Na B2 aplikacja odbierała dane ze sterownika. Na C3 osoba przy robocie potwierdziła ruch i zatrzymanie silnika. | [Opis prób i zrzuty z urządzeń](https://headlost.github.io/blog-lidlomix-pro/lidlomix-pro-0-24-0.html) |
| Pro 0.33.3 · testy lokalne, 31.12.2026 | Przeszło 31 testów silnika przepisów i 5 wybranych testów aplikacji. Testy wykonaliśmy na komputerze, bez robota. | [Przypadki testowe i ograniczenia](technika/pl.md) |
| USB i Pro 0.33.3 · moduł Connect 0.51 | Stan na 31.12.2026. Czekamy na wyniki prób tego zestawu na robotach. | [Bieżąca zgodność i stan testów](https://lidlomixpro.zakai.eu/#instalacja) |

### Dlaczego sam licznik nie wystarcza

Podczas jednej z pierwszych prób na C3 zegar odliczał czas, chociaż nóż stał w miejscu. Dlatego w wynikach oddzielamy stan interfejsu od obserwacji osoby przy urządzeniu.

| C3 · po ważeniu | C3 · trzy sekundy po starcie |
| --- | --- |
| ![Program czeka na zamknięcie pokrywy. Na zegarze są cztery minuty.](docs/media/aktualizacja-0-24-0/c3-pokrywa.png) | ![Ekran pracy z czasem 03:57 oraz przyciskami Pauza i Stop.](docs/media/aktualizacja-0-24-0/c3-start.png) |
| Widać obie zapisane masy i komunikat o pokrywie. | W tej próbie osoba przy C3 potwierdziła pracę silnika. |

[Jak działa przepływ od zdjęcia do przepisu](https://headlost.github.io/blog-lidlomix-pro/poczatki.html) · [Pomiary na Connect](https://headlost.github.io/blog-lidlomix-pro/waga-i-przepisy.html) · [Historia wydań](https://headlost.github.io/blog-lidlomix-pro/aktualizacje.html)

## Społeczność i testy

[Zgłoś robota do testów](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html#sprzet) · [Zapisz się na aktualizacje](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html#aktualizacje) · [Otwórz forum](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html)

Zgłoszenia sprzętu i zapisy są prywatne. Na forum można pisać bez konta GitHub. Nie umieszczaj danych kontaktowych, kodów ani prywatnych raportów w publicznych wątkach i Issues.

[Poznaj funkcje i sprawdź zgodność](https://lidlomixpro.zakai.eu/) · [Strefa testerów](https://lidlomixpro.zakai.eu/#alfa) · [Wsparcie projektu](https://headlost.github.io/blog-lidlomix-pro/#wsparcie)

<!-- generated:readme-languages -->
**Języki / Languages**

[Polski](https://headlost.github.io/blog-lidlomix-pro/) · [English](https://headlost.github.io/blog-lidlomix-pro/en/) · [Deutsch](https://headlost.github.io/blog-lidlomix-pro/de/) · [Français](https://headlost.github.io/blog-lidlomix-pro/fr/) · [Italiano](https://headlost.github.io/blog-lidlomix-pro/it/) · [Español](https://headlost.github.io/blog-lidlomix-pro/es/)

<!-- /generated:readme-languages -->

[Historia projektu](https://headlost.github.io/blog-lidlomix-pro/#wpisy) · [Archiwum](https://headlost.github.io/blog-lidlomix-pro/aktualizacje.html) · [Instrukcja dla redakcji](site-src/README.md)
