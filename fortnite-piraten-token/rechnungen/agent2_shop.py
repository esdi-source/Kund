#!/usr/bin/env python3
"""
Agent 2 - Item-Shop-Daten (Fortnite "Pirate Shop Access" / Piraten-Token)

Alle Rechnungen fuer den Bericht recherche/agent2_itemshop.md.

WICHTIG zur Datenlage (Stand 06.12.2026, ca. 00:40 MEZ):
- Direktabruf von fortnite-api.com, fortnite.gg und epicgames.com war in dieser
  Sitzung NICHT moeglich (Netzwerk-Policy: nur Paket-Registries erlaubt,
  WebFetch -> ENOTFOUND). Es gibt daher KEINE selbst gezaehlten Roh-JSONs aus der API.
- Alle Tageswerte stammen aus WebSearch-Auszuegen der jeweiligen Tracker-Seiten
  (fndb.gg, itemshop.gg, pirateshoptoken.org, metabot.gg, allthings.how ...).
  Sie sind in daten/agent2_rohdaten_websearch.json mit Quelle und Label abgelegt.
- Das Websuche-Kontingent der Sitzung war nach den Abfragen erschoepft; einige
  Tage (3./4.12.) und alle Tage vor November fehlen daher.

Aufruf:  python3 agent2_shop.py
Schreibt: daten/agent2_rohdaten_websearch.json, daten/agent2_ergebnisse.json
"""

import json
import statistics as st
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

BASE = Path(__file__).resolve().parent
DATEN = BASE / "daten"
DATEN.mkdir(exist_ok=True)

BERLIN = ZoneInfo("Europe/Berlin")
UTC = timezone.utc

# ---------------------------------------------------------------------------
# 1) Rohdaten (aus WebSearch-Auszuegen, jeweils mit Quelle)
# ---------------------------------------------------------------------------
SRC = {
    "fndb_hist": ("fndb.gg - Fortnite Item Shop History (Every Tracked Day)",
                  "https://fndb.gg/item-shop/history/"),
    "fndb_cal": ("fndb.gg - Fortnite Item Shop Calendar", "https://fndb.gg/item-shop/calendar/"),
    "fndb_1201": ("fndb.gg - Fortnite Item Shop 1 Dec 2026", "https://fndb.gg/item-shop/2026-12-01/"),
    "fndb_1202": ("fndb.gg - Fortnite Item Shop 2 Dec 2026", "https://fndb.gg/item-shop/2026-12-02/"),
    "fndb_today": ("fndb.gg - Fortnite Item Shop Today 5 December 2026", "https://fndb.gg/item-shop/"),
    "isgg_tracker": ("itemshop.gg - Item Shop Tracker", "https://itemshop.gg/fortnite/tracker"),
    "isgg_1201": ("itemshop.gg - Item Shop December 1, 2026", "https://itemshop.gg/fortnite/2026-12-01"),
    "isgg_hist": ("itemshop.gg - Item Shop History", "https://itemshop.gg/fortnite/history"),
    "isgg_token": ("itemshop.gg - How Much Is the Fortnite Pirate Token Worth?",
                   "https://itemshop.gg/fortnite/pirate-token"),
    "pst_hist": ("pirateshoptoken.org - Item Shop Value History", "https://pirateshoptoken.org/shop-history/"),
    "pst_worth": ("pirateshoptoken.org - Pirate Token Worth", "https://pirateshoptoken.org/pirate-token-worth/"),
    "pst_home": ("pirateshoptoken.org - Today's Free Value", "https://pirateshoptoken.org/"),
    "pst_shop": ("pirateshoptoken.org - Item Shop Today", "https://pirateshoptoken.org/item-shop/"),
    "honest": ("HonestGamers - Pirate Shop Token generator trap",
               "https://www.honestgamers.com/pirateshoptoken/searching-pirate-shop-token-should-not-lead-you-generator-trap"),
    "fnnews": ("fortnitenews.com - Pirate Shop Token Worth, every two weeks since 2017",
               "https://fortnitenews.com/how-much-is-fortnites-pirate-shop-token-worth-every-two-weeks-since-2017-priced/"),
    "fnbr_x": ("X/@FortniteBR - Pirate Shop Token worth",
               "https://x.com/FortniteBR/status/2119023537008574714"),
    "metabot": ("metabot.gg - All Fortnite Skins (2026)", "https://metabot.gg/en/fortnite/skins"),
    "allthings": ("allthings.how - Fortnite item shop today", "https://allthings.how/fortnite-item-shop-today/"),
    "epic_help": ("Epic Games Help - When does Fortnite's Item Shop refresh?",
                  "https://www.epicgames.com/help/en-US/c-202300000001636/c-202300000001721/a202300000017505?lang=en-US"),
    "gr_boundless": ("Gaming Route - Fortnite Boundless Skins", "https://gamingroute.com/fortnite-boundless-skins"),
    "gr_kicks": ("Gaming Route - Get Your Kicks shoes", "https://gamingroute.com/fortnite-get-your-kicks-shoes"),
    "fnbr_1205": ("fnbr.co - December 5th 2026 Item Shop", "https://fnbr.co/shop/december-5-2026"),
    "itemshopgg_today": ("itemshop.gg - Item Shop Today December 5, 2026", "https://itemshop.gg/fortnite"),
    "fn_com": ("fortnite.com - Item Shop", "https://www.fortnite.com/item-shop"),
    "skinrot": ("skinrotation.com - Item Shop today (4.12.)", "https://skinrotation.com/"),
    "fnlk_1": ("X/@FortniteFNLK - Item Shop release dates (Leak)", "https://x.com/FortniteFNLK/status/2128567672677769620"),
    "fnlk_2": ("X/@FortniteFNLK - Item Shop release dates (Leak)", "https://x.com/FortniteFNLK/status/2128965829450690713"),
}


def q(*keys):
    return [{"titel": SRC[k][0], "url": SRC[k][1]} for k in keys]


# Angebote ("offers") pro Shop-Tag laut fndb.gg (Tracker). November vollstaendig.
FNDB_OFFERS = {
    "2026-11-01": 277, "2026-11-02": 312, "2026-11-03": 326, "2026-11-04": 350,
    "2026-11-05": 348, "2026-11-06": 360, "2026-11-07": 348, "2026-11-08": 334,
    "2026-11-09": 326, "2026-11-10": 336, "2026-11-11": 338, "2026-11-12": 309,
    "2026-11-13": 323, "2026-11-14": 318, "2026-11-15": 313, "2026-11-16": 328,
    "2026-11-17": 374, "2026-11-18": 411, "2026-11-19": 425, "2026-11-20": 468,
    "2026-11-21": 367, "2026-11-22": 400, "2026-11-23": 467, "2026-11-24": 490,
    "2026-11-25": 496, "2026-11-26": 550, "2026-11-27": 541, "2026-11-28": 559,
    "2026-11-29": 539, "2026-11-30": 497,
    "2026-12-01": 468, "2026-12-02": 474,
    # 2026-12-03 und 2026-12-04: nicht abrufbar (Suchkontingent erschoepft)
    "2026-12-05": 414,
}
FNDB_SRC = {d: ("fndb_hist" if d.startswith("2026-11") else
                {"2026-12-01": "fndb_1201", "2026-12-02": "fndb_1202", "2026-12-05": "fndb_today"}[d])
            for d in FNDB_OFFERS}

# Zusatzwerte pro Tag (verschiedene Tracker, verschiedene Zaehlweisen!)
EXTRA = {
    "2026-07-26": {"items_allthings": 336, "outfits_allthings": 41, "bundles_allthings": 26,
                   "musiktracks_allthings": 123, "autokarosserien_allthings": 6,
                   "_src": ["allthings"], "_hinweis": "Seitendatum 26.07.2026 laut Suchauszug (Aktualitaet unsicher)"},
    "2026-11-07": {"wert_vbucks_pst": 248900, "_src": ["honest"],
                   "_hinweis": "pirateshoptoken.org-Wert, zitiert von HonestGamers (inkl. Jam Tracks)"},
    "2026-11-09": {"wert_vbucks_pst": 239800, "_src": ["honest"],
                   "_hinweis": "'countable free value' laut HonestGamers"},
    "2026-11-21": {"wert_vbucks_pst": 249600, "wert_ohne_jamtracks_pst": 184600, "jamtracks_vbucks_pst": 65000,
                   "_src": ["pst_shop"]},
    "2026-11-26": {"wert_vbucks_pst": 408000, "_src": ["pst_worth"],
                   "_hinweis": "Spitzentag laut pirateshoptoken.org (seit 3.11.2026 erfasst)"},
    "2026-11-29": {"items_isgg": 544, "_src": ["isgg_hist"],
                   "_hinweis": "itemshop.gg zeigt 544 'NEW'-Items; Zaehlweise weicht von fndb (539) ab"},
    "2026-12-01": {"cosmetics_fndb": 509, "first_ever_fndb": 0, "rueckkehr_30plus_fndb": 0,
                   "billigstes_vbucks": 200, "teuerstes_vbucks": 4500,
                   "items_isgg": 473, "neu_ggue_vortag_isgg": 166,
                   "_src": ["fndb_1201", "isgg_tracker"]},
    "2026-12-05": {"countable_offers_pst": 385, "wert_vbucks_pst": 297900, "jamtracks_vbucks_pst": 65000,
                   "wert_ohne_jamtracks_pst": 232900, "wert_vbucks_isgg": 255000, "skins_metabot": 77,
                   "_src": ["pst_home", "pst_worth", "isgg_token", "metabot"]},
}

# 14-Tage-Bewertungen der Tracker (V-Bucks)
TRACKER_14D = {
    "isgg_aktivierung_heute_5_12": 831000,     # itemshop.gg, Stand 5.12.2026
    "isgg_usd_aktivierung_heute": 9338,
    "isgg_projektion_aktivierung_15_12": 939000,
    "isgg_rekord_20_11_bis_3_12_2026": 970700,
    "isgg_tagesshop_5_12": 255000,
    "fnnews_aktivierung_ca_7_11": 668000,      # Artikel ~28 Tage alt zum Recherchezeitpunkt
    "fnnews_usd": 7500,
    "fnnews_tagesshop_ca_7_11": 205800,
    "fnnews_rekord_23_4_bis_6_5_2026": 785000,
    "fnnews_modellfehler_prozent": 8,
}

# Preisbeispiele fuer Einzel-Outfits (V-Bucks) aus Shop 4./5.12.2026
SKIN_PREISBEISPIELE = [
    ("Boundless-Outfits (9 Stueck, Legendary)", 1800, 9, "gr_boundless"),
    ("Cap'n Hatsune Miku", 1500, 1, "fnbr_1205"),
    ("Scorpius Operative (Shop 4.12.)", 800, 1, "skinrot"),
]

# ---------------------------------------------------------------------------
# 2) Shop-Reset in deutscher Zeit
# ---------------------------------------------------------------------------

def reset_lokal(datum_utc):
    t = datetime(datum_utc.year, datum_utc.month, datum_utc.day, 0, 0, tzinfo=UTC)
    return t.astimezone(BERLIN)


reset_beispiele = {
    "Winter (6.12.2026)": reset_lokal(datetime(2026, 12, 6)).strftime("%d.%m.%Y %H:%M %Z"),
    "Sommer (1.7.2027)": reset_lokal(datetime(2027, 7, 1)).strftime("%d.%m.%Y %H:%M %Z"),
    "Tag nach Zeitumstellung (29.3.2027)": reset_lokal(datetime(2027, 3, 29)).strftime("%d.%m.%Y %H:%M %Z"),
}

# ---------------------------------------------------------------------------
# 3) Fenster des Nutzers: Resets und Shop-Tage
# ---------------------------------------------------------------------------
AKTIVIERUNG = datetime(2026, 12, 5, 19, 25, tzinfo=BERLIN)


def fenster_analyse(start, ende):
    """Liefert Shop-Tage (UTC-Datum) mit Anteil Stunden im Fenster und Anzahl Resets."""
    s_utc, e_utc = start.astimezone(UTC), ende.astimezone(UTC)
    tag = datetime(s_utc.year, s_utc.month, s_utc.day, tzinfo=UTC)
    tage, resets = [], []
    while tag < e_utc:
        nxt = tag + timedelta(days=1)
        a, b = max(tag, s_utc), min(nxt, e_utc)
        if b > a:
            tage.append({
                "shop_tag_utc": tag.strftime("%Y-%m-%d"),
                "verfuegbar_von_mez": a.astimezone(BERLIN).strftime("%d.%m. %H:%M"),
                "verfuegbar_bis_mez": b.astimezone(BERLIN).strftime("%d.%m. %H:%M"),
                "stunden": round((b - a).total_seconds() / 3600, 2),
            })
        if s_utc < nxt <= e_utc and nxt != e_utc:
            resets.append(nxt.astimezone(BERLIN).strftime("%d.%m.%Y %H:%M"))
        tag = nxt
    return {"start_mez": start.strftime("%d.%m.%Y %H:%M"), "ende_mez": ende.astimezone(BERLIN).strftime("%d.%m.%Y %H:%M"),
            "anzahl_shop_tage": len(tage), "volle_shop_tage": sum(1 for t in tage if t["stunden"] >= 23.99),
            "anzahl_resets_im_fenster": len(resets), "resets_mez": resets, "tage": tage}


SZENARIEN_FENSTER = {
    "A_14x24h_bis_19_12_19_25": AKTIVIERUNG + timedelta(days=14),
    "B_Kappung_Ende_15_12_UTC_(16.12._01:00_MEZ)": datetime(2026, 12, 16, 0, 0, tzinfo=UTC).astimezone(BERLIN),
    "C_Kappung_15_12_00:00_MEZ": datetime(2026, 12, 15, 0, 0, tzinfo=BERLIN),
}
fenster = {k: fenster_analyse(AKTIVIERUNG, v) for k, v in SZENARIEN_FENSTER.items()}

# ---------------------------------------------------------------------------
# 4) Statistik der Tagesdaten
# ---------------------------------------------------------------------------
nov = [v for d, v in FNDB_OFFERS.items() if d.startswith("2026-11")]
letzte = [FNDB_OFFERS[d] for d in sorted(FNDB_OFFERS) if d >= "2026-11-22"]
stat = {
    "nov_tage": len(nov),
    "nov_summe_offers": sum(nov),
    "nov_mittel_offers": round(st.mean(nov), 1),
    "nov_median_offers": st.median(nov),
    "nov_min": min(nov), "nov_max": max(nov),
    "nov_1_16_mittel": round(st.mean(nov[:16]), 1),
    "nov_17_30_mittel": round(st.mean(nov[16:]), 1),
    "letzte_12_erfasste_tage_mittel_(22.11.-5.12.,_ohne_3./4.12.)": round(st.mean(letzte), 1),
    "dez_1_2_5_mittel": round(st.mean([468, 474, 414]), 1),
}
# Tageswechsel (Differenz Angebote zum Vortag) - nur fuer lueckenlose Paare
diffs = []
ds = sorted(FNDB_OFFERS)
for a, b in zip(ds, ds[1:]):
    da, db = datetime.fromisoformat(a), datetime.fromisoformat(b)
    if (db - da).days == 1:
        diffs.append({"von": a, "nach": b, "delta_offers": FNDB_OFFERS[b] - FNDB_OFFERS[a]})
stat["netto_aenderung_offers_mittel_abs"] = round(st.mean(abs(x["delta_offers"]) for x in diffs), 1)

# Turnover / Rotation
x = EXTRA["2026-12-01"]
stat["neu_ggue_vortag_anteil_1_12_isgg"] = round(x["neu_ggue_vortag_isgg"] / x["items_isgg"], 3)
stat["cosmetics_pro_offer_1_12_fndb"] = round(x["cosmetics_fndb"] / FNDB_OFFERS["2026-12-01"], 3)

# Wert-Multiplikator 14 Tage / 1 Tag laut Tracker -> implizite taegliche Netto-Neu-Quote (wertgewichtet)
m_isgg = TRACKER_14D["isgg_aktivierung_heute_5_12"] / TRACKER_14D["isgg_tagesshop_5_12"]
m_fnn = TRACKER_14D["fnnews_aktivierung_ca_7_11"] / TRACKER_14D["fnnews_tagesshop_ca_7_11"]
stat["wert_multiplikator_14d_isgg"] = round(m_isgg, 3)
stat["wert_multiplikator_14d_fnnews"] = round(m_fnn, 3)
stat["implizite_neu_quote_wert_isgg"] = round((m_isgg - 1) / 13, 3)
stat["implizite_neu_quote_wert_fnnews"] = round((m_fnn - 1) / 13, 3)
# ohne Jam Tracks (Annahme: 65.000 V-Bucks Jam Tracks im isgg-Tageswert enthalten und weitgehend statisch)
jt = 65000
stat["implizite_neu_quote_wert_ohne_jt_isgg_(Annahme)"] = round(
    ((TRACKER_14D["isgg_aktivierung_heute_5_12"] - jt) / (TRACKER_14D["isgg_tagesshop_5_12"] - jt) - 1) / 13, 3)

# Zusammensetzung und Durchschnittspreise 5.12.
e5 = EXTRA["2026-12-05"]
jt_anzahl = e5["jamtracks_vbucks_pst"] / 500  # Annahme: Jam Track = 500 V-Bucks
zus = {
    "countable_offers_pst": e5["countable_offers_pst"],
    "jamtracks_geschaetzt_(65000/500)": jt_anzahl,
    "jamtracks_anteil_an_offers": round(jt_anzahl / e5["countable_offers_pst"], 3),
    "skins_metabot": e5["skins_metabot"],
    "skins_anteil_an_countable_offers": round(e5["skins_metabot"] / e5["countable_offers_pst"], 3),
    "skins_anteil_an_fndb_offers": round(e5["skins_metabot"] / FNDB_OFFERS["2026-12-05"], 3),
    "sonstige_offers_(rest)": e5["countable_offers_pst"] - jt_anzahl - e5["skins_metabot"],
    "durchschnittspreis_pro_offer_pst": round(e5["wert_vbucks_pst"] / e5["countable_offers_pst"]),
    "durchschnittspreis_pro_offer_ohne_jt_pst": round(e5["wert_ohne_jamtracks_pst"] / (e5["countable_offers_pst"] - jt_anzahl)),
    "durchschnittspreis_pro_offer_isgg_wert_fndb_offers": round(e5["wert_vbucks_isgg"] / FNDB_OFFERS["2026-12-05"]),
}
e7 = EXTRA["2026-07-26"]
zus_juli = {
    "items": e7["items_allthings"],
    "outfit_anteil": round(e7["outfits_allthings"] / e7["items_allthings"], 3),
    "outfit_anteil_ohne_musik": round(e7["outfits_allthings"] / (e7["items_allthings"] - e7["musiktracks_allthings"]), 3),
    "musik_anteil": round(e7["musiktracks_allthings"] / e7["items_allthings"], 3),
    "rest_ohne_outfits_bundles_musik_autos": e7["items_allthings"] - e7["outfits_allthings"] - e7["bundles_allthings"]
    - e7["musiktracks_allthings"] - e7["autokarosserien_allthings"],
}
# Skin-Preis (Stichprobe!)
gew = sum(p * n for _, p, n, _ in SKIN_PREISBEISPIELE) / sum(n for *_, n, _ in [(a, b, c, d) for a, b, c, d in SKIN_PREISBEISPIELE])
ungew = st.mean(p for _, p, _, _ in SKIN_PREISBEISPIELE)
skinpreis = {"stichprobe_n_outfits": sum(n for _, _, n, _ in SKIN_PREISBEISPIELE),
             "mittel_gewichtet": round(gew), "mittel_ungewichtet_preisstufen": round(ungew)}

# Werte pro Tag (pirateshoptoken.org) - Durchschnitt der verfuegbaren Punkte
pst_werte = {d: v["wert_vbucks_pst"] for d, v in EXTRA.items() if "wert_vbucks_pst" in v}
stat["pst_tageswerte_mittel_(5_punkte)"] = round(st.mean(pst_werte.values()))

# ---------------------------------------------------------------------------
# 5) Prognose (SCHAETZUNG)
#    Modell: Jam Tracks ~ statischer Pool (J Stueck, j neue pro Tag);
#    restliche Angebote N' pro Tag, davon Anteil r je weiterem Shop-Tag netto neu
#    (= noch nicht im Fenster gesehen).  Verschiedene Items = J + j*(D-1) + N'*(1+(D-1)*r)
#    Analog fuer Skins (S pro Tag) und Wert (W = Tageswert ohne Jam Tracks).
# ---------------------------------------------------------------------------
PARAM = {
    "niedrig": {"N": 385, "J": 130, "j": 1, "r": 0.18, "r_wert": 0.18, "S": 55, "skinpreis": 1200, "W": 170000, "JT_wert": 65000},
    "mittel":  {"N": 414, "J": 130, "j": 2, "r": 0.23, "r_wert": 0.23, "S": 70, "skinpreis": 1400, "W": 190000, "JT_wert": 65000},
    "hoch":    {"N": 491, "J": 130, "j": 3, "r": 0.28, "r_wert": 0.25, "S": 80, "skinpreis": 1600, "W": 215000, "JT_wert": 65000},
}
PARAM_BEGRUENDUNG = {
    "N": "Angebote/Tag: niedrig = 385 'countable offers' 5.12. (pirateshoptoken.org, dedupliziert); mittel = 414 Angebote 5.12. (fndb.gg); hoch = 491 = Mittel der letzten 12 erfassten Tage 22.11.-5.12. (fndb.gg, inkl. Black-Friday-Spitze)",
    "J": "Jam Tracks im Shop ~130 = 65.000 V-Bucks / 500 V-Bucks (pirateshoptoken.org 5.12.; Preis 500 je Track angenommen); Juli 2026: 123 Musiktracks (allthings.how)",
    "j": "neue Jam Tracks pro Tag: keine Daten -> 1/2/3 angenommen",
    "r": "Netto-Neu-Quote je weiterem Shop-Tag (Items, die im Fenster noch nicht da waren): Obergrenze 0,35 = 166 neue von 473 Items am 1.12. ggue. Vortag (itemshop.gg; enthaelt auch Rueckkehrer); wertgewichtet implizit 0,17 (itemshop.gg & fortnitenews 14d/1d) bzw. ~0,23 ohne Jam Tracks -> 0,18/0,23/0,28",
    "S": "Skins/Tag: 77 am 5.12. (metabot.gg); 41 am 26.7. (allthings.how) -> 55/70/80",
    "skinpreis": "Einzelpreis Outfit: Stichprobe 4./5.12. (800 / 1.500 / 9x1.800) -> 1.200/1.400/1.600",
    "r_wert": "Netto-Neu-Quote wertgewichtet: implizit 0,233 ohne Jam Tracks (itemshop.gg 831.000/255.000, Annahme 65.000 JT statisch); hoch auf 0,25 begrenzt, weil 14-Tage-Rekord 970.700 (20.11.-3.12., Black-Friday-Phase) sonst deutlich ueberschritten wuerde",
    "W": "Tageswert ohne Jam Tracks: itemshop.gg 255.000 - 65.000 = 190.000 (mittel, kalibriert auf 831.000 fuer 14 Tage); pirateshoptoken 232.900 ohne JT; niedrig 170.000 (Shop schrumpft nach Black Friday weiter); hoch 215.000",
}


def prognose(p, D):
    m = 1 + (D - 1) * p["r"]
    n_rest = p["N"] - p["J"]
    items = p["J"] + p["j"] * (D - 1) + n_rest * m
    items_ohne_jt = n_rest * m
    skins = p["S"] * m
    skinwert = skins * p["skinpreis"]
    m_w = 1 + (D - 1) * p["r_wert"]
    wert = p["JT_wert"] + p["j"] * (D - 1) * 500 + p["W"] * m_w
    wert_ohne_jt = p["W"] * m_w
    return {"shop_tage_D": D, "multiplikator": round(m, 2), "multiplikator_wert": round(m_w, 2),
            "verschiedene_items": round(items), "verschiedene_items_ohne_jamtracks": round(items_ohne_jt),
            "verschiedene_skins": round(skins), "skin_wert_vbucks": round(skinwert, -3),
            "gesamtwert_vbucks": round(wert, -3), "gesamtwert_ohne_jamtracks_vbucks": round(wert_ohne_jt, -3)}


# Kalibrierungs-Check gegen itemshop.gg (14 Shop-Tage ab 5.12. -> 831.000)
kalib = prognose(PARAM["mittel"], 14)["gesamtwert_vbucks"]

progn = {}
for fk, fw in fenster.items():
    D = fw["anzahl_shop_tage"]
    progn[fk] = {sz: prognose(p, D) for sz, p in PARAM.items()}

# Tracker-basierte Alternative: itemshop.gg 831.000 (14 Shop-Tage) + 15. Shop-Tag (19.12.)
isgg_plus = TRACKER_14D["isgg_aktivierung_heute_5_12"] + round(0.23 * 190000 + 2 * 500)

# USD-Umrechnung (nur Orientierung): Kurs aus itemshop.gg (831.000 VB = 9.338 USD)
usd_pro_vb_isgg = TRACKER_14D["isgg_usd_aktivierung_heute"] / TRACKER_14D["isgg_aktivierung_heute_5_12"]
usd_pro_vb_pst_min = 2145 / 297900
usd = {sz: {"usd_isgg_kurs": round(v["gesamtwert_vbucks"] * usd_pro_vb_isgg, -1),
            "usd_niedriger_kurs_pst": round(v["gesamtwert_vbucks"] * usd_pro_vb_pst_min, -1)}
       for sz, v in progn["A_14x24h_bis_19_12_19_25"].items()}
usd_B = {sz: {"usd_isgg_kurs": round(v["gesamtwert_vbucks"] * usd_pro_vb_isgg, -1),
              "usd_niedriger_kurs_pst": round(v["gesamtwert_vbucks"] * usd_pro_vb_pst_min, -1)}
         for sz, v in progn["B_Kappung_Ende_15_12_UTC_(16.12._01:00_MEZ)"].items()}

ergebnis = {
    "stand": datetime.now(UTC).astimezone(BERLIN).strftime("%d.%m.%Y %H:%M %Z"),
    "reset_beispiele": reset_beispiele,
    "fenster": fenster,
    "statistik": stat,
    "tageswechsel_offers": diffs,
    "zusammensetzung_5_12": zus,
    "zusammensetzung_26_7": zus_juli,
    "skinpreis_stichprobe": skinpreis,
    "tracker_14d": TRACKER_14D,
    "parameter": PARAM,
    "parameter_begruendung": PARAM_BEGRUENDUNG,
    "kalibrierung_mittel_14_tage_vbucks": kalib,
    "prognose": progn,
    "tracker_basiert_isgg_plus_15_tag": isgg_plus,
    "usd_orientierung_szenario_A": usd,
    "usd_orientierung_szenario_B": usd_B,
    "usd_pro_1000_vbucks": {"isgg": round(usd_pro_vb_isgg * 1000, 2), "pst_min": round(usd_pro_vb_pst_min * 1000, 2)},
}

# Rohdaten-Datei
roh = {
    "hinweis": "Keine API-Rohdaten: fortnite-api.com/fortnite.gg/epicgames.com in dieser Sitzung gesperrt. "
               "Werte aus WebSearch-Auszuegen der genannten Tracker-Seiten, abgerufen 05./06.12.2026.",
    "fndb_offers_pro_tag": [{"datum": d, "offers": v, "label": "TRACKER", "quelle": SRC[FNDB_SRC[d]][1]}
                            for d, v in FNDB_OFFERS.items()],
    "zusatzwerte": {d: {**{k: v for k, v in e.items() if not k.startswith("_")},
                        "quellen": [SRC[s][1] for s in e["_src"]], "hinweis": e.get("_hinweis", "")}
                    for d, e in EXTRA.items()},
    "tracker_14d": TRACKER_14D,
    "skin_preisbeispiele": [{"name": a, "preis": b, "anzahl": c, "quelle": SRC[d][1]} for a, b, c, d in SKIN_PREISBEISPIELE],
}

(DATEN / "agent2_rohdaten_websearch.json").write_text(json.dumps(roh, ensure_ascii=False, indent=2))
(DATEN / "agent2_ergebnisse.json").write_text(json.dumps(ergebnis, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    print(json.dumps({k: ergebnis[k] for k in ["stand", "reset_beispiele", "statistik", "zusammensetzung_5_12",
                                               "zusammensetzung_26_7", "skinpreis_stichprobe",
                                               "kalibrierung_mittel_14_tage_vbucks",
                                               "tracker_basiert_isgg_plus_15_tag", "usd_orientierung_szenario_A", "usd_orientierung_szenario_B",
                                               "usd_pro_1000_vbucks"]}, ensure_ascii=False, indent=1))
    for fk, fw in fenster.items():
        print("\n==", fk, "| Shop-Tage:", fw["anzahl_shop_tage"], "| volle:", fw["volle_shop_tage"],
              "| Resets:", fw["anzahl_resets_im_fenster"], "| Ende:", fw["ende_mez"])
        for t in fw["tage"]:
            print("   ", t)
        for sz, v in progn[fk].items():
            print("  ", sz, v)
