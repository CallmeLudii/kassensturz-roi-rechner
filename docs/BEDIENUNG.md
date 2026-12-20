# Bedienungsanleitung

Kassensturz beantwortet eine Frage: **Ab wann hat sich eine Automatisierung bezahlt gemacht?**
Du brauchst dafür nur ein paar Zahlen aus Deinem Betrieb und etwa eine Minute.

Alles rechnet in Deinem Browser. Es wird nichts gespeichert und nichts gesendet.

## Der Ablauf in drei Schritten

| Schritt | Was Du tust | Alltagsvergleich |
|---|---|---|
| 1 | Szenario wählen oder eigene Werte eintragen | Wie ein Formular auf dem Kassenbon: links die Posten |
| 2 | Ergebnis rechts ablesen | Rechts steht der Gesamtbetrag |
| 3 | Optional: als PDF speichern | Den Bon abheften |

## Der Einstieg (oben auf der Seite)

Du siehst links einen überfüllten Schreibtisch (Handarbeit, als Rasterdruck) und rechts einen aufgeräumten (automatisiert).

- **Regler ziehen:** Fasse die senkrechte Linie mit dem Pfeil-Griff und ziehe sie nach links oder rechts. Du vergleichst so beide Bilder.
- **Per Tastatur:** Mit der Tab-Taste auf den Regler gehen, dann Pfeil links/rechts (kleine Schritte), Umschalt + Pfeil (große Schritte), Pos1 und Ende (ganz an den Rand).
- **Scrollen:** Das Raster zerfällt in Punkte und gibt den Weg zum Rechner frei. Auf dem Handy und bei der Einstellung „weniger Bewegung" im Betriebssystem fehlt dieser Effekt, die Seite scrollt dann normal.
- **Knopf „Jetzt selbst rechnen":** springt zum Rechner. Die Schlagzeile zeigt immer das Ergebnis Deiner aktuellen Eingaben.

## Der Rechner

### Szenarien

Drei Knöpfe füllen alle Felder mit Beispielwerten:

| Szenario | Ergebnis mit den Beispielwerten |
|---|---|
| Rechnungsprüfung | Grün, Break-Even nach 2,7 Monaten |
| Support-Tickets | Gelb, 7,2 Monate |
| Angebotserstellung | Rot, 17,5 Monate |

**Wichtig:** Das sind **erfundene Beispielwerte**, keine Zahlen aus echten Betrieben. Sie zeigen nur, wie der Rechner reagiert. Sobald Du ein Feld änderst, ist kein Szenario mehr gewählt, und die Rechnung gehört Dir.

### Die sieben Felder

| Feld | Was hineingehört | Erlaubt |
|---|---|---|
| Vorgänge pro Monat | Wie oft fällt die Aufgabe im Monat an (z. B. Rechnungen) | 0 bis 10.000.000 |
| Minuten pro Vorgang | Wie lange dauert sie heute von Hand | 0 bis 10.000 |
| Stundensatz | Was kostet eine Arbeitsstunde im Betrieb (€) | 0 bis 10.000 |
| Automatisierungsgrad | Welcher Anteil der Arbeit entfällt tatsächlich (%) | 0 bis 100 |
| Einmaliges Setup | Einrichtung, Entwicklung, Einführung (€) | 0 bis 1.000.000.000 |
| API- und Hosting-Kosten | Laufende Kosten der Lösung pro Monat (€) | 0 bis 100.000.000 |
| Wartung und Nachkontrolle | Minuten pro Woche für Fehler prüfen, Anpassungen, Ausnahmen | 0 bis 10.000 |

**Tipp zum Automatisierungsgrad:** Setze ihn eher niedriger an, als Du hoffst. 100 % heißt, dass nie ein Mensch nachschauen muss. Das trifft selten zu.

Ungültige Eingaben (leer, negativ, über dem Maximum) werden direkt am Feld erklärt. Solange ein Feld ungültig ist, steht rechts „Bitte alle Felder mit einer gültigen Zahl füllen."

### Das Ergebnis lesen

| Teil | Bedeutung |
|---|---|
| Ampel mit Wort und Form | Kreis = Grün, Dreieck = Gelb, Quadrat = Rot. Farbe allein entscheidet nichts. |
| Satz „Nach X Monaten ist das Setup bezahlt" | Der Break-Even: wann die Einsparung das Setup eingeholt hat |
| Gesparte Arbeitszeit | Stunden pro Monat, die entfallen |
| Wert der gesparten Zeit | Diese Stunden mal Stundensatz |
| minus API und Hosting, minus Wartung | Was die Lösung selbst monatlich kostet |
| Nettonutzen pro Monat | Gegenwert der gesparten Zeit nach Abzug der laufenden Kosten |
| Ergebnis nach 12 und 36 Monaten | Modellierter Nettonutzen über den Zeitraum nach Abzug des Setups |

Die Ampel:

| Farbe | Regel |
|---|---|
| Grün | Break-Even bis 6 Monate |
| Gelb | über 6 bis einschließlich 14 Monate |
| Rot | über 14 Monate, oder der Nettonutzen ist null oder negativ („rechnet sich nicht") |

Die Grenzen 6 und 14 Monate sind eine Annahme des Autors, keine Branchennorm. Für Deinen Betrieb können andere Grenzen sinnvoll sein.

**„Rechenweg anzeigen"** klappt eine Zeile auf, in der alle eingesetzten Zahlen stehen. So kannst Du jede Zahl nachrechnen.

### Als PDF speichern

Der Knopf „Als PDF speichern" öffnet den Druckdialog des Browsers. Wähle dort „Als PDF speichern". Das Drucklayout enthält den Rechner mit Ergebnis und Rechenweg sowie die Erklärung der Formel. Die Seitenzahl hängt von Papierformat und Browsereinstellungen ab.

Alternativ öffnest Du die Seite mit dem Zusatz `?print` (zum Beispiel `index.html?print`). Dann fehlt der Einstieg, und der Druckdialog öffnet sich von selbst.

## Typische Fragen

**Warum steht „rechnet sich nicht"?**
Der Nutzen pro Monat ist kleiner als oder gleich den laufenden Kosten einschließlich Wartung. Dann gibt es keinen Break-Even. Der Vergleich erschließt sich am besten, wenn Du die Kosten, den Automatisierungsgrad oder die Zahl der Vorgänge einzeln variierst.

**Was bedeutet „ab dem ersten Monat"?**
Das Setup ist 0 €. Dann kostet die Lösung nur den laufenden Betrieb.

**Kann ich mit Komma eingeben?**
Das hängt vom Browser und der Spracheinstellung ab. Wenn das Feld Dein Komma nicht annimmt, nimm einen Punkt.

**Sind die Zahlen verlässlich?**
Der Rechner rechnet nach einer einfachen Formel genau. Ob die Formel zu Deinem Betrieb passt, entscheidest Du. Er kennt keine Steuern, Förderungen, Schulungen oder Qualitätsverluste und ersetzt keine Beratung. Die Formel steht in der [README](../README.md) und im Abschnitt „So wird gerechnet" auf der Seite.

**Warum sind Bilder und Zeichen KI-erzeugt?**
Das steht in der [README](../README.md) und in [assets/PROMPTS.md](../assets/PROMPTS.md).
