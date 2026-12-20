"""Vergleicht roi-core.js (Node) mit roi_core.py für Szenarien, Grenzfälle und Zufallswerte.
Aufruf: python test_vergleich.py   (Node muss installiert sein)
"""
import json
import math
import random
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
DATEN = HIER.parent / "data" / "branchen_benchmarks.json"
sys.path.insert(0, str(HIER))
import roi_core  # noqa: E402

FELDER = ["vorgaenge_pro_monat", "minuten_pro_vorgang", "stundensatz", "setup_einmalig",
          "kosten_monat", "automatisierungsgrad", "wartung_min_woche"]


def fall(**kw):
    basis = dict(vorgaenge_pro_monat=100, minuten_pro_vorgang=10, stundensatz=50, setup_einmalig=1000,
                 kosten_monat=0, automatisierungsgrad=50, wartung_min_woche=0)
    basis.update(kw)
    return basis


def faelle():
    liste = []
    szen = json.loads(DATEN.read_text(encoding="utf-8"))["szenarien"]
    liste += [("szenario:" + s["id"], s["eingaben"]) for s in szen]
    liste += [
        ("grenze_6_monate", fall(vorgaenge_pro_monat=60, minuten_pro_vorgang=60, stundensatz=100,
                                 automatisierungsgrad=100, setup_einmalig=36000)),  # netto 6000 -> genau 6,0
        ("grenze_14_monate", fall(vorgaenge_pro_monat=60, minuten_pro_vorgang=60, stundensatz=100,
                                  automatisierungsgrad=100, setup_einmalig=84000)),  # genau 14,0
        ("setup_null", fall(setup_einmalig=0)),
        ("netto_null", fall(vorgaenge_pro_monat=0)),
        ("netto_negativ", fall(kosten_monat=99999)),
        ("grad_0", fall(automatisierungsgrad=0)),
        ("grad_100", fall(automatisierungsgrad=100)),
    ]
    rnd = random.Random(20261220)
    for i in range(500):
        liste.append((f"zufall_{i}", dict(
            vorgaenge_pro_monat=rnd.randint(0, 5000), minuten_pro_vorgang=rnd.randint(0, 120),
            stundensatz=rnd.randint(0, 200), setup_einmalig=rnd.randint(0, 100000),
            kosten_monat=rnd.randint(0, 3000), automatisierungsgrad=rnd.randint(0, 100),
            wartung_min_woche=rnd.randint(0, 300))))
    return liste


def js_ergebnisse(eingaben):
    code = ("const k=require(process.argv[1]);const e=JSON.parse(require('fs').readFileSync(0,'utf8'));"
            "console.log(JSON.stringify(e.map(x=>k.berechne(x))))")
    p = subprocess.run(["node", "-e", code, str(HIER / "roi-core.js")], input=json.dumps(eingaben),
                       capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        sys.exit("Node-Fehler: " + p.stderr)
    return json.loads(p.stdout)


def gleich(a, b):
    if a is None or b is None:
        return a is b
    if isinstance(a, str):
        return a == b
    return math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-9)


def main():
    alle = faelle()
    js = js_ergebnisse([e for _, e in alle])
    abweichungen = 0
    for (name, e), r_js in zip(alle, js):
        r_py = roi_core.berechne(e)
        for k, v in r_py.items():
            if not r_js.get("ok") or not gleich(v, r_js[k]):
                abweichungen += 1
                print("ABWEICHUNG", name, k, "py=", v, "js=", r_js.get(k))
    # Ampel-Grenzen und Sonderfälle ausdrücklich prüfen
    sonder = {n: r for (n, _), r in zip(alle, js)}
    erwartet = {"grenze_6_monate": "gruen", "grenze_14_monate": "gelb", "netto_null": "rot",
                "netto_negativ": "rot", "setup_null": "gruen", "grad_0": "rot"}
    for n, farbe in erwartet.items():
        if sonder[n]["ampel"] != farbe:
            abweichungen += 1
            print("AMPEL FALSCH", n, sonder[n]["ampel"], "erwartet", farbe)
    # Eingabeprüfung
    ungueltig = js_ergebnisse([fall(automatisierungsgrad=150), fall(stundensatz=-5), fall(vorgaenge_pro_monat=None)])
    if any(r["ok"] for r in ungueltig):
        abweichungen += 1
        print("EINGABEPRÜFUNG lässt Ungültiges durch")
    print(f"{len(alle)} Fälle + 3 Ungültige geprüft, Abweichungen: {abweichungen}")
    for (n, _), r in zip(alle[:3], js[:3]):
        print(n, "Netto/Monat", round(r["nettonutzen_monat"], 2), "Break-Even", round(r["break_even_monate"], 2),
              r["ampel"])
    sys.exit(1 if abweichungen else 0)


if __name__ == "__main__":
    main()
