# Bauanleitung: so ist Kassensturz entstanden

Diese Anleitung zeigt den Weg von der Idee zur fertigen Seite. Sie ist **kein exaktes Protokoll** und kein Rezept, das Du eins zu eins nachkochen musst. Sie soll zeigen, in welcher Reihenfolge man ein solches kleines Werkzeug sinnvoll baut, wenn man es anderen beibringen oder selbst wiederholen will.

Gebaut wurde mit einem KI-Assistenten (Claude Code mit einem Design-Skill), die Bilder kamen aus Gemini im Web. Ein Mensch hat Richtung vorgegeben, Fragen beantwortet und nach jeder Phase freigegeben. Zeitaufwand und Kosten habe ich nicht gemessen und nenne deshalb keine Zahlen.

## Das Bild dazu

Ein Haus beginnst Du nicht mit dem Anstrich. Erst Grundriss, dann Rohbau, dann Fassade, dann Abnahme. Genauso hier:

| Phase | Hausbau-Vergleich | Ergebnis |
|---|---|---|
| 0 Fundament | Grundstück und Bauantrag | Was soll es tun, für wen, was ausdrücklich nicht |
| 1 Rechenkern | Statik | Die Formel, getestet, bevor etwas schön aussieht |
| 2 Richtung | Architekt wählt den Stil | Ein klares Aussehen mit Begründung |
| 3 Bilder | Material bestellen | Hero-Fotos und Logo |
| 4 Bau | Rohbau und Fassade | Die Seite |
| 5 Prüfen | Bauabnahme | Test auf allen Bildschirmgrößen, Gegenprüfung, Doku |
| 6 Paket | Übergabe | README, Lizenz, Vorschaubild |

Nach jeder Phase gab es eine Rückmeldung und erst nach einem „weiter" die nächste. Das hat Fehlentscheidungen früh sichtbar gemacht.

## Phase 0: Fundament

Vor dem ersten Code steht eine Produktbeschreibung (Platform, Zielgruppe, Zweck, Grenzen). Das Wichtigste daran:

- **Für wen?** Geschäftsführung im Mittelstand und Menschen, die das Projekt in 10 Sekunden einordnen müssen.
- **Was nicht?** Kein Backend, keine Konten, keine echten Branchendaten. Alles Beispielwerte und als solche gekennzeichnet.
- **Zahlen kennzeichnen:** gemessen, berechnet oder Annahme. Diese Gewohnheit zieht sich durch das ganze Projekt.

## Phase 1: Rechenkern zuerst

Die Formel ist das Herz. Sie wurde als eigene Datei geschrieben (`core/roi-core.js`), ohne jede Oberfläche:

```
Nettonutzen  = Vorgänge × Minuten ÷ 60 × Stundensatz × Automatisierungsgrad
               − laufende Kosten − Wartung
Break-Even   = Setup ÷ Nettonutzen
```

Dann kam ein **zweiter, unabhängiger Rechner in Python** (`core/roi_core.py`, mit exakten Brüchen statt Kommazahlen). Ein Testskript vergleicht beide: drei Szenarien, die Grenzfälle bei 6 und 14 Monaten, Setup 0, Nettonutzen 0 oder negativ, Automatisierungsgrad 0 und 100, dazu 500 Zufallsfälle. Ergebnis: **510 gültige und 3 ungültige Fälle, 0 Abweichungen**.

Was das beweist und was nicht: Zwei Programme kommen auf dieselben Zahlen. Ob die *Annahmen* (zum Beispiel Wartung als Arbeitszeit) für einen echten Betrieb stimmen, beweist es nicht.

**Warum zuerst?** Wenn die Rechnung später falsch ist, nützt die schönste Seite nichts. Und eine Formel lässt sich testen, ein Gefühl nicht.

## Phase 2: Eine Richtung wählen

Ohne Vorgabe entstehen Seiten, die wie Tausend andere aussehen (cremefarbener Grund, Serifenschrift, Kartenraster). Gegen das „sieht aus wie von der KI" half ein klarer Entscheidungsweg:

1. Das **Material** der Seite festlegen: Hier ist es Zeitungsdruck, Zweifarbdruck, Rasterpunkte.
2. Den **Kerngedanken** in einem Satz sagen: Handarbeit ist grob gerastert, Automatisierung ist sauber.
3. Einen **ersten Bildschirm** festlegen, der den Gedanken zeigt, bevor man etwas liest.
4. Regeln gegen Beliebigkeit: keine Boxen und Trennlinien, der Rechner auf einer ruhigen Fläche ohne Punkte, Text nie auf Punkten.

Die Richtung kam als Auswahl mit mehreren Alternativen, bei der eine Person entschieden hat („Rasterdruck behalten"). Drei Effekte wurden bewusst gewählt (nicht mehr, sonst wird es unruhig): Vorher/Nachher-Regler, Zerfall des Rasters beim Scrollen, Venom-Knopf.

## Phase 3: Bilder aus Gemini

Gebraucht wurden drei Bilder. Die genauen Prompts stehen in [`assets/PROMPTS.md`](../assets/PROMPTS.md).

| Bild | Zweck | Wichtig im Prompt |
|---|---|---|
| Logo | Zeichen für Seite und Favicon | nur Schwarz auf Weiß, keine Schrift, Kreis aus Halbton-Punkten und Vollfläche |
| Hero „vorher" | überfüllter Schreibtisch | Schwarzweiß, obere Bildhälfte leer und hell (dort steht später der Text), keine Personen, keine Logos |
| Hero „nachher" | derselbe Schreibtisch, aufgeräumt | **im selben Chat**, „nimm exakt das Bild von eben, ändere nur den Tisch" |

Gelernt:
- Das „nachher"-Bild muss denselben Ausschnitt haben, sonst springt der Regler. Das klappt, wenn man im selben Chat bleibt und nur das Nötige ändern lässt.
- **Nachprüfen:** Wand und Ecken beider Bilder wurden verglichen (Wand oben im Mittel 0,31 von 255 Abweichung, Ecken pixelgleich) und auf Wasserzeichen geschaut (sichtbar keines). Unsichtbare Markierungen kann man so nicht ausschließen.
- Die Auflösung ist mit 1344 × 756 gering. Auf sehr großen Monitoren ist das Foto weich, durch den Zweifarbdruck fällt es kaum auf.
- Bilder aus KI-Diensten haben eigene Nutzungsbedingungen. Lies sie, bevor Du veröffentlichst.

## Phase 4: Bauen

**Eine einzige HTML-Datei**, damit sie überall läuft (auch per Doppelklick und auf GitHub Pages). Ein kleines Build-Skript (`build.py`) setzt sie aus einer Vorlage zusammen:

- der Rechenkern, die Szenarien und die Schriften werden eingebettet,
- das Logo wird als kleines Bild eingebettet,
- das **Punktraster wird beim Bauen berechnet** (aus dem „vorher"-Foto, 224 × 126 Rasterzellen) und als Daten in die Seite gelegt.

Warum das Raster nicht im Browser aus dem Foto gelesen wird: Beim Öffnen einer Datei direkt von der Festplatte sperrt der Browser das Auslesen von Bildpixeln. Eingebettete Daten umgehen das, und die Seite läuft überall gleich.

Die Effekte im Einzelnen:
- **Regler:** zwei Ebenen übereinander. Links liegt eine Papierfläche mit Punkten darauf, rechts das aufgeräumte Foto im Zweifarbfilter (SVG-Filter, Schwarz, Cyan, Papier). Die Cyan-Punkte liegen leicht versetzt unter den schwarzen, wie bei einem schlecht eingestellten Druck.
- **Zerfall:** Beim Scrollen bekommt jeder Punkt über einen festen Zufallswert (Hash) Richtung, Tempo und Verschwinden. Gezeichnet wird auf einer Leinwand (Canvas), in wenigen Alpha-Stufen für wenig Rechenlast.
- **Venom-Knopf:** mehrere schwarze Kreise hinter dem Knopf, durch einen Weichzeichner-plus-Kontrast-Filter („Goo") zu zäher Masse verschmolzen, die der Maus folgt.
- **Rechner:** liest Werte, ruft den Rechenkern, schreibt den Ergebnisblock neu. Beschriftung der Ampel nie nur durch Farbe.

## Phase 5: Prüfen

Hier wurden die meisten echten Fehler gefunden. Prüfreihenfolge:

1. **Rechnung:** Test gegen die Python-Zweitrechnung nochmal laufen lassen, gegen die gebaute Seite (der eingebettete Kern ist identisch mit der Quelle).
2. **Bildschirmgrößen:** 1280×720, 1424×805, 1920×1080, 2560×1440 und Handy (375 px) als Bild ansehen. Dazu ein Test, dass Schlagzeile und Knopf im ersten Bildschirm liegen und die Seite keinen langen leeren Scroll-Abschnitt hat.
3. **Bedienung:** Mit der Tastatur durch die Seite, Fokus sichtbar? Szenarien wechseln, ungültige Eingaben, leere Felder.
4. **Gegenprüfung durch einen zweiten, unabhängigen Prüfer** (ein zweiter KI-Agent mit anderem Auftrag, nur Lesen). Er hat zehn Punkte gefunden, die ich selbst übersehen hatte.
5. **Dokumentation:** Das Designsystem wurde aus dem fertigen Bau abgeleitet (`DESIGN.md`), nicht aus den Absichten.

### Fehler, die uns passiert sind (und wie sie behoben wurden)

| Fehler | Wie aufgefallen | Behebung |
|---|---|---|
| Punkte lagen über der Schlagzeile | Screenshot bei 1424×805 | Oberes Drittel des Rasters ausgeblendet |
| Vorherige-Szenario-Zeile zeigte das falsche Szenario | Test per Skript | Merkvariable vor dem Neuberechnen setzen |
| Handy: Bildbereich winzig, Tasse fehlte | Screenshot 375 px | Bildhöhe 56 %, Bildausschnitt verschoben |
| Zu langer toter Scroll nach dem Hero | automatischer Test des ersten Bildschirms | Strecke von etwa 130 % auf 58 % der Fensterhöhe gekürzt |
| Regler per Tab erreichbar, obwohl unsichtbar | Reviewer | Elemente werden nach dem Scrollen deaktiviert (`inert`) |
| Fokus bei den Eingabefeldern kaum sichtbar | Reviewer | Rahmen statt nur Farbwechsel |
| Bildschirmleser las bei jedem Tastendruck alles vor | Reviewer | Nur der Ergebnissatz, verzögert |
| PDF: ein Eingabefeld rutschte auf Seite 2 hinter die Fußzeile | PDF-Test mit Chrome ohne Oberfläche | Druckregeln kompakter, Seitenumbruch vor der Erklärung |
| Vorschaubild 1280×640: Untertitel über Punkten | Screenshot beim Paketbau | Text schmaler, Rasterzone nach unten |

Merke: Jeder dieser Fehler war im Quelltext nicht zu sehen. Erst **ansehen** hat ihn gezeigt.

## Phase 6: Paket

README (deutsch, englische Kurzfassung oben, Live-Demo-Link in den ersten Zeilen), Lizenz, `.gitignore`, Vorschaubild 1280×640, Ordner aufräumen (Interne Notizen und Arbeitsordner gehören nicht ins öffentliche Repo).

## Wenn Du es selbst nachbauen oder lehren willst

Eine kurze Checkliste, geordnet:

1. Zweck und Grenzen in 10 Zeilen schreiben („was es nicht tut" gleich mit).
2. Formel getrennt bauen und mit einer zweiten Rechnung gegenprüfen.
3. Ein Material und einen Kerngedanken wählen, bevor Farben und Schriften feststehen.
4. Höchstens drei Effekte. Jeder braucht eine Variante für Handy und für „weniger Bewegung".
5. Bilder erzeugen, aber prüfen (Ausschnitt, Wasserzeichen, Rechte) und die Prompts aufbewahren.
6. Eine Datei bauen, nichts von außen nachladen.
7. Auf mindestens fünf Größen ansehen, mit der Tastatur bedienen, drucken.
8. Einen zweiten Prüfer drüberschauen lassen, der den Bau nicht geschrieben hat.
9. Alles Ungewisse als Annahme kennzeichnen, bevor es veröffentlicht wird.

## Grenzen dieser Anleitung

- Sie fasst zusammen, sie ist kein vollständiges Protokoll.
- Die Annahmen der Formel (Wartung als Arbeitszeit, Ampel-Grenzen 6 und 14 Monate) und die drei Szenarien sind Entscheidungen des Autors.
- Welche Werkzeuge Du nimmst, ist austauschbar. Der Ablauf (Fundament, Rechenkern, Richtung, Material, Bau, Prüfen, Paket) bleibt derselbe.
