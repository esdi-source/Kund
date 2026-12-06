"""Zentrale Rechnung: führt die Ergebnisse der Agents und der eigenen Live-Daten zusammen.
Ausgabe: daten/konsolidiert.json (Grundlage der HTML-Seite).
Alle Annahmen stehen als Konstanten oben. Aufruf: python3 -I zentral.py
"""
import json, math
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

H = Path(__file__).resolve().parent
BER, UTC = ZoneInfo("Europe/Berlin"), timezone.utc

# ---------- 1. Fenster (Agent 1, 4, 8) ----------
aktiv = datetime(2026, 12, 5, 19, 25, tzinfo=BER)                 # Nutzerangabe "ca. 19:25"
ende_a = (aktiv.astimezone(UTC) + timedelta(days=14)).astimezone(BER)  # 14 x 24 h
ende_konservativ = datetime(2026, 12, 19, 1, 0, tzinfo=BER)        # 14 Shop-Tage inkl. Aktivierungstag
frist_2026 = datetime(2026, 12, 15, 19, 0, tzinfo=ZoneInfo("America/New_York")).astimezone(BER)
resets = []
t = datetime(2026, 12, 6, 1, 0, tzinfo=BER)
while t < ende_a:
    resets.append(t); t += timedelta(days=1)
shop_tage = len(resets) + 1  # + angebrochener Shop vom 5.12.

# ---------- 2. Wert des Fensters ----------
fndb = json.load(open(H / "daten/fndb_archiv_auswertung.json"))["zusammenfassung"]
ISG = {"aktivierung_5_12": 841_000, "heute_sicher": 264_300, "rest_p_lo": 415_000, "rest_p_hi": 918_000,
       "rest_mittel": 577_000, "bester_tag_15_12": 945_000, "rekord": 970_700}  # Stand 06.12. 01:06 (Prüf-Agent), schwankende Prognose
wert = {
    "itemshopgg_mittel": ISG["aktivierung_5_12"],
    "itemshopgg_spanne": [ISG["heute_sicher"] + ISG["rest_p_lo"], ISG["heute_sicher"] + ISG["rest_p_hi"]],
    "fndb_15tage_p10_p50_p90": [fndb["fenster15_wert"][k] for k in ("p10", "p50", "p90")],
    "fndb_15tage_letztes": fndb["fenster15_letztes"]["wert"],
}
# Konsolidierte Spanne (SCHÄTZUNG): niedrig = fndb-P50 der letzten 90 Tage, mittel = itemshop.gg-Prognose,
# hoch = letztes reales 15-Tage-Fenster (Black-Friday-Niveau, 21.11.–5.12.)
WERT_NIEDRIG, WERT_MITTEL, WERT_HOCH = wert["fndb_15tage_p10_p50_p90"][1], ISG["aktivierung_5_12"], wert["fndb_15tage_letztes"]
SKINS = {"p10": fndb["fenster15_verschiedene_outfits"]["p10"], "p50": fndb["fenster15_verschiedene_outfits"]["p50"],
         "letztes": fndb["fenster15_letztes"]["verschiedene_outfits"]}
ITEMS = {"p50": fndb["fenster15_verschiedene_einzel"]["p50"], "letztes": fndb["fenster15_letztes"]["verschiedene_einzel"]}

# ---------- 3. Euro (Agent 3, Preise nach Erhöhung vom 19.03.2026) ----------
PAKETE = [(800, 8.99), (2400, 22.99), (4500, 36.99), (12500, 89.99)]
ct = {vb: round(eur / vb * 100, 3) for vb, eur in PAKETE}
EUR_GROSS, EUR_KLEIN = 89.99 / 12500, 8.99 / 800
def eur(vb, satz): return round(vb * satz)
euro = {f: {"gross": eur(v, EUR_GROSS), "klein": eur(v, EUR_KLEIN)}
        for f, v in (("niedrig", WERT_NIEDRIG), ("mittel", WERT_MITTEL), ("hoch", WERT_HOCH))}
MINDESTLOHN = 13.90
BATTLEPASS_VB = 800
vergleiche = {
    "stunden_mindestlohn_mittel_gross": round(euro["mittel"]["gross"] / MINDESTLOHN),
    "arbeitstage_8h": round(euro["mittel"]["gross"] / MINDESTLOHN / 8),
    "battle_passes": round(WERT_MITTEL / BATTLEPASS_VB),
    "pakete_12500": round(WERT_MITTEL / 12500, 1),
    "vbucks_pro_stunde_fenster": round(WERT_MITTEL / 336),
    "euro_pro_tag_gross": round(euro["mittel"]["gross"] / 14),
}

# ---------- 4. Wahrscheinlichkeiten (Agent 7, nachgerechnet) ----------
P0 = 1 / 137_500
def p_mind(n, k=1.0): return 1 - (1 - k * P0) ** n
wkt = {
    "median_basis": round(math.log(2) / P0), "median_10x": round(math.log(2) / (10 * P0)),
    "typical_gamer_p": round(p_mind(197_180), 4), "nutzer_squad_check": round(p_mind(1680, 10), 4),
}

# ---------- 5. Token-Besitzer (Agent 6, Monte Carlo) ----------
a6 = json.load(open(H / "agent6_ergebnisse.json"))
token = {"hinweis": "Größenordnung einige 100.000; P10–P90 eher zu eng (Prüfung K08)", "gesamt": [376_000, 673_000, 1_215_000], "finale": [97_000, 173_000, 308_000],
         "beebom_26_11_nicht_auffindbar": [13_000, 28_500], "nutzer_rechnung_exakt": round(10e6 * p_mind(1680, 10))}

out = {
    "stand": datetime.now(BER).strftime("%d.%m.%Y %H:%M"),
    "fenster": {"aktivierung": aktiv.isoformat(), "ende_wahrscheinlich": ende_a.isoformat(),
                "ende_konservativ": ende_konservativ.isoformat(), "aktivierungsfrist_2026": frist_2026.isoformat(),
                "resets": len(resets), "shop_tage": shop_tage},
    "wert_vbucks": {"niedrig": WERT_NIEDRIG, "mittel": WERT_MITTEL, "hoch": WERT_HOCH, **wert},
    "skins": SKINS, "items": ITEMS, "cent_pro_vbuck": ct, "euro": euro, "vergleiche": vergleiche,
    "wahrscheinlichkeit": wkt, "token": token,
}
json.dump(out, open(H / "daten/konsolidiert.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
