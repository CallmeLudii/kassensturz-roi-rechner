"""Baut index.html aus src/index.template.html.

Eingebettet werden:
- core/roi-core.js (Rechenkern, identisch mit dem von test_vergleich.py geprüften)
- data/branchen_benchmarks.json (Szenarien)
- Halbton-Daten aus assets/hero-vorher.jpeg (Raster-Punkte, damit die Seite auch per file:// ohne Canvas-Bildzugriff läuft)
- Logo (freigestellt, PNG) und Favicon als data-URI
- Schriften aus assets/fonts/*.woff2, falls vorhanden

Aufruf: python -I build.py
"""
import base64
import io
import json
import re
from pathlib import Path

from PIL import Image, ImageFilter, ImageOps

HIER = Path(__file__).resolve().parent
COLS, ROWS = 224, 126  # Rasterzellen über 1344 x 756 Bildpunkte (6 Bildpunkte pro Zelle)


def punkte_daten():
    bild = Image.open(HIER / "assets" / "hero-vorher.jpeg").convert("L")
    bild = bild.filter(ImageFilter.UnsharpMask(radius=3, percent=220, threshold=2))  # Kanten der Stapel betonen
    klein = bild.resize((COLS, ROWS), Image.LANCZOS)
    klein = ImageOps.autocontrast(klein, cutoff=1)
    roh = klein.tobytes()
    out = bytearray()
    for idx, lum in enumerate(roh):
        zeile = idx // COLS
        y = zeile / ROWS
        t3 = max(0.0, min(1.0, (y - 0.36) / 0.10))
        frei = t3 * t3 * (3 - 2 * t3)  # oberes Drittel bleibt frei von Punkten: dort steht der Text
        d = 1.0 - lum / 255.0
        d = max(0.0, min(1.0, (d - 0.34) / 0.48))  # Wand und helle Flächen fallen weg (Text bleibt frei), Schatten werden voll
        out.append(int(round((d ** 0.9) * frei * 255)))
    return base64.b64encode(bytes(out)).decode("ascii")


def logo_png(max_px):
    """Schwarz auf Weiß -> schwarz mit Alpha aus der Helligkeit (freigestellt)."""
    g = Image.open(HIER / "assets" / "logo-roh.jpeg").convert("L")
    alpha = g.point(lambda v: 0 if v >= 235 else (255 if v <= 40 else int((235 - v) / 195 * 255)))
    ink = Image.new("RGBA", g.size, (20, 20, 20, 255))
    ink.putalpha(alpha)
    box = alpha.getbbox()
    ink = ink.crop(box)
    s = max(ink.size)
    quad = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    quad.paste(ink, ((s - ink.size[0]) // 2, (s - ink.size[1]) // 2))
    quad = quad.resize((max_px, max_px), Image.LANCZOS)
    return quad


def als_data_uri(img):
    b = io.BytesIO()
    img.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode("ascii")


def schriften_css():
    ordner = HIER / "assets" / "fonts"
    if not ordner.exists():
        return "/* keine Schriften eingebettet */"
    css = []
    # Nur die Latin-Teilmenge (deckt ä ö ü ß € ab); Latin-Ext bleibt als Datei liegen, wird aber nicht eingebettet.
    bekannt = {
        "league-gothic-400-latin": ("League Gothic", "400"),
        "source-serif-4-latin": ("Source Serif 4", "200 900"),  # variable Schrift: eine Datei für alle Gewichte
    }
    for f in sorted(ordner.glob("*.woff2")):
        if f.stem not in bekannt:
            continue
        familie, gewicht = bekannt[f.stem]
        stil = "normal"
        b64 = base64.b64encode(f.read_bytes()).decode("ascii")
        css.append(
            "@font-face{font-family:'%s';font-style:%s;font-weight:%s;font-display:swap;"
            "src:url(data:font/woff2;base64,%s) format('woff2');}" % (familie, stil, gewicht, b64)
        )
    return "\n".join(css) if css else "/* keine Schriften eingebettet */"


def main():
    tpl = (HIER / "src" / "index.template.html").read_text(encoding="utf-8")
    kern = (HIER / "core" / "roi-core.js").read_text(encoding="utf-8")
    daten = json.loads((HIER / "data" / "branchen_benchmarks.json").read_text(encoding="utf-8"))
    ersetze = {
        "/*__ROI_CORE__*/": kern,
        "/*__SCENARIOS__*/": json.dumps(daten, ensure_ascii=False),
        "__DOTS__": punkte_daten(),
        "__DOT_COLS__": str(COLS),
        "__DOT_ROWS__": str(ROWS),
        "__LOGO__": als_data_uri(logo_png(256)),
        "__FAVICON__": als_data_uri(logo_png(64)),
        "/*__FONTS__*/": schriften_css(),
    }
    html = tpl
    for k, v in ersetze.items():
        if k not in html:
            raise SystemExit("Platzhalter fehlt im Template: " + k)
        html = html.replace(k, v)
    rest = re.findall(r"__[A-Z_]+__", html)
    if rest:
        raise SystemExit("Ungefüllte Platzhalter: " + ", ".join(sorted(set(rest))))
    (HIER / "index.html").write_text(html, encoding="utf-8")
    (HIER / "assets" / "logo.png").write_bytes(
        (lambda b: (logo_png(512).save(b, "PNG"), b.getvalue())[1])(io.BytesIO())
    )
    print("index.html geschrieben,", round(len(html) / 1024), "KB")


if __name__ == "__main__":
    main()
