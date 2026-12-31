[Polski](pl.md) · [English](en.md) · **Deutsch** · [Français](fr.md) · [Italiano](it.md) · [Español](es.md)

# So funktioniert Lidlomix Pro

**[Zur Website von Lidlomix Pro](https://lidlomixpro.zakai.eu/de/)** · [Die Anfänge](https://headlost.github.io/blog-lidlomix-pro/de/poczatki.html) · [Versionsarchiv](https://headlost.github.io/blog-lidlomix-pro/de/aktualizacje.html)

Lidlomix Pro ist eine unabhängige App für ausgewählte Modelle der Küchenmaschine Monsieur Cuisine Connect. Ich wollte Rezepte aus dem Heft meiner Familie genauso einfach nachkochen wie die eingebauten Rezepte. Dafür brauchte ich bei jedem Schritt die Anleitung und die passenden Programmeinstellungen auf dem Bildschirm.

## Was beim Einschalten passiert

Auf dem Connect läuft Android. Über einen eigenen Startbildschirm wählst du zwischen der Original-App von Monsieur Cuisine und Pro. Beide sind auf demselben Gerät installiert. Die Oberfläche und die Rezeptsteuerung von Pro habe ich in **Rust** geschrieben. Die Steuerung merkt sich den aktuellen Schritt und zeigt danach eine Anweisung, die Waage oder ein Programm an.

Ältere Connect-Modelle haben wenig Arbeitsspeicher. Deshalb liegt der Katalog in einer lokalen **SQLite**-Datenbank. Suchst du nach Kuchen, lädt die App nur die Treffer für die aktuelle Ansicht. Gespeicherte Rezepte sind offline verfügbar.

[Die ersten Schritte auf dem Connect B2](https://headlost.github.io/blog-lidlomix-pro/de/technika.html)

## Vom Rezeptheft in den Katalog

Du kannst ein Foto der Seite von ChatGPT entziffern lassen. Dabei wird das Bild an den Dienst übertragen. Prüfe Zutaten und Mengen und speichere das Rezept als **JSON**-Datei. Jeder Schritt kann eigene Werte für Zeit, Temperatur, Drehzahl und Drehrichtung enthalten. Beim Öffnen des Programms zeigt Pro die passenden Einstellungen an.

Die Android-App auf dem Smartphone prüft die Datei und sendet sie über das lokale WLAN an den gekoppelten Connect. Der erste QR-Code dient zum Herunterladen der App, der zweite zum Koppeln. Das Rezept erscheint als Entwurf, den du prüfen und speichern kannst. Der Empfang startet kein Programm.

## Wie Pro die Waage einbindet

Im zweiten Schritt des Rezepts für Adventswürfel sollst du **200 g Mandeln** einfüllen. Die Zielmenge steht im Rezept und ist sofort sichtbar. Das Connect-Modul liest das aktuelle Gewicht aus. Nach dem Tarieren zeigt die Waage 0 g an, die Zielmenge bleibt bei 200 g.

[![Früher Test auf dem Connect mit polnischer Oberfläche. Die Waage zeigt 0 g an, das Rezept verlangt 200 g Mandeln.](../docs/media/connect-aktualne/wazenie.webp)](https://headlost.github.io/blog-lidlomix-pro/de/waga-i-przepisy.html#wazenie)

Wenn du das Gewicht bestätigst, erscheint der nächste Schritt. Beim Rühren zeigt Pro die Einstellungen an und wartet auf Start. Das Connect-Modul liefert auch Temperatur und Deckelstatus. Wie die Maschine auf einen Programmbefehl reagiert, prüfe ich direkt am Gerät.

## Installation und Updates

Das USB-Installationsprogramm für Windows prüft die Kompatibilität und installiert das Paket. Es hat dieselbe Versionsnummer wie Pro. Für das Connect-Modul, die Smartphone-App und die Rezeptdatenbanken gibt es eigene Versionsnummern. Ein WLAN-Update von Pro lässt das Connect-Modul unverändert.

[Kompatibilität prüfen](https://lidlomixpro.zakai.eu/de/#instalacja) · [USB-Anleitung](https://headlost.github.io/blog-lidlomix-pro/de/instalacja.html) · [Testbereich](https://lidlomixpro.zakai.eu/de/#alfa)

## So teste ich die Funktionen

Am Computer prüfe ich zum Beispiel, ob ein doppeltes Antippen einen Schritt überspringt. Am Connect kann ich die Anzeige zusätzlich mit der Waage und der Bewegung des Motors vergleichen. Die folgenden Berichte trennen beide Prüfungen. Für dein Gerät findest du auf der Projektseite aktuelle Angaben zur Kompatibilität.

**Monsieur Cuisine Connect · Stand 31. Dezember 2026**

<details>
<summary>Tests am Computer mit Beispielen</summary>

**31.12.2026 · Pro 0.33.3 · Windows.** Alle 31 Tests der Rezeptsteuerung und fünf ausgewählte App-Tests waren erfolgreich. Die Tabelle zeigt Beispiele. Sender und Empfänger liefen auf demselben Rechner. Ein echtes Smartphone oder Küchengerät kam dabei nicht zum Einsatz.

| Testfall | Beobachtung |
| --- | --- |
| Erst einen gültigen JSON-Block, dann zwei auf einmal einfügen | Der Import akzeptierte das einzelne Rezept und lehnte die mehrdeutige Eingabe ab. |
| Eine erforderliche Programmeinstellung fehlt | Die Rezeptsteuerung lehnte den unvollständigen Schritt ab. |
| Dasselbe Rezept zweimal senden | Es blieb bei einem Entwurf. Sobald dieser die Liste verlassen hatte, ließ sich das Rezept erneut empfangen. |
| Erst ungültige Kopplungsdaten verwenden, dann korrekt koppeln und das Rezept senden | Der erste Versuch scheiterte. Beim zweiten entstand ein Entwurf mit Bild, Zutaten und Schritten. |
| Dieselbe Anweisung zweimal bestätigen | Die erste Bestätigung führte von Schritt 1 zu Schritt 2. Die zweite ließ den Ablauf bei Schritt 2. |
| Am Ende eines Programms Stopp auslösen | Auch nach 30 weiteren simulierten Sekunden startete das nächste Programm nicht. |

Das **Zielgewicht beträgt 500 g**. Die simulierte Waage zeigt nach dem Tarieren 0 g und nach dem Auflegen des Gewichts 500 g. Fünf Sekunden später ist der Wiegeschritt noch offen. Nach einer Pause bleibt der Messwert erhalten. Erst die Bestätigung führt zum nächsten Programm. Es wartet auf Start, die simulierte Drehzahl ist weiterhin null.

</details>

<details>
<summary>Beobachtungen an Geräten und Stand der Tests</summary>

- **[B2 und C3 · Pro 0.24.0, Connect 0.23](https://headlost.github.io/blog-lidlomix-pro/de/lidlomix-pro-0-24-0.html).** Auf dem B2 empfing Pro Daten von der Steuerung. Bei einem frühen Versuch auf dem C3 lief die Zeit ab, obwohl das Messer stillstand. Später bestätigte eine Person am Gerät, dass der Motor fünf Sekunden lang rührte und dann stoppte.
- **[Gewichtsabfragen am C3](https://headlost.github.io/blog-lidlomix-pro/de/lidlomix-pro-0-24-0.html).** Vor und nach der Änderung wurden jeweils 60 Abstände zwischen Abfragen gemessen. Der Mittelwert sank von 641 auf 120 ms. Mehrere Abfragen können denselben Messwert liefern. Daraus lassen sich weder die Reaktionszeit des Sensors noch die Genauigkeit der Waage ableiten.
- **[USB und Pro 0.33.3, Connect 0.51](https://lidlomixpro.zakai.eu/de/#instalacja).** Für diese Kombination stehen die Ergebnisse an realen Geräten noch aus. Die früheren Beobachtungen gelten für die getesteten Exemplare von B2 und C3. Das Connect-Paket unterstützt den Smart nicht.

</details>

## Beobachtungen melden

Im [Forum](https://headlost.github.io/blog-lidlomix-pro/de/spolecznosc.html) genügen Modell, Versionen von MC, Pro und Connect, Handlung, Erwartung und Ergebnis. Bildschirm und tatsächliches Geräteverhalten bitte getrennt beschreiben. Seriennummern, Kontodaten, Netzwerknamen und QR-Codes weglassen. Berichte über die Diagnose im Testerbereich senden und nicht in öffentlichen GitHub-Issues veröffentlichen.

---

Der Quellcode der App und des Installationsprogramms bleibt privat. Diese Beschreibung legt keine öffentliche API fest.

[← Lidlomix Pro](../README.md) · [Zur Website von Lidlomix Pro](https://lidlomixpro.zakai.eu/de/)
