**Polski** · [English](en.md) · [Deutsch](de.md) · [Français](fr.md) · [Italiano](it.md) · [Español](es.md)

# Jak działa Lidlomix Pro

**[Strona główna Lidlomix Pro](https://lidlomixpro.zakai.eu/)** · [Jak powstał projekt](https://headlost.github.io/blog-lidlomix-pro/poczatki.html) · [Archiwum wydań](https://headlost.github.io/blog-lidlomix-pro/aktualizacje.html)

Lidlomix Pro to niezależna aplikacja na wybrane modele robota kuchennego Monsieur Cuisine Connect. Chciałem, żeby z przepisu zapisanego w rodzinnym zeszycie dało się gotować tak jak z przepisu wbudowanego w robota. To oznaczało przeniesienie na ekran zarówno instrukcji, jak i ustawień programu.

## Co dzieje się po włączeniu robota

Connect pracuje pod kontrolą Androida. Osobny ekran startowy pozwala wybrać fabryczne Monsieur Cuisine lub Pro. Obie aplikacje są zainstalowane na jednym urządzeniu. Interfejs Pro i silnik przepisów napisałem od podstaw w **Ruście**. Silnik pamięta bieżący krok i decyduje, czy po jego zakończeniu wyświetlić instrukcję, wagę czy ustawienia programu.

Starsze modele Connect mają ograniczoną pamięć. Dlatego katalog trzymam na urządzeniu w bazie **SQLite**. Gdy wyszukujesz ciasto, aplikacja pobiera wyniki potrzebne do wyświetlenia listy. Zapisane przepisy możesz otwierać bez internetu.

[Pierwsze uruchomienie na Connect B2](https://headlost.github.io/blog-lidlomix-pro/technika.html)

## Jak przepis z zeszytu trafia do Pro

Zdjęcie kartki można odczytać z pomocą ChatGPT. W takim przypadku zdjęcie trafia do tej usługi. Po sprawdzeniu składników i ilości zapisujesz przepis w pliku **JSON**. W tym formacie czas, temperatura, prędkość i kierunek obrotów mogą być zapisane osobno dla każdego kroku. Dzięki temu Pro wie, jakie wartości pokazać po otwarciu programu.

Aplikacja na telefonie z Androidem sprawdza plik i przesyła go przez lokalne Wi-Fi do sparowanego robota. Pierwszy kod QR na ekranie Connecta służy do pobrania aplikacji, drugi do parowania. Odebrany przepis trafia do szkiców. Tam możesz go sprawdzić i zapisać. Samo odebranie pliku nie uruchamia robota.

## Jak aplikacja korzysta z wagi

W drugim kroku przepisu na adwentową kostkę trzeba dodać **200 g migdałów**. Cel jest częścią przepisu, więc pojawia się na ekranie od razu. Drugą wartość przekazuje moduł Connect, który odczytuje bieżącą masę z urządzenia. Po wytarowaniu waga pokazuje 0 g, a cel nadal wynosi 200 g.

[![Ekran z pierwszych prób na Connect. Waga pokazuje 0 g, a przepis przewiduje 200 g migdałów.](../docs/media/connect-aktualne/wazenie.webp)](https://headlost.github.io/blog-lidlomix-pro/waga-i-przepisy.html#wazenie)

Po potwierdzeniu wagi aplikacja przechodzi do następnego kroku. Gdy przychodzi czas na mieszanie, Pro pokazuje nastawy i czeka na Start. Moduł Connect przekazuje aplikacji również temperaturę i stan pokrywy. Podczas prób na robocie sprawdzam, czy po naciśnięciu Start silnik rzeczywiście zaczyna pracować.

## Co instaluje się na urządzeniu

Instalator USB dla Windows sprawdza zgodność urządzenia i instaluje pakiet. Pro i instalator mają wspólny numer wydania. Moduł Connect, aplikacja na telefon i bazy przepisów są wersjonowane oddzielnie. Aktualizacja Pro przez Wi-Fi nie zmienia wersji modułu Connect.

[Sprawdź zgodność](https://lidlomixpro.zakai.eu/#instalacja) · [Instrukcja USB](https://headlost.github.io/blog-lidlomix-pro/instalacja.html) · [Strefa testerów](https://lidlomixpro.zakai.eu/#alfa)

## Jak sprawdzam działanie

Na komputerze sprawdzam m.in., czy powtórne naciśnięcie przycisku nie pomija kroku. Na robocie mogę dodatkowo porównać to, co wyświetla Pro, z zachowaniem wagi i silnika. Poniżej są oddzielne zapisy tych prób. Przy ocenie własnego modelu skorzystaj z aktualnej informacji o zgodności.

**Monsieur Cuisine Connect · stan na 31 grudnia 2026 r.**

<details>
<summary>Próby na komputerze i przykłady testów</summary>

**31.12.2026 · Pro 0.33.3 · Windows.** Wszystkie 31 testów silnika przepisów oraz 5 wybranych testów aplikacji zakończyło się powodzeniem. Poniżej przykłady z tej serii. W próbie przesyłania obie strony działały na jednym komputerze. Nie używaliśmy fizycznego telefonu ani robota.

| Przypadek | Zaobserwowany wynik |
| --- | --- |
| Import jednego poprawnego bloku JSON, potem dwóch bloków naraz | Aplikacja odczytała pojedynczy przepis i odrzuciła niejednoznaczne wejście. |
| Brak wymaganej nastawy programu | Walidator silnika odrzucił niekompletny krok. |
| Powtórne przesłanie identycznego przepisu | Dopóki szkic był na liście, pozostał jeden egzemplarz. Po usunięciu go z listy aplikacja znów przyjęła przepis. |
| Nieprawidłowe dane parowania, potem poprawne parowanie i przesłanie przepisu | Pierwsza próba parowania zakończyła się odmową. W drugiej próbie powstał szkic ze zdjęciem, składnikami i krokami. |
| Dwukrotne potwierdzenie tej samej instrukcji | Pierwsze potwierdzenie przesunęło przepis z kroku 1 do 2. Drugie pozostawiło go w kroku 2. |
| Stop na granicy dwóch programów | Po zatrzymaniu i przesunięciu zegara modelu o 30 sekund drugi program się nie uruchomił. |

W teście silnika przepisów **cel wynosi 500 g**. Po tarowaniu symulowana waga wskazuje 0 g, a po dodaniu obciążenia 500 g. Pięć sekund później program nadal czeka na potwierdzenie. Pauza i wznowienie zachowują pomiar. Po potwierdzeniu masy pojawia się następny krok. Czeka na Start, a prędkość symulowanego silnika nadal wynosi zero.

</details>

<details>
<summary>Obserwacje z urządzeń i stan testów</summary>

- **[B2 i C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/lidlomix-pro-0-24-0.html).** Na B2 potwierdzono odbiór danych ze sterownika. Na C3 podczas jednej z pierwszych prób zegar odliczał czas przy nieruchomym nożu. W kolejnej próbie osoba przy urządzeniu potwierdziła pięć sekund mieszania i zatrzymanie silnika.
- **[Pomiar na C3](https://headlost.github.io/blog-lidlomix-pro/lidlomix-pro-0-24-0.html).** Zmierzono po 60 odstępów między zapytaniami o masę przed zmianą i po niej. Średnia spadła z 641 do 120 ms. Kilka zapytań może zwrócić ten sam odczyt. Z tych danych nie da się wyznaczyć dokładności wagi ani czasu reakcji czujnika.
- **[USB i Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/#instalacja).** Trwają testy. Wyniki z wcześniejszych B2 i C3 dotyczą konkretnych egzemplarzy. W dniu sporządzenia opisu brakuje potwierdzenia tej wersji na urządzeniach. Pakiet dla Connect nie obsługuje modelu Smart.

</details>

## Jak przekazać użyteczną obserwację

Na [forum](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html) podaj model i wersje MC, Pro oraz modułu Connect. Opisz wykonaną czynność, oczekiwany efekt i rzeczywisty wynik. Oddziel to, co pokazał ekran, od tego, co udało się zaobserwować na urządzeniu. Pomiń numery seryjne, dane konta, nazwy sieci i kody QR. Raporty techniczne wysyłaj z Diagnostyki w strefie testerów. Nie dołączaj ich do publicznych zgłoszeń na GitHubie.

---

Kod aplikacji i instalatora pozostaje prywatny. Ten opis dotyczy działania programu. Dokumentacja nie określa publicznego API.

[← Lidlomix Pro](../README.md) · [Strona główna Lidlomix Pro](https://lidlomixpro.zakai.eu/)
