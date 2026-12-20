---
name: Kassensturz, ROI-Rechner für Automatisierung
description: Zweifarb-Rasterdruck auf Zeitungsgrau, League Gothic und Source Serif 4; ein Rechner, der wie ein gedrucktes Kassensturz wirkt.
colors:
  zeitungsgrau: "#E3E1DA"
  druckschwarz: "#141414"
  cyan: "#0093D0"
  cyan-text: "#00658F"
  nebentext: "#3A3A37"
  ampel-rot: "#E8392B"
  ampel-rot-text: "#B3261E"
  ampel-gruen: "#1F8A4C"
  ampel-gelb: "#E6B800"
typography:
  display:
    fontFamily: "'League Gothic', 'Arial Narrow', Impact, sans-serif"
    fontSize: "clamp(2.75rem, min(6.4vw, 12vh), 9rem)"
    fontWeight: 400
    lineHeight: 0.95
    letterSpacing: "-0.005em"
  headline:
    fontFamily: "'League Gothic', 'Arial Narrow', Impact, sans-serif"
    fontSize: "clamp(2.25rem, 4.6vw, 3.75rem)"
    fontWeight: 400
    lineHeight: 1
  result:
    fontFamily: "'League Gothic', 'Arial Narrow', Impact, sans-serif"
    fontSize: "clamp(2.5rem, 5.2vw, 4.25rem)"
    fontWeight: 400
    lineHeight: 0.98
  title:
    fontFamily: "'League Gothic', 'Arial Narrow', Impact, sans-serif"
    fontSize: "2rem"
    fontWeight: 400
    lineHeight: 1
  label:
    fontFamily: "'League Gothic', 'Arial Narrow', Impact, sans-serif"
    fontSize: "1.5rem"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "0.03em"
  field-value:
    fontFamily: "'League Gothic', 'Arial Narrow', Impact, sans-serif"
    fontSize: "2.375rem"
    fontWeight: 400
    lineHeight: 1.1
    letterSpacing: "0.01em"
  body:
    fontFamily: "'Source Serif 4', Georgia, 'Times New Roman', serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.55
    fontFeature: "tabular-nums lining-nums"
  body-lead:
    fontFamily: "'Source Serif 4', Georgia, 'Times New Roman', serif"
    fontSize: "1.1875rem"
    fontWeight: 400
    lineHeight: 1.55
  body-strong:
    fontFamily: "'Source Serif 4', Georgia, 'Times New Roman', serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.3
  note:
    fontFamily: "'Source Serif 4', Georgia, 'Times New Roman', serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.55
rounded:
  none: "0px"
  pill: "999px"
  round: "50%"
spacing:
  xs: "6px"
  sm: "10px"
  md: "14px"
  lg: "clamp(20px, 4vw, 64px)"
  section: "clamp(56px, 9vw, 120px)"
components:
  button-primary:
    backgroundColor: "{colors.druckschwarz}"
    textColor: "{colors.zeitungsgrau}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "10px 20px 7px"
    height: "44px"
  button-primary-hover:
    backgroundColor: "{colors.cyan-text}"
    textColor: "{colors.zeitungsgrau}"
  button-venom:
    backgroundColor: "{colors.druckschwarz}"
    textColor: "{colors.zeitungsgrau}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 2.4rem"
    height: "3.875rem"
  szenario-chip:
    backgroundColor: "transparent"
    textColor: "{colors.druckschwarz}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "6px 4px 3px"
    height: "44px"
  szenario-chip-aktiv:
    backgroundColor: "{colors.druckschwarz}"
    textColor: "{colors.zeitungsgrau}"
    padding: "6px 14px 3px"
  zahlenfeld:
    backgroundColor: "transparent"
    textColor: "{colors.druckschwarz}"
    typography: "{typography.field-value}"
    rounded: "{rounded.none}"
    padding: "2px 0 3px"
  bildmarke-tag:
    backgroundColor: "{colors.druckschwarz}"
    textColor: "{colors.zeitungsgrau}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "2px 12px 0"
  regler-griff:
    backgroundColor: "{colors.druckschwarz}"
    textColor: "{colors.zeitungsgrau}"
    rounded: "{rounded.round}"
    size: "44px"
---

# Design System: Kassensturz, ROI-Rechner für Automatisierung

Abgeleitet aus `src/index.template.html` (Quelle) und der daraus gebauten `index.html`. Wo Direction Contract und Bau abweichen, gilt der Bau.

## Overview

**Creative North Star: "Das Kassensturz"**

Die Seite wirkt wie ein im Zweifarbdruck gedrucktes Kassensturz: Zeitungsgrau (#E3E1DA) als Papier, Druckschwarz (#141414) als Farbe, ein einziger Sonderton Cyan (#0093D0) wie eine zweite Druckfarbe. Das Material ist Papier und Druckerschwärze, nicht Glas oder Licht. Der Einstieg zeigt dasselbe Bild zweimal: links "Handarbeit" als Rasterpunkte aus dem Schwarzweißfoto, rechts "Automatisiert" als Zweifarb-Duoton des aufgeräumten Fotos. Beim Scrollen zerfällt das Raster in Punkte und gibt den Rechner frei.

Die Dichte ist ruhig und großflächig: sehr große Versalien-Schlagzeilen in League Gothic, ein serifenbetonter Fließtext, viel Papierfläche. Der Rechner selbst ist nüchtern wie ein Formular im Zeitungssatz: Zahlen in der Schlagzeilenschrift, punktierte Linien statt Kästen, Ergebniszeilen mit Punktführung wie in einem Inhaltsverzeichnis.

**Key Characteristics:**
- Drei Farben tragen die Seite (Papier, Druckschwarz, Cyan); Ampelfarben erscheinen nur im Ergebnis.
- Cyan sitzt als Passerversatz neben dem Schwarz der Rasterpunkte (leicht verschoben, 0,9 Deckkraft), nicht als Flächenfarbe.
- Punktierte Linien (3px dotted) sind das durchgehende Linienmotiv: Eingabefelder, Szenario-Wahl, Ergebnis-Führungslinien.
- Keine Rundungen außer dem Reglergriff und dem Venom-Knopf; keine Schlagschatten.
- Alle Zahlen tabellarisch und mit Lining-Ziffern gesetzt.

## Colors

Zweifarbdruck-Palette: ein warmes Papiergrau, ein fast reines Schwarz, ein Cyan als Sonderfarbe, dazu drei Ampelfarben mit festem Zweck.

### Primary
- **Druckschwarz** (#141414): Text, Linien, Knöpfe, Tags, Rasterpunkte, Konturen der Ampelformen.
- **Cyan** (#0093D0): zweite Druckfarbe der Rasterpunkte (Passerversatz) und der Duoton-Mitte im Nachher-Bild; Textauswahl (`::selection`). Nicht für Fließtext.
- **Cyan, Textvariante** (#00658F): für alles Lesbare in Cyan: hervorgehobene Zahl in Schlagzeilen (`.num`), Fokusring (3px), Hover-Fläche des Knopfs, Eingabemarke (Caret).

### Neutral
- **Zeitungsgrau** (#E3E1DA): Seitenhintergrund, Papierfläche, Schrift auf Schwarz, Browser-Themefarbe.
- **Nebentext** (#3A3A37): Hinweise, Hilfetexte, Fußzeile, kleine Erklärungen (nur Schwarzton, kein eigener Farbton).

### Ampel (nur im Ergebnis)
- **Grün** (#1F8A4C, Kreis), **Gelb** (#E6B800, Dreieck), **Rot** (#E8392B, Quadrat): Füllung der Ampelform, jeweils mit 2,5px Druckschwarz-Kontur. Die Farbe wird nie allein getragen: Form und Wort (Grün, Gelb, Rot) stehen dabei.
- **Rot, Textvariante** (#B3261E): Fehlermeldungen, negative Beträge, Unterstrich bei ungültigem Feld.

### Named Rules
**The Zweite-Druckfarbe Rule.** Cyan ist die zweite Druckfarbe, kein Akzent für Flächen. Auf Papier nur als Textvariante (#00658F) oder als Rasterpunkt-Versatz (#0093D0).

**The Ampel-Reserve Rule.** Grün, Gelb und Rot gehören ausschließlich der Break-Even-Ampel und den Fehler- und Minuswerten. Sie färben keine Flächen, Knöpfe oder Überschriften.

## Typography

**Display Font:** League Gothic (mit Arial Narrow, Impact, sans-serif), eingebettet als woff2 (Latin-Teilmenge), nur Gewicht 400
**Body Font:** Source Serif 4 (mit Georgia, Times New Roman, serif), eingebettet als variable woff2 (Gewichte 200 bis 900, Latin-Teilmenge)

**Character:** Eine enge, hohe Schlagzeilenschrift gegen eine ruhige Leseserife, wie Titelzeile und Spalte einer Zeitung. League Gothic trägt Schlagzeilen, Knöpfe, Tags und die Zahlen der Eingabefelder; Source Serif 4 trägt Erklärtext, Beschriftungen und Ergebniszeilen.

### Hierarchy
- **Display** (400, clamp(2.75rem, min(6.4vw, 12vh), 9rem), 0,95): Hero-Schlagzeile; Zeilenlänge bis 16em.
- **Headline** (400, clamp(2.25rem, 4.6vw, 3.75rem), 1): Abschnittstitel `h2`.
- **Result** (400, clamp(2.5rem, 5.2vw, 4.25rem), 0,98): Ergebnissatz im Blatt ("Nach X Monaten ist das Setup bezahlt").
- **Title** (400, 2rem, 1): Unterabschnitte `h3` in "So wird gerechnet".
- **Label** (400, 1.5rem, Laufweite 0,03em, Versalien): Szenario-Wahl, Tags, "Rechenweg anzeigen"; Knöpfe 1,375rem bis 1,625rem mit 0,03em bis 0,04em.
- **Field value** (400, 2,375rem, 1,1): Zahl im Eingabefeld.
- **Body** (400, 1,0625rem, 1,55): Fließtext, tabellarische Lining-Ziffern; Zeilenlänge höchstens 66ch (Lead 56ch).
- **Body strong** (600, 1,0625rem bis 1,25rem): Feldbeschriftungen, Ergebniswerte, Formel, Unterzeile im Hero (1,25rem).
- **Note** (400, 0,9375rem): Hilfetexte, Fehlermeldungen (600), Fußzeile.

Auf Bildschirmen ab 1800px wächst die Basisschrift auf 125 %, ab 2400px auf 150 %.

### Named Rules
**The Zahl-in-Schlagzeile Rule.** Zahlen, die der Leser mitnehmen soll (Break-Even-Dauer, Eingabewerte), stehen in League Gothic; die erklärenden Wörter in Source Serif 4.

**The Versalien-Gothic Rule.** League Gothic erscheint in Versalien nur dort, wo gehandelt oder gewählt wird (Knöpfe, Szenarien, Tags, Ampelwort); Schlagzeilen bleiben in normaler Groß- und Kleinschreibung.

## Layout

Der Inhalt liegt in einer Spalte von höchstens 74rem, seitlicher Rand clamp(20px, 4vw, 64px). Der Hero ist eine Scrollbühne: `.hero` ist 100svh plus 58vh hoch, die Bühne darin klebt oben (sticky, mindestens 560px), der Scrollfortschritt steuert den Rasterzerfall.

Der Rechner ist ein zweispaltiges Raster (Eingaben 1fr, Ergebnisblatt 1,08fr, Abstand clamp(36px, 6vw, 88px)); das Ergebnis klebt oben (sticky, 20px). "So wird gerechnet" ist zweispaltig mit Abstand clamp(28px, 5vw, 72px). Ein Rastersaum aus Punkten (9px-Raster, nach unten ausgeblendet) leitet vom Hero in den Rechner über.

Unter 900px werden Rechner und Erklärung einspaltig, das Ergebnis ist nicht mehr klebend. Unter 700px wird der Hero statisch: Text auf Papier oben, Nachher-Bild nur in der unteren Bildhälfte (56 %), Raster ohne Zerfall, Knopf in voller Breite (höchstens 340px). Bei reduzierter Bewegung gilt dieselbe statische Fassung. Der Druck blendet Kopf, Hero, Rastersaum und Aktionen aus und setzt Papier auf Weiß.

Abstände sind überwiegend fließend (clamp) und nach Abschnittsrhythmus gestaffelt: Feldabstand clamp(20px, 2.6vw, 30px), Abschnittsabstand unten clamp(56px, 9vw, 120px). Kleine feste Schritte: 6px, 10px, 14px.

## Elevation & Depth

Flach. Es gibt keine Schlagschatten und keine Hintergrundunschärfe; Tiefe entsteht durch Schwarzflächen auf Papier, die Überlagerung der zwei Bildhälften (Papierfläche über dem Bild, Rasterpunkte darüber) und die Passer-Verschiebung von Cyan gegen Schwarz. Einzige Hervorhebung für Fokus am Reglergriff ist ein doppelter Ring in Papierfarbe und Textcyan (`0 0 0 3px` und `0 0 0 6px`, ohne Weichzeichnung).

### Named Rules
**The Papier-Flach Rule.** Flächen sind flach; Zustände werden über Farbtausch (Papier gegen Schwarz, Schwarz gegen Textcyan), Linienstärke und Bewegung gezeigt, nicht über Schatten.

## Shapes

Eckig, wie Satz und Druckplatte: Knöpfe, Szenario-Wahl, Tags, Eingabefelder und das Ergebnisblatt haben keine Rundung (0). Rund sind nur zwei Dinge, die ein Material haben: der Griff des Vergleichsreglers (Kreis, 44px) und der Venom-Knopf (Pille mit zäh ineinanderfließenden Tropfen, Gooey-Filter). Linien sind 3px dotted (Felder, Szenarien, Führungslinien) oder 4px durchgezogen (Reglerlinie). Ampelformen unterscheiden sich durch Geometrie: Kreis, Dreieck, Quadrat, jeweils 30px mit 2,5px Kontur. Pfeile und Symbole sind eckige SVG-Striche (2,4px, quadratische Enden).

## Components

### Buttons
- **Shape:** eckig (0), Mindesthöhe 44px.
- **Primary** (`Als PDF speichern`): Druckschwarz mit Papierschrift, Label-Schrift 1,375rem Versalien, Innenabstand 10px 20px 7px (die 3px weniger unten gleichen die Versalienhöhe der Gothic aus).
- **Hover / Active:** Fläche wechselt zu Textcyan (#00658F) in 0,2s; beim Drücken 1px nach unten.
- **Fokus:** 3px Ring in Textcyan, 3px Abstand.

### Venom-Knopf (Signatur)
Der Einstiegsknopf "Jetzt selbst rechnen" (Höhe 3,875rem, Gothic 1,625rem Versalien) besteht aus einer Pille und vier Tropfen, die über einen Gooey-Filter verschmelzen. Die Tropfen pulsieren (Skalierung 0,85 bis 1,2, 2,3s bis 3,2s) und folgen dem Zeiger gestaffelt. Bei reduzierter Bewegung stehen sie still.

### Szenario-Wahl (Chips)
Text auf Papier mit punktiertem Unterstrich (3px dotted). Aktiv (`aria-pressed`): Druckschwarz-Fläche, Papierschrift, volle Linie, mehr Innenabstand (6px 14px 3px). Hover: 8 % Schwarz als Tönung.

### Eingabefelder
Zahl in Gothic 2,375rem direkt auf Papier, nur punktierte Unterlinie (3px), daneben die Einheit in Serif; darunter Hilfetext, darunter Fehlermeldung (Textrot, fett). Fokus: 3px Textcyan-Ring mit 4px Abstand und 12 % Cyan-Tönung. Ungültig: Unterlinie in Textrot (#B3261E), Meldung nur zusätzlich zur Farbe als Text.

### Ergebnisblatt
Ampelform mit Wort, Ampelsatz, großer Ergebnissatz mit Textcyan-Zahl, dann Zeilen mit Führungspunkten (dt, Punktlinie bei 50 % Deckkraft, dd rechtsbündig). Summenzeile größer und fett (1,25rem, 700). Das Blatt "legt" sich bei Szenariowechsel (0,7s, 22px nach oben und 0,7 Grad gedreht) und bleibt bei reduzierter Bewegung ruhig.

### Vergleichsregler und Tags
Senkrechte 4px Schwarzlinie mit rundem Griff (44px, Schwarz, Pfeile in Papierfarbe), per Zeiger und Tastatur bedienbar (Pfeile 4 %, mit Umschalt 15 %, Pos1/Ende). Die Tags "Handarbeit" und "Automatisiert" sind Schwarzbalken mit Papierschrift in Gothic 1,5rem Versalien.

### Navigation
Es gibt keine Navigation; der Kopf ist nur Zeichen (34px) und Wortmarke "Kassensturz" (Gothic 1,75rem), absolut über dem Hero.

## Bildmaterial und Herkunft

Alle drei Bilddateien sind KI-generiert: erzeugt am 2026-12-20 in der Gemini-Webapp (Modus Bilder, Oberfläche nannte "Nano Banana 3"), ohne sichtbares Wasserzeichen heruntergeladen. Die Prompts stehen in `assets/PROMPTS.md`. Die Fußzeile der Seite weist die KI-Herkunft von Bild und Zeichen aus.

- `assets/hero-vorher.jpeg` (16:9, 1344 x 756): Schwarzweißfoto des überfüllten Schreibtischs. Wird nicht als Bild angezeigt: `build.py` rechnet daraus das Halbtonraster (224 x 126 Zellen, 6 Bildpunkte pro Zelle; Kantenbetonung, Autokontrast, oberes Drittel punktfrei für die Schlagzeile) und bettet es als Base64-Daten in `index.html` ein. Das Canvas zeichnet daraus Schwarz- und Cyan-Punkte (Radius nach Helligkeit, versetzte Zeilen).
- `assets/hero-nachher.jpeg` (16:9, 1344 x 756): derselbe Ausschnitt mit aufgeräumtem Tisch. Wird als Bild gezeigt, im Browser durch den SVG-Filter `duo` in Druckschwarz, Cyan und Papier umgefärbt (Zweifarbdruck-Anmutung).
- `assets/logo-roh.jpeg` (1:1): Logo-Zeichen, Kreis mit Rasterhälfte links und Vollfläche rechts. `build.py` stellt es über die Helligkeit frei, färbt es druckschwarz und bettet es als Zeichen (256 px) und Favicon (64 px) ein. `assets/logo.png` (512 px) entsteht beim Bau.

## Do's and Don'ts

### Do:
- **Do** Papier (#E3E1DA) und Druckschwarz (#141414) als Grundpaar nutzen; Cyan nur als zweite Druckfarbe (Rasterversatz) oder als Textvariante #00658F für lesbare Hervorhebungen.
- **Do** Schlagzeilen, Zahlen, Knöpfe und Tags in League Gothic setzen, Erklärtext in Source Serif 4 mit höchstens 66ch Zeilenlänge.
- **Do** Linien als 3px punktierte Linie ziehen, Ecken eckig lassen (0).
- **Do** Zustände über Farbtausch und Linie zeigen (Papier gegen Schwarz, Schwarz gegen #00658F), Ziele mindestens 44px hoch.
- **Do** Ampelzustände immer als Form plus Wort plus Farbe ausgeben.
- **Do** Bewegung bei `prefers-reduced-motion` abschalten und den Hero statisch zeigen.
- **Do** Bildmaterial mit KI-Herkunft kennzeichnen und die Prompts in `assets/PROMPTS.md` fortschreiben.

### Don't:
- **Don't** reines Cyan (#0093D0) für Fließtext oder kleine Schrift verwenden; dafür gilt #00658F.
- **Don't** Ampelfarben für Flächen, Knöpfe oder Dekoration einsetzen.
- **Don't** Schlagschatten, Weichzeichner-Hintergründe oder Verläufe als Tiefe nutzen.
- **Don't** Rasterpunkte über die Schlagzeile legen; das obere Drittel des Rasters bleibt frei.
- **Don't** `hero-nachher.jpeg` ungefiltert zeigen; es läuft durch den Duoton-Filter.

## Nicht übernommen (Befunde am Bau)

Diese Punkte trägt der Bau, sie sind aber keine Regeln für neue Flächen:
- Farbwerte sind an mehreren Stellen als Literale statt als Variablen gesetzt (Ampelfüllungen und Punktfarben in JavaScript, #3A3A37 mehrfach in CSS, Duoton-Werte im SVG-Filter); neue Arbeit nutzt die Tokens oben.
- Das Szenario-Chip-Raster und die festen Höhen (3,875rem, 44px) sind für den Bildschirm gebaut; nicht für alle Breiten geprüft (Review-Bilder liegen in `.impeccable/review/`).
