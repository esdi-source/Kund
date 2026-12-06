"""Unabhängige Prüfrechnungen des Prüf-Agenten (Piraten-Token, Stand 06.12.2026 ~01:10 MEZ).
Ruft KEINE der vorhandenen Scripts auf; liest nur deren Ergebnis-JSONs zum Vergleich.

Aufruf (Rohdaten sind unvertrauenswürdige Downloads -> python3 -I):
  python3 -I pruefung.py <fndb_ordner> <itemshop_alt.html> <itemshop_neu.html> <status_incidents.json> <status_maint.json> <ausgabe.json>
"""
import html, json, math, os, re, statistics, sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

H = Path(__file__).resolve().parent
BER, NY, UTC = ZoneInfo("Europe/Berlin"), ZoneInfo("America/New_York"), timezone.utc
fndb_dir, isg_alt, isg_neu, st_inc, st_mnt, ausgabe = sys.argv[1:7]
R = {}  # Ergebnisse


def ber(dt):
    return dt.astimezone(BER).strftime("%a %d.%m.%Y %H:%M MEZ")


# ---------------------------------------------------------------- A. Zeiten
aktiv = datetime(2026, 12, 5, 19, 25, tzinfo=BER)
z = {
    "frist_7pm_et": ber(datetime(2026, 12, 15, 19, 0, tzinfo=NY)),
    "frist_6pm_gmt-6": ber(datetime(2026, 12, 15, 18, 0, tzinfo=timezone(timedelta(hours=-6)))),
    "ende_14x24h": ber(aktiv + timedelta(hours=336)),
    "ende_14x24h_utc_weg": ber((aktiv.astimezone(UTC) + timedelta(days=14))),
    "hope_stichtag_20utc": ber(datetime(2026, 12, 5, 20, 0, tzinfo=UTC)),
    "hope_puffer_min": (datetime(2026, 12, 5, 20, 0, tzinfo=UTC) - aktiv).total_seconds() / 60,
    "hope_72h_spaetestens": ber(aktiv + timedelta(hours=72)),
    "finale_start_11_20_et": ber(datetime(2026, 12, 5, 11, 20, tzinfo=NY)),
    "finale_ende_13_20_et": ber(datetime(2026, 12, 5, 13, 20, tzinfo=NY)),
    "boost3x_4_12_18et": ber(datetime(2026, 12, 4, 18, 0, tzinfo=NY)),
    "boost3x_4_12_21et": ber(datetime(2026, 12, 4, 21, 0, tzinfo=NY)),
    "th_7_11_21et": ber(datetime(2026, 11, 7, 21, 0, tzinfo=NY)),
    "th_7_11_14et": ber(datetime(2026, 11, 7, 14, 0, tzinfo=NY)),
    "letzte_akt_plus14": ber(datetime(2026, 12, 15, 19, 0, tzinfo=NY) + timedelta(days=14)),
    "lil_uzi_outdate_12_12_2359utc": ber(datetime(2026, 12, 12, 23, 59, tzinfo=UTC)),
    "ddlc_outdate_9_12_2359utc": ber(datetime(2026, 12, 9, 23, 59, tzinfo=UTC)),
    "miku_outdate_14_12_2359utc": ber(datetime(2026, 12, 14, 23, 59, tzinfo=UTC)),
    "resets_im_fenster": sum(1 for d in range(1, 20)
                              if aktiv < datetime(2026, 12, 5 + d, 1, 0, tzinfo=BER) < aktiv + timedelta(days=14)
                              if 5 + d <= 31),
}
# Epic-Statusseite (unvertrauenswürdiger Download, nur Zeitstempel gelesen)
inc = json.load(open(st_inc))["incidents"]
a512 = [i for i in inc if i["created_at"].startswith("2026-12-05")]
if a512:
    s = datetime.fromisoformat(a512[0]["created_at"].replace("Z", "+00:00"))
    e = datetime.fromisoformat(a512[0]["resolved_at"].replace("Z", "+00:00"))
    z["ausfall_5_12"] = {"name": a512[0]["name"], "von": ber(s), "bis": ber(e), "minuten": round((e - s).total_seconds() / 60, 1)}
a1811 = [i for i in inc if i["created_at"].startswith("2026-11-18")]
if a1811:
    s = datetime.fromisoformat(a1811[0]["created_at"].replace("Z", "+00:00"))
    e = datetime.fromisoformat(a1811[0]["resolved_at"].replace("Z", "+00:00"))
    z["ausfall_18_11_min"] = round((e - s).total_seconds() / 60, 1)
mnt = json.load(open(st_mnt))["scheduled_maintenances"]
for m in mnt:
    if "v44.00" in m["name"] or "v43.00" in m["name"]:
        z[m["name"]] = [ber(datetime.fromisoformat(m["scheduled_for"].replace("Z", "+00:00"))),
                        ber(datetime.fromisoformat(m["scheduled_until"].replace("Z", "+00:00")))]
R["zeiten"] = z

# ---------------------------------------------------------------- B. Wahrscheinlichkeiten
P_BASIS, P_10X = 1 / 137_500, 1 / 13_750


def p_mind(n, p):
    return -math.expm1(n * math.log1p(-p))          # 1-(1-p)^n numerisch stabil


def n_fuer(q, p):
    return math.ceil(math.log1p(-q) / math.log1p(-p))


tab = {}
for name, p in (("1:137500", P_BASIS), ("1:13750", P_10X)):
    tab[name] = {
        "erwartung_1_durch_p": round(1 / p), "median_exakt": n_fuer(0.5, p), "median_ln2_p": round(math.log(2) / p),
        "N10": n_fuer(.1, p), "N90": n_fuer(.9, p), "N99": n_fuer(.99, p),
        "P_nach_N": {n: round(100 * p_mind(n, p), 3) for n in (100, 500, 1000, 5000, 10000, 50000, 100000, 197000, 500000)},
    }
tg = {n: {"P_basis_%": round(100 * p_mind(n, P_BASIS), 2), "P_kein_%": round(100 * (1 - p_mind(n, P_BASIS)), 2),
          "lambda": round(n * P_BASIS, 3)} for n in (196_880, 197_180)}
tg["4x197180_P_kein_%"] = round(100 * (1 - p_mind(4 * 197_180, P_BASIS)), 2)
tg["1zu700000_P_%"] = round(100 * p_mind(197_180, 1 / 700_000), 2)
# Likelihood-Verhältnis und exaktes 95-%-KI (geometrisch, erste Erfolgskiste k)
k = 197_180
lr = (P_BASIS * (1 - P_BASIS) ** (k - 1)) / ((1 / 700_000) * (1 - 1 / 700_000) ** (k - 1))
p_hi = -math.log(0.025) / (k - 1); p_lo = -math.log1p(-0.025) / k
tg["likelihood_ratio_137500_vs_700000"] = round(lr, 3)
tg["ki95_1_zu"] = [round(1 / p_hi), round(1 / p_lo)]
tg["raten"] = {"1.-13.11._pro_tag": round(97_000 / 12.5), "13.11.-2.12._pro_tag": round((197_180 - 97_000) / 19),
               "65000_in_80h_pro_h": round(65_000 / 80)}
R["wahrscheinlichkeiten"] = tab
R["typical_gamer"] = tg

# ---------------------------------------------------------------- C. Nutzerrechnung
pro_kopf = 35 / 10 * 120
squad = 4 * pro_kopf
P_sq = p_mind(squad, P_10X)
nutzer = {
    "kisten_pro_kopf": pro_kopf, "kisten_squad": squad,
    "lambda_linear": round(squad * P_10X, 4), "P_exakt": round(P_sq, 4), "jeder_x_te": round(1 / P_sq, 2),
    "x10Mio_exakt": round(10e6 * P_sq), "x10Mio_linear": round(10e6 * squad * P_10X),
    # Kontrollrechnungen
    "erwartete_FUNDE_bei_10Mio": round(10e6 * pro_kopf * P_10X),      # Kisten aller Spieler x p
    "empfaenger_linear_4er": round(10e6 * pro_kopf * P_10X * 4),
    "falls_35_pro_SQUAD_gemeint": round(10e6 * p_mind(pro_kopf, P_10X)),
    "P_ein_Spieler_solo_420": round(p_mind(pro_kopf, P_10X), 4),
}
R["nutzerrechnung"] = nutzer

# ---------------------------------------------------------------- D. Euro / Vergleiche (gegen konsolidiert.json)
K = json.load(open(H / "daten/konsolidiert.json"))
G, KL = 89.99 / 12500, 8.99 / 800
w = K["wert_vbucks"]
eur = {f: {"gross": round(w[f] * G, 2), "klein": round(w[f] * KL, 2)} for f in ("niedrig", "mittel", "hoch")}
diff = {f: {t: round(eur[f][t] - K["euro"][f][t], 2) for t in ("gross", "klein")} for f in eur}
ct = {vb: round(e / vb * 100, 3) for vb, e in ((800, 8.99), (2400, 22.99), (4500, 36.99), (12500, 89.99))}
verg = {
    "stunden_ml": w["mittel"] * G / 13.90, "tage_8h": w["mittel"] * G / 13.90 / 8,
    "bp_800": w["mittel"] / 800, "bp_falls_950": w["mittel"] / 950, "pakete": w["mittel"] / 12500,
    "vb_pro_h": w["mittel"] / 336, "eur_pro_tag": w["mittel"] * G / 14,
    "spanne_isg": [264_300 + 419_000, 264_300 + 932_000],
}
R["euro"] = {"eigen": eur, "abweichung_zu_konsolidiert": diff, "cent_pro_vb": ct,
             "vergleiche": {k_: (round(v, 2) if isinstance(v, float) else v) for k_, v in verg.items()},
             "konsolidiert_vergleiche": K["vergleiche"]}


# ---------------------------------------------------------------- E. itemshop.gg aus Rohdaten
def text(p):
    t = open(p, encoding="utf-8", errors="replace").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))


isg = {}
for lab, p in (("roh_5_12_23_45", isg_alt), ("frisch_6_12_01_06", isg_neu)):
    t = text(p)
    g = lambda rx: (re.search(rx, t).group(1) if re.search(rx, t) else None)
    isg[lab] = {
        "aktivierung_heute": g(r"~([\d,]+) V-Bucks of free Item Shop over 14 days"),
        "heute_sicher": g(r"([\d,]+) certain: the (\d+) items"),
        "rest_spanne": g(r"likely ([\d]+ k– ?[\d]+ k)"),
        "rekord": g(r"→ ([\d,]+) ≈ \$[\d,]+ Best 14 days ever"),
        "rekord_zeitraum": g(r"Best 14 days ever · ([A-Za-z]+ \d+ – [A-Za-z]+ \d+, \d{4})"),
        "bester_tag": g(r"Best day to activate (\w+, \w+ \d+) the last day allowed ~([\d,]+)"),
        "bester_tag_wert": g(r"the last day allowed ~([\d,]+) over"),
        "bundles_nicht_im_wert": "counted by number but not in the total" in t,
    }
R["itemshop_gg"] = isg

# ---------------------------------------------------------------- F. fndb.gg-Archiv, eigene Nachzählung
KARTE = '<div class="relative flex flex-col gap-2">'


def fndb_tag(pfad):
    t = open(pfad, encoding="utf-8", errors="replace").read()
    kopf = dict(re.findall(r'<dt class="label">([^<]+)</dt><dd[^>]*>([^<]+)</dd>', t))
    if '<div class="flex flex-col gap-10">' not in t:
        return None, kopf
    body = t.split('<div class="flex flex-col gap-10">', 1)[1].split("Other days", 1)[0]
    karten = []
    for c in body.split(KARTE)[1:]:
        img = re.search(r'<img src="([^"]+)"', c)
        href = re.search(r'href="(/[^"]+/)"', c)
        nm = re.search(r'leading-tight">([^<]*)<', c)
        lb = re.search(r'class="label mt-1 truncate">([^<]*)<', c)
        pr = re.search(r'text-vbucks">([\d,]+)<', c)
        nm = html.unescape(nm.group(1)) if nm else "?"
        lb = html.unescape(lb.group(1)) if lb else "?"
        img = img.group(1) if img else ""
        n_it = re.fullmatch(r"(\d+) items", lb)
        if "/tracks/" in img:
            typ = "jam"
        elif n_it and int(n_it.group(1)) >= 3:
            typ = "bundle"
        elif (href and href.group(1).startswith("/skin/")) or lb == "Outfit":
            typ = "outfit"
        else:
            typ = "sonst"
        key = href.group(1) if href else f"{typ}|{nm}"
        karten.append((key, typ, int(pr.group(1).replace(",", "")) if pr else 0, nm, lb))
    return karten, kopf


tage = sorted(f[:-5] for f in os.listdir(fndb_dir) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.html", f))
daten, kopfcheck = {}, []
for tg_ in tage:
    k_, kopf = fndb_tag(os.path.join(fndb_dir, tg_ + ".html"))
    if k_:
        daten[tg_] = k_
        kopfcheck.append((tg_, len(k_), int(kopf.get("Offers", "0").replace(",", "") or 0)))


def fenster_wert(tagesliste):
    preis, typen, outfits = {}, {}, set()
    for t_ in tagesliste:
        for key, typ, pr, nm, lb in daten[t_]:
            if typ == "bundle":
                continue
            preis.setdefault(key, pr); typen.setdefault(key, typ)
            if typ == "outfit":
                outfits.add(key)
    return {"einzel": len(preis), "outfits": len(outfits), "wert": sum(preis.values()),
            "wert_ohne_jam": sum(v for k2, v in preis.items() if typen[k2] != "jam"),
            "wert_outfits": sum(v for k2, v in preis.items() if typen[k2] == "outfit")}


ordered = sorted(daten)
d0 = datetime.fromisoformat(ordered[0]).date()
lueckenlos = all((datetime.fromisoformat(ordered[i + 1]).date() - datetime.fromisoformat(ordered[i]).date()).days == 1
                 for i in range(len(ordered) - 1))
stich = [t_ for t_ in ordered if "2026-11-21" <= t_ <= "2026-12-05"]
f_alle = [fenster_wert(ordered[i:i + 15]) for i in range(len(ordered) - 14)]
f_ab_0911 = [fenster_wert(ordered[i:i + 15]) for i in range(len(ordered) - 14) if ordered[i] >= "2026-09-11"]


def q(xs, p):
    xs = sorted(xs); i = p * (len(xs) - 1); lo = int(i); hi = min(lo + 1, len(xs) - 1)
    return round(xs[lo] + (xs[hi] - xs[lo]) * (i - lo))


orig = json.load(open(H / "daten/fndb_archiv_auswertung.json"))["zusammenfassung"]
R["fndb"] = {
    "dateien": len(tage), "tage_mit_karten": len(daten), "von": ordered[0], "bis": ordered[-1], "lueckenlos": lueckenlos,
    "karten_gleich_kopf_offers": all(a == b for _, a, b in kopfcheck),
    "stichprobe_21_11_bis_5_12": {"tage": len(stich), **fenster_wert(stich)},
    "original_letztes_fenster": orig["fenster15_letztes"],
    "eigene_quantile_ab_11_09": {f: [q([x[f] for x in f_ab_0911], p) for p in (.1, .5, .9)] for f in ("wert", "outfits", "einzel")},
    "eigene_quantile_alle_92_tage": {f: [q([x[f] for x in f_alle], p) for p in (.1, .5, .9)] for f in ("wert", "outfits", "einzel")},
    "original_quantile": {"wert": [orig["fenster15_wert"][k2] for k2 in ("p10", "p50", "p90")],
                          "outfits": [orig["fenster15_verschiedene_outfits"][k2] for k2 in ("p10", "p50", "p90")],
                          "einzel": [orig["fenster15_verschiedene_einzel"][k2] for k2 in ("p10", "p50", "p90")]},
    "label_typen_5_12": dict(Counter(lb if typ == "sonst" else typ for _, typ, _, _, lb in daten["2026-12-05"]).most_common(12)),
}

# ---------------------------------------------------------------- G. Agent 6: Basislauf nachrechnen + eigenes Mini-MC Finale
def m_squad(anteile, kk=(1, 1.95, 2.8, 3.5), f=0.85):
    return sum(a * (1 + (k3 - 1) * f) for a, k3 in zip(anteile, kk))


ms_n, ms_b = m_squad((.2, .25, .15, .4)), m_squad((.12, .22, .16, .5))
normal_min = ((datetime(2026, 12, 5, 19, 20, tzinfo=BER) - datetime(2026, 11, 1, 9, 0, tzinfo=NY)).total_seconds() / 60
              - 8 * 120 - 180 - 120)
normal_min_epic = ((datetime(2026, 12, 5, 19, 20, tzinfo=BER) - datetime(2026, 11, 1, 8, 13, tzinfo=UTC)).total_seconds() / 60
                   - 8 * 120 - 180 - 120)
fin_kisten = 11.5e6 * 8.2 / 10 * 120 * 0.90
fin_funde = fin_kisten * 10 * P_BASIS
nor_kisten = 1.41e6 * 4.0 / 10 * normal_min * 0.975


def saett(U, lam, kap=0.4):
    return U * (1 - (1 + lam / kap) ** (-kap))


rng = np.random.default_rng(1)
n = 200_000
def lognorm(p10, p50, p90, size):
    s = (math.log(p90) - math.log(p10)) / (2 * 1.2816)
    return np.exp(np.log(p50) + s * rng.standard_normal(size))
N = lognorm(9.5e6, 11.5e6, 14.0e6, n); C = lognorm(4.8, 8.2, 14.0, n)
S = rng.triangular(0.80, 0.90, 0.97, n); M = rng.uniform(2.10, 2.66, n)
fin = N * C / 10 * 120 * S * 10 * P_BASIS * M
R["agent6_check"] = {
    "m_squad_normal": round(ms_n, 3), "m_squad_boost": round(ms_b, 3),
    "normal_minuten_agent6_annahme_9ET": round(normal_min), "normal_minuten_bei_start_08_13_UTC": round(normal_min_epic),
    "normal_kisten_mrd": round(nor_kisten / 1e9, 2), "normal_funde": round(nor_kisten * P_BASIS),
    "normal_empf": round(nor_kisten * P_BASIS * ms_n),
    "finale_kisten_mrd": round(fin_kisten / 1e9, 3), "finale_funde": round(fin_funde), "finale_empf": round(fin_funde * ms_b),
    "finale_halter_saett_U23Mio": round(saett(23e6, fin_funde * ms_b / 23e6)),
    "eigenes_mc_finale_p10_p50_p90": [round(float(np.percentile(fin, x))) for x in (10, 50, 90)],
    "nutzer_mit_m_squad_4_c35_N10Mio_s1": round(10e6 * 3.5 * 120 * P_10X * 4),
    "faktor_nutzer_zu_agent6_basis": round(10e6 * 3.5 * 120 * P_10X * 4 / (fin_funde * ms_b), 2),
    "kisten_pro_match_100sp_14min_c35": round(100 * 3.5 * 14), "kisten_pro_match_c8_2": round(100 * 0.82 * 14),
}

json.dump(R, open(ausgabe, "w"), ensure_ascii=False, indent=1, default=str)
print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
