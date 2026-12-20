# Fallstudie · Wirtschaftlichkeit einer automatisierten Rechnungsprüfung

**Entscheidungsfrage:** Kann ein Betrieb so viel Zeit bei der Rechnungsprüfung einsparen, dass sich die Einrichtung innerhalb des geplanten Zeitraums amortisiert?

Das Beispiel ist eine Modellrechnung mit synthetischen Zahlen. Es zeigt, wie Kassensturz die Annahmen eines ersten Business Case nachvollziehbar macht. [Beispiel im Live-Rechner öffnen](https://callmeludii.github.io/kassensturz-roi-rechner/#rechner)

## Ausgangslage

Eine Fachabteilung prüft Eingangsrechnungen von Hand. Eine Automatisierung soll Stammdaten und Pflichtangaben vorprüfen. Die Mitarbeitenden übernehmen die Nachkontrolle und klären die Ausnahmen. Für die Kostenbetrachtung werden Einrichtung, laufende Infrastruktur und der wiederkehrende Prüfaufwand getrennt erfasst.

| Annahme | Wert | Bedeutung |
|---|---:|---|
| Vorgänge pro Monat | 400 | Eingangsrechnungen |
| Zeit je Vorgang | 6 Minuten | Aufwand im heutigen Prozess |
| Automatisierungsgrad | 70 % | Modellierter Anteil der bisherigen Bearbeitungszeit, der entfällt |
| Stundensatz | 45 € | Kostenansatz für Arbeitszeit |
| Einrichtung | 3.000 € | Einmaliges Budget für Umsetzung und Einführung |
| API und Hosting | 40 € pro Monat | Laufender Betrieb |
| Wartung und Nachkontrolle | 30 Minuten pro Woche | Aufwand für Ausnahmen und Pflege |

## Ergebnis herleiten

Aus 400 × 6 Minuten entstehen **40 Stunden** monatlicher Aufwand. Bei 70 % Automatisierungsgrad werden davon **28 Stunden** frei. Mit 45 € pro Stunde ergibt sich ein modellierter Gegenwert von **1.260 € pro Monat**. Die Wartung kostet **97,50 €**, API und Hosting **40 €**. Damit verbleiben **1.122,50 € modellierter Nettonutzen pro Monat**.

Bei 3.000 € Einrichtungskosten liegt der Break-even bei **rund 2,7 Monaten**. Nach Abzug der Einrichtung ergibt das Modell **10.470 € nach 12 Monaten** und **37.410 € nach 36 Monaten**.

## Wie stark ändert Wartung das Ergebnis?

Hier bleibt alles außer der Wartungszeit gleich. Die 30 Minuten sind die Ausgangsannahme.

| Wartung pro Woche | Wartungskosten pro Monat | Monatlicher Nettonutzen | Break-even | Ergebnis nach 12 Monaten |
|---|---:|---:|---:|---:|
| 0 min | 0,00 € | 1.220,00 € | 2,5 Monate | 11.640 € |
| 30 min | 97,50 € | 1.122,50 € | 2,7 Monate | 10.470 € |
| 60 min | 195,00 € | 1.025,00 € | 2,9 Monate | 9.300 € |

Verdoppelt sich die Wartung von 30 auf 60 Minuten, sinkt das modellierte 12-Monats-Ergebnis um **1.170 €**. Für einen Pilotversuch sind damit zwei Dinge besonders greifbar: real eingesparte Bearbeitungszeit je Vorgang und der laufende Aufwand für Ausnahmen.

## Einsatzgrenzen des Modells

Das Modell bewertet freie Zeit zum angegebenen Stundensatz und hält Mengen, Preise und Bearbeitungszeiten über die Laufzeit konstant. Steuern, Abzinsung, Hochlauf, Saisonalität und Qualitätseffekte sind außerhalb der Formel. Die Werte eignen sich für Variantenvergleiche und als gemeinsame Diskussionsgrundlage. Die Ampelgrenzen von 6 und 14 Monaten sind Projektannahmen.

[Alle Felder und die PDF-Funktion](BEDIENUNG.md) · [Formel und Quellcode](../README.md#so-wird-gerechnet)
