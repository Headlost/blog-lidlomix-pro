[← Lidlomix Pro](../README.md)　|　[Polski](pl.md) · [English](en.md) · **Deutsch** · [Français](fr.md) · [Italiano](it.md) · [Español](es.md)

# So funktioniert Lidlomix Pro

**Monsieur Cuisine Connect · Stand 31. Dezember 2026**

Lidlomix Pro ist eine unabhängige Android-App für ausgewählte Connect-Geräte. Diese Übersicht beschreibt das beobachtbare Verhalten und die Tests des Projektentwicklers. Der Quellcode der App bleibt privat. Die Beispiele beziehen sich auf eine Testversion und definieren keine öffentliche API.

## Komponenten und Aufgaben

| Komponente | Aufgabe | Was gesondert zu prüfen ist |
| --- | --- | --- |
| Startbildschirm des Connect | Bietet die Wahl zwischen der vorinstallierten Monsieur-Cuisine-App und Pro. | Wenn das Menü erscheint, ist die Oberfläche geladen. Der Empfang von Messwerten erfordert eine eigene Prüfung. |
| Lidlomix Pro | Die in Rust geschriebene App fragt die benötigten Einträge aus einer lokalen SQLite-Datenbank ab. Die Rezeptsteuerung verwaltet die einzelnen Schritte. | Ein installierter Katalog funktioniert offline. Für den Download von Updates ist Internetzugang nötig. |
| Android-Smartphone | Liest und prüft das Rezept im JSON-Format und sendet es über das lokale WLAN an den gekoppelten Connect. | Für Download und Kopplung gibt es getrennte QR-Codes. Das Rezept kommt als Entwurf an. |
| Connect-Modul | Verbindet Pro mit der Hardware und liefert unter anderem Gewicht, Temperatur und Deckelstatus. | Für Vergleiche braucht man das Modell und die Versionen der vorinstallierten App (MC), von Pro und des Moduls. |
| USB-Installer und Diagnose | Der Windows-Installer prüft die Kompatibilität und installiert das Paket. Die Diagnose erfasst auch fehlgeschlagene Versuche. | Nach dem Schreiben des Pakets muss die Funktion nach einem Neustart geprüft werden. |

[Aufbau der App](https://headlost.github.io/blog-lidlomix-pro/de/technika.html) · [Katalog und Rezeptimport](https://headlost.github.io/blog-lidlomix-pro/de/poczatki.html) · [Versionsverlauf](https://headlost.github.io/blog-lidlomix-pro/de/aktualizacje.html)

**Versionen.** Pro und der USB-Installer haben dieselbe Versionsnummer. Das Connect-Modul, die Smartphone-App und die Rezeptdatenbanken haben eigene Nummern. Ein Update von Pro am Gerät lässt das Connect-Modul unverändert.

## Vom Rezept zum Programmschritt

1. **Vorbereiten.** Wer ChatGPT verwendet, übermittelt dem Dienst das Foto oder den Text. Mengen prüfen und das Rezept als JSON speichern. Im installierten Katalog kann man auch ohne ChatGPT blättern.
2. **Übertragen.** Das gekoppelte Smartphone sendet das Rezept an den Connect. Dort lässt es sich in den Rezeptentwürfen prüfen. Der Empfang startet kein Programm.
3. **Ausführen.** Eine Anweisung wartet auf Bestätigung. Beim Wiegen bleiben Zielgewicht und Messwert getrennt. Ein Programmschritt enthält eigene Einstellungen für Zeit, Temperatur, Geschwindigkeit und Drehrichtung.

### Beispiel für einen Zustandswechsel

Das **Zielgewicht beträgt 500 g**. Die simulierte Waage zeigt nach dem Tarieren 0 g und nach dem Auflegen des Gewichts 500 g. Fünf Sekunden später ist der Wiegeschritt noch offen. Nach einer Pause bleibt der Messwert erhalten. Erst die Bestätigung führt zum nächsten Programm. Es wartet auf Start, die simulierte Drehzahl ist weiterhin null.

## Lokale Tests

**31.12.2026 · Pro 0.33.3 · Windows.** Alle 31 Tests der Rezeptsteuerung und fünf ausgewählte App-Tests waren erfolgreich. Die Tabelle zeigt Beispiele. Sender und Empfänger liefen auf demselben Rechner. Ein echtes Smartphone oder Küchengerät kam dabei nicht zum Einsatz.

| Testfall | Beobachtung |
| --- | --- |
| Erst einen gültigen JSON-Block, dann zwei auf einmal einfügen | Der Import akzeptierte das einzelne Rezept und lehnte die mehrdeutige Eingabe ab. |
| Eine erforderliche Programmeinstellung fehlt | Die Rezeptsteuerung lehnte den unvollständigen Schritt ab. |
| Dasselbe Rezept zweimal senden | Es blieb bei einem Entwurf. Sobald dieser die Liste verlassen hatte, ließ sich das Rezept erneut empfangen. |
| Erst ungültige Kopplungsdaten verwenden, dann korrekt koppeln und das Rezept senden | Der erste Versuch scheiterte. Beim zweiten entstand ein Entwurf mit Bild, Zutaten und Schritten. |
| Dieselbe Anweisung zweimal bestätigen | Die erste Bestätigung führte von Schritt 1 zu Schritt 2. Die zweite ließ den Ablauf bei Schritt 2. |
| Am Ende eines Programms Stopp auslösen | Auch nach 30 weiteren simulierten Sekunden startete das nächste Programm nicht. |

## Beobachtungen an Geräten

- **[B2 und C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/de/lidlomix-pro-0-24-0.html).** Auf dem B2 empfing Pro Daten von der Steuerung. Bei einem frühen Versuch auf dem C3 lief die Zeit ab, obwohl das Messer stillstand. Später bestätigte eine Person am Gerät, dass der Motor fünf Sekunden lang rührte und dann stoppte.
- **[Gewichtsabfragen am C3](https://headlost.github.io/blog-lidlomix-pro/de/lidlomix-pro-0-24-0.html).** Vor und nach der Änderung wurden jeweils 60 Abstände zwischen Abfragen gemessen. Der Mittelwert sank von 641 auf 120 ms. Mehrere Abfragen können denselben Messwert liefern. Daraus lassen sich weder die Reaktionszeit des Sensors noch die Genauigkeit der Waage ableiten.
- **[USB und Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/de/#instalacja).** Für diese Kombination stehen die Ergebnisse an realen Geräten noch aus. Die früheren Beobachtungen gelten für die getesteten Exemplare von B2 und C3. Das Connect-Paket unterstützt den Smart nicht.

## Beobachtungen melden

Im [Forum](https://headlost.github.io/blog-lidlomix-pro/de/spolecznosc.html) genügen Modell, Versionen von MC, Pro und Connect, Handlung, Erwartung und Ergebnis. Bildschirm und tatsächliches Geräteverhalten bitte getrennt beschreiben. Seriennummern, Kontodaten, Netzwerknamen und QR-Codes weglassen. Berichte über die Diagnose im Testerbereich senden und nicht in öffentlichen GitHub-Issues veröffentlichen.
