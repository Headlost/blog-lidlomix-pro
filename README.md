# Lidlomix Pro

**Własne przepisy na ekranie Monsieur Cuisine Connect.**

Lidlomix to potoczna nazwa robota kuchennego Monsieur Cuisine. **Lidlomix Pro** to moja niezależna aplikacja na wybrane modele Connect. Po włączeniu robota możesz otworzyć fabryczną aplikację albo Pro. W Pro wybierasz przepis z katalogu dostępnego bez internetu lub przesyłasz własny z telefonu. Robot pokazuje, co dodać do misy, ile odważyć i jakie ustawienia ma kolejny krok.

**[Strona główna Lidlomix Pro](https://lidlomixpro.zakai.eu/)** · [Sprawdź swój model](https://lidlomixpro.zakai.eu/#instalacja) · [Blog projektu](https://headlost.github.io/blog-lidlomix-pro/) · [Forum](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html)

## Zaczęło się od zeszytu z przepisami

W rodzinnym zeszycie wystarczyło napisać „garść orzechów”. Babcia wiedziała, ile to jest. Ja chciałem zrobić zdjęcie takiej kartki, otworzyć przepis na swoim robocie Connect i ugotować danie tak samo, jak gotuję z przepisów wbudowanych w robota.

Najpierw powstały „Przepisy babci” w Lidlomix GPT. Mogłem już odczytać ręczne notatki ze zdjęcia, poprawić ilości i podzielić przepis na kroki. W kuchni nadal musiałem przy każdym kroku ręcznie ustawiać czas, temperaturę i obroty. Wtedy zacząłem pisać własną aplikację na robota. Zależało mi, żeby po jej zainstalowaniu nadal można było korzystać z fabrycznego Monsieur Cuisine.

[Przeczytaj pierwszy wpis o zeszycie](https://headlost.github.io/blog-lidlomix-pro/poczatki.html) · [Jak uruchomiłem dwie aplikacje na jednym robocie](https://headlost.github.io/blog-lidlomix-pro/dwie-aplikacje.html)

## Jak wygląda gotowanie z Pro

Weźmy przepis na adwentową kostkę. W drugim kroku trzeba odważyć migdały. Na ekranie widać jednocześnie ilość z przepisu i to, ile jest już w misie. Po potwierdzeniu wagi przechodzisz dalej. Gdy przychodzi czas na mieszanie, ustawienia są już wpisane. To Ty naciskasz **Start**.

![Drugi krok przepisu na adwentową kostkę. Po lewej waga pokazuje 0 g, obok widać cel 200 g migdałów.](docs/media/connect-aktualne/wazenie.webp)

Tak samo możesz przejść przez własny przepis. Z telefonu z Androidem wysyłasz go przez domowe Wi-Fi do „Przepisów w przygotowaniu”. Na robocie sprawdzasz składniki i kolejne czynności, a potem zapisujesz przepis na następny raz.

[Zobacz ważenie podczas gotowania](https://headlost.github.io/blog-lidlomix-pro/waga-i-przepisy.html) · [Przygotuj własny przepis](https://lidlomixpro.zakai.eu/#instrukcja-chatgpt)

## Jak to działa od strony technicznej

Connect działa pod kontrolą Androida. Ekran startowy pozwala wybrać aplikację. Interfejs Pro i mechanizm prowadzenia przez przepis napisałem w **Ruście**. Lokalna baza **SQLite** pozwala przeglądać duży katalog bez wczytywania wszystkich przepisów do pamięci robota.

Na przykładzie migdałów dobrze widać podział zadań. Ilość potrzebna do ciasta pochodzi z przepisu zapisanego w formacie **JSON**. Bieżącą masę odczytuje z urządzenia **moduł Connect**. Aplikacja zestawia obie wartości i pamięta, na którym etapie gotowania jesteś.

W dokumentacji opisuję drogę przepisu z telefonu do robota, współpracę aplikacji ze sprzętem i sposób sprawdzania kolejnych wersji. Publikuję tu także źródła bloga. Kod aplikacji i instalatora pozostaje prywatny.

**Dokumentacja techniczna**

[Polski](technika/pl.md) · [English](technika/en.md) · [Deutsch](technika/de.md) · [Français](technika/fr.md) · [Italiano](technika/it.md) · [Español](technika/es.md)

## Czy mogę wypróbować Pro?

Projekt jest w fazie testów. Dostępność zależy od modelu robota i wersji jego oprogramowania. Pakiet dla Connect nie obsługuje modelu Smart. Na [stronie głównej projektu](https://lidlomixpro.zakai.eu/#instalacja) sprawdzisz zgodność i aktualny stan prac.

[Zgłoś urządzenie do testów](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html#sprzet) · [Zapisz się na aktualizacje](https://headlost.github.io/blog-lidlomix-pro/spolecznosc.html#aktualizacje) · [Historia wydań](https://headlost.github.io/blog-lidlomix-pro/aktualizacje.html) · [Wesprzyj projekt](https://headlost.github.io/blog-lidlomix-pro/#wsparcie)

Beniamin Żak · autor Lidlomix Pro

<!-- generated:readme-languages -->
**Języki / Languages**

[Polski](https://headlost.github.io/blog-lidlomix-pro/) · [English](https://headlost.github.io/blog-lidlomix-pro/en/) · [Deutsch](https://headlost.github.io/blog-lidlomix-pro/de/) · [Français](https://headlost.github.io/blog-lidlomix-pro/fr/) · [Italiano](https://headlost.github.io/blog-lidlomix-pro/it/) · [Español](https://headlost.github.io/blog-lidlomix-pro/es/)

<!-- /generated:readme-languages -->
