"""ROI-Kern in Python: unabhängige Zweitrechnung zur Prüfung von roi-core.js.

Formel (Annahme, keine Branchenvorgabe):
  Nettonutzen/Monat = N*M/60*A*S - K_monat - Wartung_min_woche*52/12/60*S
  Break-Even (Monate) = K_einmalig / Nettonutzen   (nur wenn Nettonutzen > 0)
"""
from fractions import Fraction


def berechne(e):
    # Fraction vermeidet Rundungsrauschen; Vergleich mit JS erfolgt mit Toleranz.
    n = Fraction(str(e["vorgaenge_pro_monat"]))
    m = Fraction(str(e["minuten_pro_vorgang"]))
    s = Fraction(str(e["stundensatz"]))
    k1 = Fraction(str(e["setup_einmalig"]))
    km = Fraction(str(e["kosten_monat"]))
    a = Fraction(str(e["automatisierungsgrad"])) / 100
    w = Fraction(str(e["wartung_min_woche"]))

    stunden = n * m / 60 * a
    nutzen = stunden * s
    wartung_std = w * 52 / 12 / 60
    wartung_kosten = wartung_std * s
    netto = nutzen - km - wartung_kosten
    monate = (k1 / netto) if netto > 0 else None

    if monate is None:
        farbe = "rot"
    elif monate <= 6:
        farbe = "gruen"
    elif monate <= 14:
        farbe = "gelb"
    else:
        farbe = "rot"

    return {
        "stunden_gespart_monat": float(stunden),
        "nutzen_monat": float(nutzen),
        "wartung_stunden_monat": float(wartung_std),
        "wartung_kosten_monat": float(wartung_kosten),
        "nettonutzen_monat": float(netto),
        "break_even_monate": None if monate is None else float(monate),
        "ampel": farbe,
        "ergebnis_12_monate": float(netto * 12 - k1),
        "ergebnis_36_monate": float(netto * 36 - k1),
    }
