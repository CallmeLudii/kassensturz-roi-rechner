# Kassensturz · ROI-Rechner für KI und Automatisierung

![Kassensturz – Wann rechnet sich deine Automatisierung?](docs/assets/banner.jpg)

**Wann hat sich eine Automatisierung bezahlt gemacht?** Kassensturz berechnet aus sieben Eingaben, wie viel Arbeitszeit frei wird, welche laufenden Kosten anfallen und wann der monatliche Nettonutzen die Einrichtungskosten deckt.

**[Live-Rechner öffnen](https://callmeludii.github.io/kassensturz-roi-rechner/#rechner)** · [Fallstudie](docs/FALLSTUDIE.md) · [Bedienungsanleitung](docs/BEDIENUNG.md) · [Bauanleitung](docs/BAUANLEITUNG.md)

![JavaScript](https://img.shields.io/badge/JavaScript-Rechenkern-141414?logo=javascript&logoColor=F7DF1E) ![Python](https://img.shields.io/badge/Python-Build_%26_Vergleich-00658F?logo=python&logoColor=white) ![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-Live--Demo-0093D0?logo=github&logoColor=white) ![Lizenz](https://img.shields.io/badge/Lizenz-MIT-141414)

*English summary: A browser-based payback calculator for AI and automation projects. It models time savings, maintenance and operating costs, then shows payback and projected net benefit after 12 and 36 months. The three demo scenarios use synthetic inputs.*

## In einer Minute ausprobieren

1. Öffne den [Live-Rechner](https://callmeludii.github.io/kassensturz-roi-rechner/#rechner) und wähle **Rechnungsprüfung**. Die Ampel zeigt **2,7 Monate** bis zum Break-even.
2. Ändere **Wartung und Nachkontrolle** von 30 auf 60 Minuten pro Woche. Bei sonst gleichen Werten sinkt der monatliche Nettonutzen um **97,50 €**. Der Break-even verschiebt sich auf **2,9 Monate**.
3. Öffne **Rechenweg anzeigen**, um die Zahlen nachzuvollziehen. Über **Als PDF speichern** kannst du den Druckdialog des Browsers für die Weitergabe nutzen.

Zum direkten Vergleich kannst du auch **Support-Tickets** oder **Angebotserstellung** auswählen. Für einen Fall ohne Break-even setze den Automatisierungsgrad auf 0 % und lass die laufenden Kosten stehen.

[![Einstieg der Anwendung mit interaktivem Vorher/Nachher-Regler und einem Ergebnis von 2,7 Monaten](docs/assets/vorschau.jpg)](https://callmeludii.github.io/kassensturz-roi-rechner/)

## Was der Rechner für Entscheidungen sichtbar macht

Die drei Beispielszenarien illustrieren unterschiedliche Zeiträume. Die Werte sind synthetisch und eignen sich zum Ausprobieren der Anwendung.

| Beispiel | Freie Stunden pro Monat | Monatlicher Nettonutzen | Break-even | Nach 12 Monaten | Nach 36 Monaten |
|---|---:|---:|---:|---:|---:|
| Rechnungsprüfung | 28 | 1.122,50 € | 2,7 Monate | +10.470 € | +37.410 € |
| Support-Tickets | 40 | 1.105,33 € | 7,2 Monate | +5.264 € | +31.792 € |
| Angebotserstellung | 18 | 685,00 € | 17,5 Monate | −3.780 € | +12.660 € |

Der Vergleich hilft Projektleitung, Prozessverantwortlichen und Management, einen ersten Business Case zu besprechen. Bei der Angebotserstellung zeigt er zum Beispiel, warum die Wahl des Betrachtungszeitraums für die Entscheidung zählt. Welche Eingaben den Ausschlag geben, steht in der [Fallstudie mit Sensitivitätsvergleich](docs/FALLSTUDIE.md).

## So wird gerechnet

| Kennzahl | Berechnung |
|---|---|
| Freie Stunden pro Monat | Vorgänge pro Monat × Minuten je Vorgang × Automatisierungsgrad ÷ 60 |
| Bewertete Zeitersparnis | Freie Stunden × Stundensatz |
| Wartungskosten pro Monat | Wartungsminuten pro Woche × 52 ÷ 12 ÷ 60 × Stundensatz |
| Monatlicher Nettonutzen | Bewertete Zeitersparnis − API-/Hosting-Kosten − Wartungskosten |
| Break-even | Einmalige Einrichtungskosten ÷ monatlicher Nettonutzen, sofern positiv |
| Ergebnis nach 12 oder 36 Monaten | Monatlicher Nettonutzen × Monate − einmalige Einrichtungskosten |

Die Ampel steht bei **bis zu 6 Monaten** auf Grün, bei **über 6 bis einschließlich 14 Monaten** auf Gelb und bei **über 14 Monaten oder ohne Break-even** auf Rot. Die Grenzen sind Projektannahmen. Die Rechnung unterstellt gleichbleibende Monatswerte. Der Nettonutzen bezeichnet den modellierten Gegenwert freier Arbeitszeit nach Kosten. Die Verwendung der frei werdenden Zeit entscheidet darüber, welcher betriebliche Nutzen tatsächlich entsteht.

## Lokal starten und prüfen

Öffne [`index.html`](index.html) aus einer lokalen Kopie des Repos im Browser. Lass den Ordner `assets` daneben liegen, damit das Nachher-Bild geladen wird. Die Berechnung läuft im Browser. Die Anwendung überträgt und speichert keine Eingaben.

Für den Build und den Vergleichstest brauchst du Python 3, Node.js und – für den Build – Pillow:

```bash
python -m pip install Pillow
python build.py
python core/test_vergleich.py
```

| Bestandteil | Inhalt |
|---|---|
| [Oberfläche](src/index.template.html) | Eingabefelder, Ergebnis-Ansicht, Vorher/Nachher-Regler und Drucklayout |
| [JavaScript](core/roi-core.js) und [Python](core/roi_core.py) | Browser-Rechenlogik und unabhängig aufrufbare Referenz |
| [Vergleichstest](core/test_vergleich.py) | Prüft die Übereinstimmung beider Rechenkerne für gültige und ungültige Eingaben |
| [Demodaten](data/branchen_benchmarks.json) | Drei synthetische Szenarien und die projektintern gewählten Ampelgrenzen |
| [Build](build.py) | Erzeugt die veröffentlichte HTML-Seite aus Template, Kern, Beispielen, Schrift und Grafik |
| [Design](DESIGN.md) | Gestaltungsentscheidungen für den Rasterdruck-Look und die interaktiven Zustände |

## Gestaltung und Lizenz

Eigenprojekt von **Erik Rusert-Beck**. Der Code steht unter der [MIT-Lizenz](LICENSE). Das Repo enthält KI-generierte Illustrationen für das Frontend und für die GitHub-Präsentation. Herkunft und Eingaben der Projektmotive sind in [den Asset-Notizen](assets/PROMPTS.md) dokumentiert. Die Schriftdateien stehen jeweils unter der SIL Open Font License. [League Gothic](assets/fonts/OFL-League-Gothic.txt) · [Source Serif 4](assets/fonts/OFL-Source-Serif-4.txt)
