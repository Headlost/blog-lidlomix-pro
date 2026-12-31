# Społeczność Lidlomix Pro

Stronę startową generuje `hub.py` z tekstów w `home.json`. W tym pliku są też tłumaczenia wejść do formularzy. Wspólny motyw stron startowych i forum to docs/hub.css. Utrzymuj adresy spolecznosc.html#sprzet i #aktualizacje wraz z identyfikatorami działów. Zmiany API testuj na danych syntetycznych. Nie umieszczaj eksportów zgłoszeń w repozytorium.

## Forum publiczne

Szablon w `forum.py` generuje wspólną listę i sześć działów. Słownik `discussion.json` zawiera teksty nagłówka, filtrów i formularza. Zmiany wyglądu wprowadza się w `docs/forum.css`, a zachowanie wątków w `docs/forum.js`. Na stronie każdej wersji językowej zachowaj identyfikatory działów i adresy w formie `spolecznosc.html#pomoc/wpis-…`. Odnośniki do formularzy prywatnych muszą otwierać właściwy formularz i zachowywać cel po zmianie języka.

Lista pobiera publiczne rozmowy ze wszystkich działów. Filtry działają na wczytanych pozycjach, a przy kolejnych stronach pojawia się przycisk wczytania dalszych wpisów. Przypięte tematy z odpowiedziami trafiają na listę rozmów. Przy udzielaniu odpowiedzi zachowaj identyfikator oryginalnego działu. Do testów publikacji stosuj lokalną symulację API.

## Archiwum

Starszy wpis i linki do filmów dla wybranych języków znajdują się w `release.json`. Pierwszy wpis w każdym języku pochodzi z `news-XX.html`. Teksty stron i wcześniejsze aktualizacje są w `locales.json`. Po edycji uruchom `python -B site-src/build.py` w katalogu repozytorium. Skrypt odtwarza wersje językowe w `docs`, sekcje oznaczone komentarzami `generated` w polskich stronach oraz listę języków w `README.md`.

Teksty interfejsu forum są w `forum.json`, a przypięte tematy w `forum-topics.json`. Każda wersja korzysta ze wspólnych działów i domyślnie pokazuje wpisy użytkowników w wybranym języku. Identyfikatory przypiętych tematów są wspólne dla wszystkich języków i muszą odpowiadać identyfikatorom akceptowanym przez usługę forum.

Przewodnik instalacji USB i link do dyskusji w danym języku generowane są z `installation.json`.

Teksty archiwalne i etykiety historii znajdują się w `project.json`.

Od wpisu o wersji 0.24.0 polską treść nowych artykułów umieszczaj w `history/pl/`. Starsze polskie wpisy pozostają w `docs/`. Nowy wpis dodaj w tym samym miejscu na liście `HISTORY_ARTICLES` w `build.py`, a odnośnik w powiązanym wpisie archiwum. Teksty strony startowej są w `home.json`. Nazwy trzech rozdziałów muszą odpowiadać kolejności adresów w `STORIES` w `hub.py`.

Pełne teksty artykułów w pięciu dodatkowych językach znajdują się w `history/<kod>/`. Wspólne elementy nawigacji są w `history.json`. Znaczniki `history-shot` w tych artykułach i polskich stronach wskazują zrzut z folderu danego języka. Podpisy są w `history-shots.json` i `locales.json`. Po zmianie treści uruchom `python -B site-src/build.py`.

Tłumaczenia polityki prywatności i etykiety formularza są w `privacy.json`. Ich treść odpowiada polskiej stronie `docs/prywatnosc.html`.

Zrzuty z fizycznego Monsieur Cuisine Connect są w `docs/media/jezyki/<kod>`. W każdym języku prezentujemy to samo menu i te same funkcje. Ekran aktualizacji pokazuje kompilację używaną przy robieniu zrzutów.

Podgląd lokalny uruchom poleceniem `python -m http.server --bind 127.0.0.1 --directory docs 17864`.

## Aktualizacja strony

Pliki news-XX.html zawierają opis aktualnego pakietu i archiwum wcześniejszych wpisów. Przy kolejnym wydaniu zachowaj dawne identyfikatory, przenieś id="updates" do nowego wpisu i sprawdź installation.json. Dane o publicznych katalogach w docs/stats.json mają datę odczytu. Nie publikuj tu list osób. Generator wyłącza strony regulaminu i prywatności wtyczki z automatycznej zmiany nawigacji. Manrope jest dostępny na licencji z docs/OFL.txt.
