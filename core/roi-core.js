/* ROI-Kern: reine Rechenlogik, kein DOM. Läuft im Browser und in Node.
 * Wird später unverändert in index.html eingebettet.
 * Formel (Annahme, keine Branchenvorgabe):
 *   Stunden gespart/Monat = N * M / 60 * A
 *   Nutzen/Monat          = Stunden gespart * S
 *   Wartungskosten/Monat  = Wartung_min_woche * 52 / 12 / 60 * S
 *   Nettonutzen/Monat     = Nutzen - K_monat - Wartungskosten
 *   Break-Even (Monate)   = K_einmalig / Nettonutzen   (nur wenn Nettonutzen > 0)
 *   Ampel: <= 6 gruen, <= 14 gelb, sonst rot; ohne Break-Even rot
 */
(function (root) {
  "use strict";

  var FELDER = [
    ["vorgaenge_pro_monat", "Vorgänge pro Monat", 0, 1e7],
    ["minuten_pro_vorgang", "Minuten pro Vorgang", 0, 1e4],
    ["stundensatz", "Stundensatz", 0, 1e4],
    ["setup_einmalig", "Einmaliges Setup", 0, 1e9],
    ["kosten_monat", "API-/Hosting-Kosten pro Monat", 0, 1e8],
    ["automatisierungsgrad", "Automatisierungsgrad in Prozent", 0, 100],
    ["wartung_min_woche", "Wartung in Minuten pro Woche", 0, 1e4]
  ];

  function pruefe(e) {
    var fehler = [];
    FELDER.forEach(function (f) {
      var v = e[f[0]];
      if (typeof v !== "number" || !isFinite(v)) {
        fehler.push({ feld: f[0], text: f[1] + ": bitte eine Zahl eingeben" });
      } else if (v < f[2] || v > f[3]) {
        fehler.push({ feld: f[0], text: f[1] + ": erlaubt sind " + f[2] + " bis " + f[3] });
      }
    });
    return fehler;
  }

  function ampel(monate) {
    if (monate === null) return "rot";
    if (monate <= 6) return "gruen";
    if (monate <= 14) return "gelb";
    return "rot";
  }

  function berechne(e) {
    var fehler = pruefe(e);
    if (fehler.length) return { ok: false, fehler: fehler };

    var a = e.automatisierungsgrad / 100;
    var stundenGespart = e.vorgaenge_pro_monat * e.minuten_pro_vorgang / 60 * a;
    var nutzen = stundenGespart * e.stundensatz;
    var wartungStunden = e.wartung_min_woche * 52 / 12 / 60;
    var wartungKosten = wartungStunden * e.stundensatz;
    var netto = nutzen - e.kosten_monat - wartungKosten;

    var monate = null;
    if (netto > 0) monate = e.setup_einmalig / netto;

    return {
      ok: true,
      stunden_gespart_monat: stundenGespart,
      nutzen_monat: nutzen,
      wartung_stunden_monat: wartungStunden,
      wartung_kosten_monat: wartungKosten,
      nettonutzen_monat: netto,
      break_even_monate: monate,
      ampel: ampel(monate),
      ergebnis_12_monate: netto * 12 - e.setup_einmalig,
      ergebnis_36_monate: netto * 36 - e.setup_einmalig
    };
  }

  var api = { berechne: berechne, pruefe: pruefe, ampel: ampel, FELDER: FELDER };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.RoiKern = api;
})(typeof self !== "undefined" ? self : this);
