#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Agent 7 - Wahrscheinlichkeiten: Fortnite "Pirate Shop Access"-Token (Piraten-Token),
Mini-Season "Treasure Hunters" (1.11.-5.12.2026).

Ausfuehren:  python3 agent7_wahrscheinlichkeiten.py
Schreibt:
  rechnungen/agent7_ergebnisse.json   (alle Rechenergebnisse + Kurvendaten)
  recherche/agent7_fakten.json        (Fakten mit Label/Quellen + Tabellen + Kurven)

Modell: Jede geöffnete Kiste ist ein unabhaengiger Bernoulli-Versuch mit Trefferchance p.
  P(mind. 1 Fund in N Kisten) = 1 - (1-p)^N           (exakt, numerisch stabil via log1p/expm1)
  Kisten bis zum ersten Fund   ~ geometrisch:  Mittel 1/p, Median ceil(ln 0.5 / ln(1-p)) ~ ln2/p
  Anzahl Funde in N Kisten     ~ Binomial(N, p) ~ Poisson(lambda = N*p)
  Boost-Faktor k (Treasure Hours): p_boost = k * p_basis  (so auch von Epic/FN_Assist angegeben,
  z. B. "10x Pirate Shop Access = 1 in 13,750").
Labels: OFFIZIELL (Epic), TRACKER, LEAK, PRESSE, SCHAETZUNG (eigene Rechnung).
"""
import json
import math
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
OUT_ERG = ROOT / "rechnungen" / "agent7_ergebnisse.json"
OUT_FAKTEN = ROOT / "recherche" / "agent7_fakten.json"

# ---------------------------------------------------------------------------
# 1) Quoten
# ---------------------------------------------------------------------------
BASIS = 137_500  # OFFIZIELL (Epic Help-Artikel + @FortniteStatus, 7.11.2026)

QUOTEN = [
    dict(id="community_700k", name="Community-Schätzung 1:700.000", nenner=700_000.0, faktor=None,
         label="LEAK",
         gueltig="nie offiziell; kursierte vor Epics Veröffentlichung (7.11.2026), durch Epic-Angabe überholt"),
    dict(id="basis_1x", name="Basis 1:137.500 (Epic)", nenner=BASIS / 1.0, faktor=1.0, label="OFFIZIELL",
         gueltig="normale Matches außerhalb der Treasure Hours, ganze Mini-Season"),
    dict(id="th_1_5x", name="Treasure Hours 1,5x", nenner=BASIS / 1.5, faktor=1.5, label="OFFIZIELL",
         gueltig="Standard-Treasure-Hours laut Epic-Help-Artikel (z. B. 7.11. 1. Session, 28.11.)"),
    dict(id="th_2x", name="Treasure Hours 2x", nenner=BASIS / 2.0, faktor=2.0, label="OFFIZIELL",
         gueltig="7.11. 21-23 Uhr ET (@FortniteStatus); 21.11. 2. Session (PRESSE)"),
    dict(id="bonus_3x", name="Bonus-Treasure-Hours 3x", nenner=BASIS / 3.0, faktor=3.0, label="OFFIZIELL",
         gueltig="4.12. 18-21 Uhr ET = 5.12. 00:00-03:00 MEZ (100-Mio.-Spieler-Feier)"),
    dict(id="final_10x", name="Finale Treasure Hours 10x", nenner=BASIS / 10.0, faktor=10.0, label="OFFIZIELL",
         gueltig="5.12. 11:20-13:20 Uhr ET = 17:20-19:20 MEZ"),
]
for q in QUOTEN:
    q["p"] = 1.0 / q["nenner"]

N_LISTE = [100, 500, 1_000, 5_000, 10_000, 50_000, 100_000, 197_000, 500_000]
ZIELE = [0.10, 0.50, 0.90, 0.99]


def p_mind_einer(p: float, n: float) -> float:
    """P(mindestens ein Fund in n Kisten) = 1-(1-p)^n, numerisch stabil."""
    return float(-np.expm1(n * np.log1p(-p)))


def n_fuer(p: float, ziel: float) -> int:
    """Kleinstes ganzzahliges N mit P(>=1 Fund) >= ziel."""
    return int(math.ceil(math.log1p(-ziel) / math.log1p(-p)))


def rund(x, d=6):
    return float(round(x, d))


erg = {"meta": {
    "stand": "2026-12-06 ~00:35 MEZ",
    "modell": "unabhaengige Bernoulli-Versuche pro Kiste; geometrisch/Binomial/Poisson",
    "hinweis": "Boost = Multiplikation der Basis-Chance (p_boost = k * 1/137500)",
}}

# Tabelle 1: Quoten-Uebersicht
quoten_tab = []
for q in QUOTEN:
    p = q["p"]
    quoten_tab.append(dict(
        id=q["id"], name=q["name"], label=q["label"], gueltig=q["gueltig"],
        faktor=q["faktor"], quote=f"1:{q['nenner']:,.0f}".replace(",", "."),
        nenner=rund(q["nenner"], 2), p=p, p_prozent=rund(100 * p, 7),
        erwartete_kisten_mittel=rund(1 / p, 1),
        median_kisten_exakt=n_fuer(p, 0.5),
        median_kisten_naeherung_ln2_p=rund(math.log(2) / p, 1),
        n_fuer_ziel={f"{int(z*100)}%": n_fuer(p, z) for z in ZIELE},
        p_nach_n={str(n): rund(p_mind_einer(p, n), 8) for n in N_LISTE},
    ))
erg["quoten"] = quoten_tab

# Pruefung der Boost-Werte (Nutzer-/Auftragsangaben)
erg["boost_pruefung"] = {
    "1,5x": {"rechnung": BASIS / 1.5, "angabe": 91_667, "ok": abs(BASIS / 1.5 - 91_667) < 1},
    "2x": {"rechnung": BASIS / 2, "angabe": 68_750, "ok": BASIS / 2 == 68_750},
    "3x": {"rechnung": BASIS / 3, "angabe": 45_833, "ok": abs(BASIS / 3 - 45_833) < 1},
    "10x": {"rechnung": BASIS / 10, "angabe": 13_750, "ok": BASIS / 10 == 13_750},
    "nutzer_13750_ist_10x_basis": BASIS / 13_750,
    "verhaeltnis_700k_zu_basis": 700_000 / BASIS,
}

# ---------------------------------------------------------------------------
# 2) Kurvendaten (log N-Achse, 60 Punkte)
# ---------------------------------------------------------------------------
N_KURVE = np.unique(np.round(np.logspace(np.log10(10), np.log10(5_000_000), 60)).astype(int))
kurven = {
    "beschreibung": "P(mind. 1 Token) in Abhängigkeit von der Zahl geöffneter Kisten N; x-Achse logarithmisch",
    "x_achse": {"name": "Geöffnete Kisten N", "skala": "log10", "min": int(N_KURVE[0]), "max": int(N_KURVE[-1])},
    "y_achse": {"name": "P(mindestens ein Token)", "skala": "linear", "min": 0, "max": 1},
    "n": [int(n) for n in N_KURVE],
    "serien": [],
    "markierungen": [
        {"n": 197_180, "text": "Typical Gamer (On-Screen-Tracker)"},
        {"n": 137_500, "text": "1/p Basis"},
    ],
}
for q in QUOTEN:
    kurven["serien"].append({
        "id": q["id"], "name": q["name"], "label": q["label"],
        "p": [rund(p_mind_einer(q["p"], n), 6) for n in N_KURVE],
        "punkte": [[int(n), rund(p_mind_einer(q["p"], n), 6)] for n in N_KURVE],
    })
erg["kurven"] = kurven

# ---------------------------------------------------------------------------
# 3) Squad-Effekt
# ---------------------------------------------------------------------------
# Annahme (PRESSE): findet ein Squad-Mitglied den Token, erhalten ihn alle Mitglieder im Match.
# (a) Squad öffnet GEMEINSAM N Kisten -> jedes Mitglied hat P(N); solo mit gleichem
#     persönlichem Aufwand (N/k eigene Kisten) wäre es P(N/k).
# (b) JEDES Mitglied öffnet n Kisten -> Squad gesamt k*n -> P(k*n).
squad = {"annahme": "Token geht an alle Squad-Mitglieder im selben Match (PRESSE, Typical-Gamer-Fall)",
         "a_gemeinsam_N": {}, "b_jeder_n": {}}
SQUAD_N = [1_000, 10_000, 50_000, 100_000, 197_000]
SQUAD_n_jeder = [50, 100, 200, 500, 1_000, 5_000, 10_000, 50_000]
for q in QUOTEN:
    p = q["p"]
    a = []
    for N in SQUAD_N:
        row = {"N_gesamt": N, "p_pro_spieler_im_squad": rund(p_mind_einer(p, N), 6)}
        for k in (1, 2, 3, 4):
            row[f"solo_mit_N/{k}"] = rund(p_mind_einer(p, N / k), 6)
            row[f"vorteil_faktor_k{k}"] = rund(p_mind_einer(p, N) / p_mind_einer(p, N / k), 3)
        a.append(row)
    squad["a_gemeinsam_N"][q["id"]] = a
    b = []
    for n in SQUAD_n_jeder:
        b.append({"n_pro_spieler": n, **{f"k{k}": rund(p_mind_einer(p, k * n), 6) for k in (1, 2, 3, 4)}})
    squad["b_jeder_n"][q["id"]] = b
erg["squad"] = squad

# ---------------------------------------------------------------------------
# 4) Typical Gamer
# ---------------------------------------------------------------------------
TG_N = {"beebom_196880": 196_880, "tracker_197180": 197_180}
TG_MEILENSTEINE = {"8.11._ca_65000_ohne_eigenen_Fund": 65_000, "Mitte_Nov_ueber_97000_ohne_Fund": 97_000}


def poisson_tab(lam, kmax=6):
    pmf = {str(k): rund(float(stats.poisson.pmf(k, lam)), 6) for k in range(kmax)}
    pmf[f">={kmax}"] = rund(float(stats.poisson.sf(kmax - 1, lam)), 6)
    return pmf


tg = {"kisten_varianten": TG_N, "pro_quote": {}}
X = TG_N["tracker_197180"]
for q in QUOTEN:
    p = q["p"]
    lam = X * p
    F = p_mind_einer(p, X)  # P(erster Fund <= X)
    tg["pro_quote"][q["id"]] = {
        "p_mind_1_bei_196880": rund(p_mind_einer(p, TG_N["beebom_196880"]), 6),
        "p_mind_1_bei_197180": rund(F, 6),
        "erwartete_funde_197180": rund(lam, 4),
        "p_kein_fund_197180": rund(1 - F, 6),
        "perzentil_so_frueh_oder_frueher": rund(F, 6),
        "anteil_der_jaeger_die_spaeter_finden": rund(1 - F, 6),
        "bewertung": ("Pech" if F > 0.5 else "Glück"),
        "poisson_anzahl_funde": poisson_tab(lam),
        "geometrische_likelihood_erster_fund_bei_X": float(p * (1 - p) ** (X - 1)),
        "meilensteine_p_kein_fund": {k: rund(1 - p_mind_einer(p, v), 6) for k, v in TG_MEILENSTEINE.items()},
    }
# Likelihood-Verhältnisse (Beobachtung: erster Fund bei X)
L = {q["id"]: tg["pro_quote"][q["id"]]["geometrische_likelihood_erster_fund_bei_X"] for q in QUOTEN}
tg["likelihood_verhaeltnis_basis_vs_700k"] = rund(L["basis_1x"] / L["community_700k"], 3)
# MLE + exaktes 95%-KI für 1/p aus EINER geometrischen Beobachtung
p_L = 1 - 0.975 ** (1 / X)            # F(X; p_L) = 0.025
p_U = 1 - 0.025 ** (1 / (X - 1))      # P(T >= X; p_U) = 0.025
tg["mle_1_zu"] = X
tg["ki95_1_zu"] = [rund(1 / p_U, 0), rund(1 / p_L, 0)]

# Szenario: Zähler = persönliche Kisten, Squad hat insgesamt m-mal so viele geöffnet
tg["szenario_squad_gesamt"] = []
for m in (1, 2, 3, 4):
    N = m * X
    tg["szenario_squad_gesamt"].append({
        "faktor_m": m, "squad_kisten": N,
        "p_mind_1_basis": rund(p_mind_einer(1 / BASIS, N), 6),
        "erwartete_funde_basis": rund(N / BASIS, 3),
        "p_kein_fund_basis": rund(1 - p_mind_einer(1 / BASIS, N), 6),
    })
# Szenario: Anteil f seiner Kisten in Treasure Hours (Boost m_th)
tg["szenario_boostmix"] = []
for f in (0.0, 0.05, 0.10, 0.20, 0.30):
    for m_th in (1.5, 2.0):
        eff = 1 + f * (m_th - 1)
        p_eff = eff / BASIS
        tg["szenario_boostmix"].append({
            "anteil_th": f, "boost_th": m_th, "eff_faktor": rund(eff, 4),
            "eff_quote_1_zu": rund(1 / p_eff, 0),
            "p_mind_1_197180": rund(p_mind_einer(p_eff, X), 6),
            "erwartete_funde": rund(X * p_eff, 4),
        })
erg["typical_gamer"] = tg

# Weitere Streamer (PRESSE, Zahlen unsicher) -> P(>=1) unter Basis
erg["andere_streamer"] = []
for name, n in [("JCM (Fund nach ~57.000 Kisten / 145 h, PRESSE, niedrig)", 57_000),
                ("Streamer-Spanne pcgames.de 35.000 (ohne Fund)", 35_000),
                ("Streamer-Spanne pcgames.de 90.000 (ohne Fund)", 90_000),
                ("Squad-Zähler 122.950 (fortnitetokencup.wiki, unbestätigt)", 122_950)]:
    p = 1 / BASIS
    erg["andere_streamer"].append({"fall": name, "kisten": n,
                                   "p_mind_1_basis": rund(p_mind_einer(p, n), 4),
                                   "p_kein_fund_basis": rund(1 - p_mind_einer(p, n), 4)})

# ---------------------------------------------------------------------------
# 5) Seltenheit des Nutzers
# ---------------------------------------------------------------------------
BESITZER = [50_000, 200_000, 500_000, 1_000_000]  # parametrisiert (Agent 6 modelliert genauer)
BASEN = [
    dict(id="season_unique_100M", name="Treasure-Hunters-Spieler gesamt (Epic, Stand 4.12.)", wert=100_000_000,
         label="OFFIZIELL", hinweis="Epic-Meilenstein '100 Mio. unique players' (via @FNBRunderground/Presse)"),
    dict(id="season_unique_110M", name="Season-Unique inkl. 4./5.12. (Sensitivität)", wert=110_000_000,
         label="SCHÄTZUNG", hinweis="+10 % für Neuzugänge am Final-Wochenende (Annahme)"),
    dict(id="dau_5_12_40M", name="Spieler am 5.12. (DAU, niedrig)", wert=40_000_000, label="SCHÄTZUNG",
         hinweis="Peak 19,44 Mio. x r~2; vgl. Agent 5: 33-104 Mio., zentral ~57 Mio."),
    dict(id="dau_5_12_60M", name="Spieler am 5.12. (DAU, zentral)", wert=60_000_000, label="SCHÄTZUNG",
         hinweis="Peak x r~3; vgl. Agent 5 zentral ~57 Mio."),
    dict(id="peak_ccu_19_44M", name="Peak gleichzeitig 5.12. (Fortnite.GG)", wert=19_436_387, label="TRACKER",
         hinweis="nur anschaulich: 'unter allen, die im Peak-Moment gleichzeitig online waren'"),
]
seltenheit = []
for b in BASEN:
    for o in BESITZER:
        seltenheit.append({"basis_id": b["id"], "basis": b["name"], "basis_wert": b["wert"],
                           "basis_label": b["label"], "besitzer": o,
                           "anteil_prozent": rund(100 * o / b["wert"], 4),
                           "eins_von": rund(b["wert"] / o, 1)})
erg["seltenheit_nutzer"] = {"besitzer_szenarien": BESITZER, "basen": BASEN, "tabelle": seltenheit}

# Ex-ante-Chance des Nutzers je Fenster (n = eigene Kisten im Fenster, k = Squadgröße)
exante = {}
for qid in ("basis_1x", "bonus_3x", "final_10x"):
    p = next(q["p"] for q in QUOTEN if q["id"] == qid)
    rows = []
    for n in (25, 50, 100, 200, 300, 500):
        row = {"n_eigene_kisten": n}
        for k in (1, 2, 3, 4):
            P = p_mind_einer(p, k * n)
            row[f"k{k}_p"] = rund(P, 6)
            row[f"k{k}_eins_von"] = rund(1 / P, 1)
        rows.append(row)
    exante[qid] = rows
erg["nutzer_ex_ante"] = exante

# Plausibilitätscheck Besitzerzahl aus dem finalen 10x-Fenster (SEHR GROB, Agent 6 genauer)
plaus = []
FENSTER_H = (120 - 11) / 60  # 2 h minus 11 min Login/Matchmaking-Störung
for ccu in (8e6, 11e6, 14e6):              # mittlere BR-Spieler in Matches (Annahme)
    for kph in (5, 10, 20, 40):             # Kisten pro Spieler-Stunde (Annahme; Agent 6 nutzt ~24-54/h)
        kisten = ccu * FENSTER_H * kph
        funde = kisten / (BASIS / 10)
        plaus.append({"ccu_br_in_match": ccu, "kisten_pro_spielerstunde": kph,
                      "kisten_gesamt": round(kisten), "funde": round(funde),
                      "besitzer_bei_squadfaktor_1_5": round(funde * 1.5),
                      "besitzer_bei_squadfaktor_2_5": round(funde * 2.5)})
erg["plausibilitaet_besitzer_finale"] = {
    "annahmen": "Fensterdauer 109 min effektiv; BR-CCU in Matches 8-14 Mio.; 5-40 Kisten pro Spielerstunde; "
                "Squadfaktor = mittlere Zahl menschlicher Mitspieler, die einen Fund teilen (1,5-2,5)",
    "tabelle": plaus,
}

# ---------------------------------------------------------------------------
# 6) Vergleiche: Lotto 6aus49 (exakte Kombinatorik) + Münzwurf
# ---------------------------------------------------------------------------
C49 = math.comb(49, 6)


def gk(r, sz):
    kombi = math.comb(6, r) * math.comb(43, 6 - r)
    p = kombi / C49 * (0.1 if sz else 0.9)
    return p


lotto = [
    ("GK1: 6 Richtige + Superzahl", gk(6, True)),
    ("GK2: 6 Richtige ohne Superzahl", gk(6, False)),
    ("6 Richtige (egal ob Superzahl)", 1 / C49),
    ("GK3: 5 Richtige + Superzahl", gk(5, True)),
    ("GK4: 5 Richtige", gk(5, False)),
    ("GK5: 4 Richtige + Superzahl", gk(4, True)),
    ("GK6: 4 Richtige", gk(4, False)),
    ("GK7: 3 Richtige + Superzahl", gk(3, True)),
    ("GK8: 3 Richtige", gk(3, False)),
    ("GK9: 2 Richtige + Superzahl", gk(2, True)),
]
erg["lotto_6aus49"] = [{"klasse": n, "p": p, "eins_zu": rund(1 / p, 1)} for n, p in lotto]


def muenzen(eins_zu):
    return rund(math.log2(eins_zu), 2)


vergleiche = []
for q in QUOTEN:
    x = q["nenner"]
    naechste = min(lotto, key=lambda t: abs(math.log(1 / t[1]) - math.log(x)))
    vergleiche.append({"quote": q["name"], "eins_zu": rund(x, 0),
                       "muenzwuerfe_kopf_in_folge": muenzen(x),
                       "naechste_lottoklasse": naechste[0], "lotto_eins_zu": rund(1 / naechste[1], 0),
                       "verhaeltnis_quote_zu_lotto": rund(x / (1 / naechste[1]), 3)})
for s in seltenheit:
    x = s["eins_von"]
    naechste = min(lotto, key=lambda t: abs(math.log(1 / t[1]) - math.log(x)))
    s["muenzwuerfe_kopf_in_folge"] = muenzen(x)
    s["naechste_lottoklasse"] = naechste[0]
    s["lotto_eins_zu"] = rund(1 / naechste[1], 0)
erg["vergleiche"] = vergleiche

# ---------------------------------------------------------------------------
# 7) Ausgabe Konsole
# ---------------------------------------------------------------------------
def pct(x):
    return f"{100*x:.4f} %" if x < 0.001 else f"{100*x:.2f} %"


print("=" * 100)
print("1) QUOTEN")
for t in quoten_tab:
    print(f"{t['name']:<34} p={t['p']:.3e} ({t['p_prozent']:.6f} %)  Mittel {t['erwartete_kisten_mittel']:>12,.0f}  "
          f"Median {t['median_kisten_exakt']:>10,} (ln2/p {t['median_kisten_naeherung_ln2_p']:,.0f})")
    print("    N für 10/50/90/99 %:", t["n_fuer_ziel"])
    print("    P(N):", {k: pct(v) for k, v in t["p_nach_n"].items()})
print("Boost-Pruefung:", erg["boost_pruefung"])

print("=" * 100)
print("3) SQUAD (Basis / 10x), jeder öffnet n:")
for qid in ("basis_1x", "final_10x"):
    print(" ", qid)
    for r in squad["b_jeder_n"][qid]:
        print("    n=%6d  k1 %s  k2 %s  k3 %s  k4 %s" % (r["n_pro_spieler"], pct(r["k1"]), pct(r["k2"]),
                                                     pct(r["k3"]), pct(r["k4"])))

print("=" * 100)
print("4) TYPICAL GAMER (X = %d)" % X)
for qid, d in tg["pro_quote"].items():
    print(f"  {qid:<15} P>=1: {pct(d['p_mind_1_bei_197180'])}  E[K]={d['erwartete_funde_197180']:.3f}  "
          f"kein Fund {pct(d['p_kein_fund_197180'])}  -> {d['bewertung']}  Poisson {d['poisson_anzahl_funde']}")
    print(f"        Meilensteine kein Fund: {d['meilensteine_p_kein_fund']}")
print("  LR Basis vs 700k:", tg["likelihood_verhaeltnis_basis_vs_700k"], " MLE 1:", X, " KI95 1:", tg["ki95_1_zu"])
print("  Squad-Szenario:", tg["szenario_squad_gesamt"])
print("  Boostmix:", [(r["anteil_th"], r["boost_th"], r["eff_quote_1_zu"], pct(r["p_mind_1_197180"]))
                     for r in tg["szenario_boostmix"]])
print("  Andere Streamer:", erg["andere_streamer"])

print("=" * 100)
print("5) SELTENHEIT")
for s in seltenheit:
    print(f"  {s['basis']:<55} Besitzer {s['besitzer']:>9,}: {s['anteil_prozent']:.3f} %  = 1 von {s['eins_von']:,.0f}"
          f"  (~{s['muenzwuerfe_kopf_in_folge']} Münzwürfe; naechste Lottoklasse {s['naechste_lottoklasse']} 1:{s['lotto_eins_zu']:,.0f})")
print("  Ex ante (10x):")
for r in exante["final_10x"]:
    print("   n=%4d  solo %s (1 von %s) | 4er %s (1 von %s)" % (r["n_eigene_kisten"], pct(r["k1_p"]),
          f"{r['k1_eins_von']:,.0f}", pct(r["k4_p"]), f"{r['k4_eins_von']:,.0f}"))
print("  Plausibilitaet finale Besitzer:")
for r in plaus:
    print(f"   CCU {r['ccu_br_in_match']/1e6:.0f} Mio, {r['kisten_pro_spielerstunde']:>2}/h -> Kisten {r['kisten_gesamt']/1e6:,.0f} Mio,"
          f" Funde {r['funde']:,}, Besitzer {r['besitzer_bei_squadfaktor_1_5']:,}-{r['besitzer_bei_squadfaktor_2_5']:,}")

print("=" * 100)
print("6) LOTTO & VERGLEICHE")
for l in erg["lotto_6aus49"]:
    print(f"  {l['klasse']:<36} 1:{l['eins_zu']:,.1f}")
for v in vergleiche:
    print(f"  {v['quote']:<34} 1:{v['eins_zu']:,.0f} ~ {v['muenzwuerfe_kopf_in_folge']} x Kopf; naechste: "
          f"{v['naechste_lottoklasse']} (1:{v['lotto_eins_zu']:,.0f}), Faktor {v['verhaeltnis_quote_zu_lotto']}")

OUT_ERG.write_text(json.dumps(erg, ensure_ascii=False, indent=1), encoding="utf-8")
print("\ngeschrieben:", OUT_ERG)

# ---------------------------------------------------------------------------
# 8) Fakten-JSON (Recherche-Fakten + Tabellen + Kurven)
# ---------------------------------------------------------------------------
Q = {
    "epic_help": {"titel": "Epic Games Support: What are the drop rates of treasure in chests in Fortnite Battle Royale's Pirate Treasure event",
                  "url": "https://www.epicgames.com/help/c-34254770/c-33726977/what-are-the-drop-rates-of-treasure-in-chests-in-fortnite-battle-royale-s-pirate-treasure-event-a14361627"},
    "fn_status": {"titel": "@FortniteStatus auf X: 'You asked for info on drop rates ...' (7.11.2026)",
                  "url": "https://x.com/FortniteStatus/status/2119202610322227327"},
    "fn_assist_odds": {"titel": "@FN_Assist auf X: Fortnite Pirate Treasure Drop Rates (Standard-Quoten)",
                       "url": "https://x.com/FN_Assist/status/2119203117627498593"},
    "fn_assist_final": {"titel": "@FN_Assist auf X: Power Hour #10 'FINAL Treasure Hours' LIVE, 10x = 1 in 13,750",
                        "url": "https://x.com/FN_Assist/status/2129249862826782803"},
    "forbes": {"titel": "Forbes (Paul Tassi, 8.11.2026): 'Fortnite' Reveals Pirate Shop Token Drop Rates, And They Are Bad",
               "url": "https://www.forbes.com/sites/paultassi/2026/11/08/fortnite-reveals-pirate-shop-token-drop-rates-and-they-are-bad/"},
    "vgc": {"titel": "VGC: Fortnite officially confirms Pirate Shop Access Token drop rate",
            "url": "https://www.videogameschronicle.com/news/fortnite-officially-confirms-pirate-shop-access-token-drop-rate-as-players-hunt-for-item-which-makes-entire-shop-free/"},
    "play3": {"titel": "play3.de (8.11.2026): Fortnite: Piraten-Token kaum zu bekommen - jetzt ist die genaue Chance bekannt",
              "url": "https://www.play3.de/2026/11/08/fortnite-piraten-token-kaum-zu-bekommen-jetzt-ist-die-genaue-chance-bekannt/"},
    "destructoid": {"titel": "Destructoid: What are the odds of getting the Pirate Shop Access token",
                    "url": "https://www.destructoid.com/what-are-the-odds-of-getting-the-pirate-shop-access-token-in-fortnite-treasure-hunters/"},
    "vice_confirmed": {"titel": "VICE: Fortnite Pirate Token Drop Rate Revealed - Normal and Treasure Hour Odds",
                       "url": "https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-confirmed/"},
    "vice_nov21": {"titel": "VICE: Fortnite Pirate Token Drop Rate Will Double During the Next Treasure Hours (21.11.)",
                   "url": "https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-treasure-hours-november-21/"},
    "vice_dec4": {"titel": "VICE: Fortnite Adds Surprise Treasure Hours Tonight With 3x Pirate Token Drop Rate",
                  "url": "https://www.vice.com/en/article/fortnite-treasure-hours-december-4-pirate-token/"},
    "vice_final": {"titel": "VICE: Fortnite Pirate Token Has 10x Drop Rate Boost for Final Treasure Hours",
                   "url": "https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-final-treasure-hours/"},
    "vice_final_time": {"titel": "VICE: Final Fortnite Treasure Hours Start Time and Pirate Token Drop Rates for December 5",
                        "url": "https://www.vice.com/en/article/fortnite-final-treasure-hours-start-time-december-5/"},
    "vice_two_hours": {"titel": "VICE: Epic Confirms Final Fortnite Treasure Hours Will Only Last 2 Hours",
                       "url": "https://www.vice.com/en/article/fortnite-final-treasure-hours-two-hours-pirate-token/"},
    "vice_drop_rates": {"titel": "VICE: What Is the Pirate Token in Fortnite? Drop Rates and Boosted Odds Explained",
                        "url": "https://www.vice.com/en/article/fortnite-pirate-token-drop-rates/"},
    "vice_golden": {"titel": "VICE: Fortnite Golden Week (Gold Skins, Pirate Token Drop Rates)",
                    "url": "https://www.vice.com/en/article/fortnite-golden-week-gold-skins-pirate-token-drop-rates/"},
    "sportskeeda_final": {"titel": "Sportskeeda: Fortnite final Treasure Hours: Start time, schedule and 10x drop rates",
                          "url": "https://www.sportskeeda.com/fortnite/fortnite-final-treasure-hours-start-time-schedule-10x-drop-rates"},
    "gamesgg_times": {"titel": "games.gg: Final Fortnite Treasure Hours: December 5 Times and Boosts",
                      "url": "https://games.gg/fortnite/guides/when-is-the-treasure-hour-in-fortnite-schedule-and-bonuses/"},
    "gamesgg_de": {"titel": "games.gg (DE): Fortnite: 10x Token-Chance im Pirate Shop am 5. Dezember",
                   "url": "https://games.gg/de/news/fortnite-zehnfache-dropchance-f%C3%BCr-pirate-shop-token-am-5-dezember"},
    "timesaver": {"titel": "timesaver.gg: Fortnite Pirate Token: 10x Odds in the Final Treasure Hours (5 Dec)",
                  "url": "https://timesaver.gg/blog/fortnite-pirate-shop"},
    "esportsgg_10x": {"titel": "esports.gg: Fortnite Special Treasure Hours odds to offer a 10x boost for Pirate Token",
                      "url": "https://esports.gg/news/fortnite/fortnite-special-treasure-hour-odds/"},
    "esportsgg_dec4": {"titel": "esports.gg: Fortnite Treasure Hours today (Surprise, 3x)",
                       "url": "https://esports.gg/guides/fortnite/fortnite-surprise-treasure-hours-today/"},
    "fnbru_100m": {"titel": "@FNBRunderground auf X: Treasure Hunters has hit 100 million unique players (Bonus-Treasure-Hours 3x)",
                   "url": "https://x.com/FNBRunderground/status/2128916169432134045"},
    "mezha": {"titel": "mezha.net: Fortnite Adds Treasure Hours After Player Campaign",
              "url": "https://mezha.net/eng/news/mezha-0acecd3bad412d51b87925d0_fortnite_adds_treasure"},
    "limapagi": {"titel": "limapagi.id: Fortnite Launches Treasure Hours With Boosted Pirate Token Drops (28.11.)",
                 "url": "https://www.limapagi.id/en/fortnite-treasure-hours-november-28"},
    "beebom_th": {"titel": "Beebom: Fortnite Treasure Hours Tracker",
                  "url": "https://beebom.com/fortnite-treasure-hour-event-guide/"},
    "spritechecklist": {"titel": "Sprite Checklist: Fortnite Pirate Shop Token Odds & Guide",
                        "url": "https://spritechecklist.org/pirate-shop-token/"},
    "gameboost": {"titel": "GameBoost: How to Get Pirate Token in Fortnite (Drop Rate & Rewards)",
                  "url": "https://gameboost.com/blog/fortnite-pirate-token"},
    "twominute": {"titel": "two-minute-drill.com Wiki: Fortnite Token Chance (1 in 700,000)",
                  "url": "https://two-minute-drill.com/wiki/fortnite/token-chance"},
    "tweaktown": {"titel": "TweakTown: Fortnite's Pirate Shop Token is so rare that accounts with one are reportedly selling on eBay",
                  "url": "https://www.tweaktown.com/news/114514/fortnites-pirate-shop-token-is-so-rare-that-accounts-with-one-are-reportedly-selling-on-ebay-for-10-000/index.html"},
    "frvr": {"titel": "FRVR: Fortnite Pirate Shop token drop rate explained, and it isn't 1 in 700,000",
             "url": "https://frvr.com/blog/news/fortnite/fortnite-pirate-shop-token-drop-rate/"},
    "yoxic": {"titel": "@yoxics auf X: 'Clix ... Pirate Token ... odds of just 1 in 700,000' (Community Note: Fake-Clip)",
              "url": "https://x.com/yoxics/status/2117687191862423749"},
    "esportsgg_tg": {"titel": "esports.gg: Fortnite streamer Typical Gamer finds the Pirate Token after looting nearly 200,000 chests",
                     "url": "https://esports.gg/news/fortnite/typical-gamer-pirate-token/"},
    "beebom_tg": {"titel": "Beebom: Typical Gamer Finally Gets the Fortnite Pirate Token After Opening Nearly 200k Chests",
                  "url": "https://beebom.com/typical-gamer-gets-fortnite-pirate-token-after-200k-chests/"},
    "primetimer_tg": {"titel": "Primetimer: Did Typical Gamer get Fortnite's ultra-rare Pirate Shop Token?",
                      "url": "https://www.primetimer.com/features/did-typical-gamer-get-fortnite-s-ultra-rare-pirate-shop-token-the-odds-behind-the-8-700-in-game-prize-explained"},
    "wisevoter_tg": {"titel": "Wisevoter (3.12.2026): Typical Gamer Finds Fortnite Pirate Token After 196,880 Chests",
                     "url": "https://wisevoter.com/world/2026/12/03/fortnite-pirate-token-found-after-196880-chests"},
    "x_trend_tg": {"titel": "X Trending: Typical Gamer Finds Rare Pirate Shop Token After 196,880 Chests",
                   "url": "https://x.com/i/trending/2128249294750892124"},
    "yt_tg": {"titel": "YouTube Short: TypicalGamer Searched Nearly 200,000 Fortnite Chests. His Teammate Found the Token",
              "url": "https://www.youtube.com/shorts/RfntxWpib2A"},
    "dexerto_tg": {"titel": "Dexerto: YouTuber Typical Gamer misses ultra rare Fortnite reward by quitting match as a joke in 80 hour grind",
                   "url": "https://www.dexerto.com/fortnite/youtuber-typical-gamer-misses-ultra-rare-fortnite-reward-by-quitting-match-as-a-joke-in-80-hour-grind-3426257/"},
    "tiktok_xen": {"titel": "TikTok @typicalgamer: '@Xen Quinn found the Pirate Token without me'",
                   "url": "https://www.tiktok.com/@typicalgamer/video/7709763441891740946"},
    "x_trend_streamer": {"titel": "X Trending: Fortnite Streamers Claim Rare Pirate Shop Token After Massive Chest Grinds",
                         "url": "https://x.com/i/trending/2128399639296503960"},
    "pcgames": {"titel": "PC Games: Fortnite: Ein Schatz, für den Spieler Tausende Truhen oeffnen",
                "url": "https://www.pcgames.de/Fortnite-Spiel-16272/News/Piraten-Tokens-Frust-1561724/"},
    "tokencupwiki": {"titel": "fortnitetokencup.wiki: How Many Chests for the Pirate Token?",
                     "url": "https://fortnitetokencup.wiki/token-hunt/fortnite-how-many-chests-for-pirate-token"},
    "player_one": {"titel": "Player.One: Fortnite Streamers Spend 70+ Hours Hunting Pirate Token",
                   "url": "https://www.player.one/fortnite-streamers-spend-70-hours-hunting-pirate-token-164425"},
    "nacionale_peak": {"titel": "Nacionale: How many people played Fortnite today? A tracker puts the peak near 19.3 million",
                       "url": "https://www.nacionale.com/en/articles/how-many-people-played-fortnite-out-of-time-event-player-record"},
    "worldinsiders": {"titel": "The World Insiders: Drake's Fortnite concert tops 18 million concurrent players",
                      "url": "https://entertainment.theworldinsiders.com/news/drakes-fortnite-concert-draws-more-than-18-million-concurrent-players/n4302"},
    "fn360": {"titel": "FN360: Fortnite Player Count", "url": "https://fn360.gg/stats"},
    "fortcharts": {"titel": "FortCharts: Fortnite Player Count", "url": "https://fortcharts.com/player-count"},
    "endgame": {"titel": "Endgame Tools: Fortnite player count", "url": "https://endgametools.com/en/fortnite/player-count"},
    "turbosmurfs": {"titel": "turbosmurfs.gg: Fortnite Player Count 2026", "url": "https://turbosmurfs.gg/article/fortnite-player-count"},
    "beinsure": {"titel": "Beinsure: Fortnite server outage (Final Treasure Hours)",
                 "url": "https://beinsure.com/news/fortnite-server-outage-raises-concerns-over-gaming-infrastructure-capacity"},
    "pirtracker": {"titel": "piratetokentracker.com: How Many People Have Found the Pirate Token?",
                   "url": "https://piratetokentracker.com/how-many-found-pirate-token/"},
    "beebom_drop": {"titel": "Beebom: Fortnite Pirate Shop Token Drop Rates: Golden Week and Treasure Hours",
                    "url": "https://beebom.com/fortnite-pirate-shop-token-drop-rate/"},
    "lotto": {"titel": "LOTTO 6aus49 Gewinnwahrscheinlichkeiten (lotto.de) - Live-Abruf blockiert, Werte per Kombinatorik nachgerechnet",
              "url": "https://www.lotto.de/lotto-6aus49/info/gewinnwahrscheinlichkeit"},
    "agent7_py": {"titel": "Eigene Rechnung: rechnungen/agent7_wahrscheinlichkeiten.py",
                  "url": "file:fortnite-piraten-token/rechnungen/agent7_wahrscheinlichkeiten.py"},
}


def dp(x):
    """Prozent im deutschen Format, z. B. 0.7617 -> '76,2 %'."""
    if x > 0.9999:
        return ">99,99 %"
    return f"{100*x:.1f} %".replace(".", ",")


def qs(*keys):
    return [Q[k] for k in keys]


qb = {t["id"]: t for t in quoten_tab}
tgb = tg["pro_quote"]

fakten = [
    dict(id="Q01_basisquote", thema="Drop-Quote",
         aussage="Epic gibt die Chance auf Pirate Shop Access mit 1:137.500 pro geöffneter Kiste im normalen Match an "
                 "(konstant seit Season-Start, außer während Treasure Hours).",
         wert="1:137.500 = 0,000727 % pro Kiste", label="OFFIZIELL",
         quellen=qs("epic_help", "fn_status", "forbes", "vgc", "play3"), vertrauen="hoch",
         anmerkung="Veröffentlicht am 7.11.2026 nach Community-Druck. Primärquellen (Epic-Help, X) nur über "
                   "Suchmaschinen-Auszüge eingesehen; Direktabruf in dieser Umgebung blockiert. Sprite Checklist/GameBoost "
                   "nennen dieselbe Zahl korrekt als Epic-Angabe."),
    dict(id="Q02_th_1_5x", thema="Drop-Quote",
         aussage="Standard-Boost während Treasure Hours laut Epic-Help-Artikel: Pirate Shop Access 1,5x (Hinweis: kann in "
                 "künftigen Treasure Hours höher sein).",
         wert="1:91.667 (exakt 1:91.666,7)", label="OFFIZIELL",
         quellen=qs("epic_help", "destructoid", "beebom_th"), vertrauen="hoch",
         anmerkung="1,5x galt z. B. in der 1. Session am 7.11. und in beiden Sessions am 28.11. (PRESSE: limapagi.id)."),
    dict(id="Q03_th_2x", thema="Drop-Quote",
         aussage="@FortniteStatus kündigte für die Treasure Hour am 7.11. 21-23 Uhr ET (= 8.11. 03-05 Uhr MEZ) 2,0x an; "
                 "VICE berichtet 2x auch für die 2. Session am 21.11.",
         wert="1:68.750", label="OFFIZIELL",
         quellen=qs("fn_status", "destructoid", "vice_nov21"), vertrauen="mittel",
         anmerkung="7.11.: hoch (Epic-Statuskonto); 21.11.: nur PRESSE. Für den 14.11. konnte der Faktor nicht verifiziert werden."),
    dict(id="Q04_bonus_3x", thema="Drop-Quote",
         aussage="Überraschende Bonus-Treasure-Hours am 4.12. 18-21 Uhr ET (= 5.12. 00:00-03:00 MEZ) mit 3x Pirate Shop Access "
                 "(und 30x Gold-Outfits) zur Feier von 100 Mio. Treasure-Hunters-Spielern.",
         wert="1:45.833", label="OFFIZIELL",
         quellen=qs("fnbru_100m", "vice_dec4", "esportsgg_dec4", "mezha"), vertrauen="mittel",
         anmerkung="Epic-Ankündigung nur über Fan-Account/Presse gesehen. Wichtig für den Nutzer: Ein Fund 'am 5.12.' "
                   "nach MEZ kann auch in diesem 3x-Fenster gelegen haben."),
    dict(id="Q05_final_10x", thema="Drop-Quote",
         aussage="Finale Treasure Hours am Samstag 5.12.2026, 11:20-13:20 Uhr ET (16:20-18:20 UTC = 17:20-19:20 MEZ): "
                 "10x Pirate Shop Access.",
         wert="1:13.750 = 0,00727 % pro Kiste", label="OFFIZIELL",
         quellen=qs("vice_final", "vice_final_time", "fn_assist_final", "sportskeeda_final", "gamesgg_times", "timesaver",
                    "esportsgg_10x", "gamesgg_de"), vertrauen="hoch",
         anmerkung="Laut VICE in Epics Blogpost bestätigt, laut timesaver.gg auch in der In-Game-News-Kachel. FN_Assist "
                   "('Power Hour #10') rechnet 10x = 1 in 13.750. Die Nutzerangabe 1:13.750 ist exakt dieser 10x-Wert."),
    dict(id="Q06_community_700k", thema="Drop-Quote",
         aussage="Die Quote 1:700.000 ist eine Community-Schätzung aus der Zeit vor Epics Veröffentlichung; sie ist nicht "
                 "offiziell und durch die Epic-Angabe überholt (Token wäre damit ~5,1x seltener als laut Epic).",
         wert="1:700.000", label="LEAK",
         quellen=qs("twominute", "tweaktown", "yoxic", "frvr"), vertrauen="niedrig",
         anmerkung="FRVR: angebliche Datamine-Zahlen (inkl. 1:700.000) seien nicht aus den Spieldateien ableitbar. "
                   "TweakTown nennt zusätzlich eine Dataminer-Schätzung ~1:2.000 (ebenfalls widerlegt). Reddit-Threads "
                   "wurden in der Suche nicht gefunden."),
    dict(id="Q07_boost_pruefung", thema="Drop-Quote",
         aussage="Rechnerische Prüfung: 137.500/1,5 = 91.666,7; /2 = 68.750; /3 = 45.833,3; /10 = 13.750. Alle im Auftrag "
                 "genannten Boost-Werte sind korrekt.",
         wert="1:91.667 | 1:68.750 | 1:45.833 | 1:13.750", label="SCHÄTZUNG",
         quellen=qs("agent7_py", "fn_assist_final"), vertrauen="hoch",
         anmerkung="Ergänzt um den 3x-Bonus vom 4.12., der im Auftrag fehlte."),
    dict(id="Q08_goldenweek", thema="Drop-Quote",
         aussage="Golden Week (28.11.-5.12.) verdoppelte Gold-Outfit-Chancen; einen dauerhaften Pirate-Token-Boost für die "
                 "ganze Woche nennt Epic nicht.", wert="kein Token-Boost außerhalb der Treasure Hours", label="PRESSE",
         quellen=qs("vice_golden", "beebom_drop"), vertrauen="mittel", anmerkung=""),
    dict(id="Q09_ausfall", thema="Zeitfenster",
         aussage="Kurz nach Start der finalen Treasure Hours gab es eine ca. 11-minütige Login-/Matchmaking-Störung.",
         wert="~11 min von 120 min", label="PRESSE", quellen=qs("beinsure"), vertrauen="mittel",
         anmerkung="Effektives 10x-Fenster damit ~109 min (in der Besitzer-Plausibilitätsrechnung verwendet)."),
    dict(id="M01_erwartung", thema="Mathematik",
         aussage="Erwartete Kisten bis zum ersten Fund (Mittel 1/p) und Median (exakt) je Quote.",
         wert="; ".join(f"{t['name']}: Mittel {t['erwartete_kisten_mittel']:,.0f} / Median {t['median_kisten_exakt']:,}"
                        .replace(",", ".") for t in quoten_tab),
         label="SCHÄTZUNG", quellen=qs("agent7_py"), vertrauen="hoch",
         anmerkung="Median ~ ln2/p = 69,3 % des Mittelwerts. Nach 1/p Kisten liegt die Fundchance erst bei 63,2 %."),
    dict(id="M02_n99", thema="Mathematik",
         aussage="Kisten für 50 % / 90 % / 99 % Fundchance (Basis 1:137.500).",
         wert=f"{qb['basis_1x']['n_fuer_ziel']['50%']:,} / {qb['basis_1x']['n_fuer_ziel']['90%']:,} / "
              f"{qb['basis_1x']['n_fuer_ziel']['99%']:,}".replace(",", "."),
         label="SCHÄTZUNG", quellen=qs("agent7_py"), vertrauen="hoch",
         anmerkung=f"Im 10x-Fenster: {qb['final_10x']['n_fuer_ziel']['50%']:,} / {qb['final_10x']['n_fuer_ziel']['90%']:,} / "
                   f"{qb['final_10x']['n_fuer_ziel']['99%']:,} Kisten.".replace(",", ".")),
    dict(id="S01_squad_teilen", thema="Squad",
         aussage="Findet ein Squad-Mitglied den Token, erhalten ihn alle Mitglieder im selben Match (Typical Gamer bekam den "
                 "Token, als Teamkollege LEGIQN ihn zog; am 8.11. verpasste er einen Squad-Fund, weil er das Match verlassen hatte).",
         wert="Faktor ~k auf die persönliche Chance (k = Squadgröße)", label="PRESSE",
         quellen=qs("esportsgg_tg", "beebom_tg", "dexerto_tg"), vertrauen="mittel",
         anmerkung="Keine Epic-Primärquelle zur Squad-Regel gefunden. Rechnerisch: Squad mit gemeinsam N Kisten -> jedes "
                   "Mitglied P(N) statt P(N/k) solo."),
    dict(id="T01_tg_kisten", thema="Typical Gamer",
         aussage="Typical Gamer hat laut Berichten 196.880 Kisten geöffnet; sein On-Screen-Tracker zeigte 197.180.",
         wert="196.880 bzw. 197.180", label="PRESSE",
         quellen=qs("beebom_tg", "esportsgg_tg", "wisevoter_tg", "x_trend_tg", "primetimer_tg"), vertrauen="mittel",
         anmerkung="Ob der Zähler nur seine eigenen Kisten oder die des Squads zählt, ist nicht belegt. ~65.000 Kisten in "
                   "~80 h (8.11.) = ~800 Kisten/h - für eine Einzelperson sehr hoch, spricht eher für Squad-Zählung "
                   "oder extremes Quick-Loot-Requeue."),
    dict(id="T02_tg_fund", thema="Typical Gamer",
         aussage="Fund am Mittwoch, 2.12.2026, durch Teamkollege LEGIQN (Sprite 'Sir Oscar the Second') im 4er-Squad; "
                 "Typical Gamer erhielt den Token über die Squad-Teilung und hatte 1 Mio. V-Bucks für Zuschauer versprochen.",
         wert="2.12.2026, nach ~197.000 Kisten", label="PRESSE",
         quellen=qs("esportsgg_tg", "beebom_tg", "primetimer_tg", "yt_tg"), vertrauen="hoch",
         anmerkung="Am 2.12. gab es keine Treasure Hours -> Fund-Kiste unter Basisquote 1:137.500. Während des Grinds "
                   "(1.11.-2.12.) lagen nur die Samstags-Treasure-Hours (7./14./21./28.11., 1,5-2x)."),
    dict(id="T03_tg_vorher", thema="Typical Gamer",
         aussage="Vorherige Fehlversuche: 8.11. ~65.000 Kisten nach ~80 h (Match verlassen, Team fand Token); weitere "
                 "verpasste Squad-Funde am 19.11. und 29.11.; VICE: >97.000 Kisten ohne Fund (Mitte Nov.).",
         wert="65.000 / >97.000 ohne eigenen Fund", label="PRESSE",
         quellen=qs("dexerto_tg", "esportsgg_tg", "vice_drop_rates", "tiktok_xen"), vertrauen="mittel",
         anmerkung=f"P(kein Fund in 65.000 | Basis) = {dp(tgb['basis_1x']['meilensteine_p_kein_fund']['8.11._ca_65000_ohne_eigenen_Fund'])}; "
                   f"in 97.000: {dp(tgb['basis_1x']['meilensteine_p_kein_fund']['Mitte_Nov_ueber_97000_ohne_Fund'])} - beides unauffällig."),
    dict(id="T04_tg_wahrscheinlichkeit", thema="Typical Gamer",
         aussage="P(mind. 1 Fund in 197.180 Kisten) je Quote.",
         wert="; ".join(f"{q['name']}: {dp(tgb[q['id']]['p_mind_1_bei_197180'])}" for q in QUOTEN),
         label="SCHÄTZUNG", quellen=qs("agent7_py"), vertrauen="hoch",
         anmerkung=f"Unter Epics Basisquote fanden {dp(tgb['basis_1x']['p_mind_1_bei_197180'])} aller Jäger früher -> er lag im "
                   f"Pech-Bereich (nur {dp(tgb['basis_1x']['p_kein_fund_197180'])} brauchen so lange oder länger), aber nicht "
                   f"extrem. Erwartete Funde: {str(round(tgb['basis_1x']['erwartete_funde_197180'], 2)).replace('.', ',')}."),
    dict(id="T05_tg_evidenz", thema="Typical Gamer",
         aussage="Was verrät sein Ergebnis über die wahre Quote? Likelihood-Verhältnis (erster Fund bei 197.180) "
                 "1:137.500 vs. 1:700.000.",
         wert=f"LR = {tg['likelihood_verhaeltnis_basis_vs_700k']:.2f}; ML-Schätzer 1:{X:,}; 95-%-KI 1:{tg['ki95_1_zu'][0]:,.0f} "
              f"bis 1:{tg['ki95_1_zu'][1]:,.0f}".replace(",", "."),
         label="SCHÄTZUNG", quellen=qs("agent7_py"), vertrauen="hoch",
         anmerkung="Ein einzelner Fund ist schwache Evidenz; passt gut zu Epics 1:137.500, schließt 1:700.000 aber nicht aus."),
    dict(id="T06_andere_streamer", thema="Streamer",
         aussage="Weitere Grinds: JCM soll den Token nach ~57.000 Kisten / 145 h gefunden haben; PC Games nennt Streamer mit "
                 "35.000-90.000 Kisten ohne Fund; ein unbestätigter Squad-Zähler 122.950. Ein virales 'Clix hat den Token'-Video "
                 "ist laut Community Note ein Fake.",
         wert="57.000 (JCM) | 35.000-90.000 | 122.950", label="PRESSE",
         quellen=qs("x_trend_streamer", "pcgames", "tokencupwiki", "yoxic", "player_one"), vertrauen="niedrig",
         anmerkung="Für Ninja, SypherPK (nur Kampagne für bessere Chancen), Lachlan, Bugha sowie deutsche Streamer "
                   "(Willy, Rewinside) wurden keine belegten Kistenzahlen/Funde gefunden; Suche wurde durch erschöpftes "
                   "Such-Kontingent begrenzt."),
    dict(id="P01_spieler_100m", thema="Spielerzahlen",
         aussage="Treasure Hunters erreichte 100 Mio. 'unique players' (Anlass für die Bonus-Treasure-Hours am 4.12.).",
         wert="100.000.000", label="OFFIZIELL", quellen=qs("fnbru_100m", "mezha", "vice_dec4"), vertrauen="mittel",
         anmerkung="Epic-Aussage nur über Fan-Account/Presse gesehen; als Season-'MAU' verwendet."),
    dict(id="P02_peak_5_12", thema="Spielerzahlen",
         aussage="Peak am 5.12.2026: 19.436.387 gleichzeitig online laut Fortnite.GG; Epic selbst: mehr als 18 Mio. "
                 "gleichzeitig beim Drake-Konzert ('Out of Time').",
         wert="19,44 Mio. (TRACKER) / >18 Mio. (OFFIZIELL)", label="TRACKER",
         quellen=qs("nacionale_peak", "worldinsiders"), vertrauen="mittel",
         anmerkung="Peak lag laut mehreren Berichten ~20 min nach Event-Beginn, also nach dem 10x-Fenster."),
    dict(id="P03_peaks_nov", thema="Spielerzahlen",
         aussage="Tracker-Peaks im November: 9.564.240 online (14.11., FN360), 7.284.780 in Matches (14.11., FortCharts), "
                 "8.254.546 (7.11., Endgame Tools). Epic veröffentlichte keine DAU/MAU für 2026.",
         wert="7,3-9,6 Mio. gleichzeitig", label="TRACKER",
         quellen=qs("fn360", "fortcharts", "endgame", "turbosmurfs"), vertrauen="mittel", anmerkung=""),
    dict(id="P04_dau_schaetzung", thema="Spielerzahlen",
         aussage="Spieler am 5.12. (DAU) grob 40-60 Mio. (Peak 19,44 Mio. x 2-3); Agent 5 kommt auf 33-104 Mio., zentral ~57 Mio.",
         wert="40-60 Mio.", label="SCHÄTZUNG", quellen=qs("agent7_py", "nacionale_peak"), vertrauen="niedrig",
         anmerkung="Keine offizielle DAU-Zahl verfügbar."),
    dict(id="B01_besitzer_extern", thema="Token-Besitzer",
         aussage="Epic nennt keine Zahl der Token-Besitzer; eine Modellschätzung (Beebom/piratetokentracker) lag bei "
                 "~13.000-28.500 Spielern zum 26.11. (vor 3x/10x-Boosts).",
         wert="13.000-28.500 (Stand 26.11.)", label="PRESSE",
         quellen=qs("pirtracker", "beebom_drop"), vertrauen="niedrig",
         anmerkung="Nicht gemessen, sondern modelliert; Zuordnung Beebom vs. piratetokentracker aus Suchauszug nicht eindeutig."),
    dict(id="B02_besitzer_plausibilitaet", thema="Token-Besitzer",
         aussage="Grobe eigene Plausibilitätsrechnung für das finale 10x-Fenster: 8-14 Mio. BR-Spieler in Matches x "
                 "5-40 Kisten/h x 109 min -> ~5.000-74.000 Funde -> ~8.000-185.000 neue Besitzer (Squad-Faktor 1,5-2,5).",
         wert="~8.000-185.000 neue Besitzer im 10x-Fenster", label="SCHÄTZUNG", quellen=qs("agent7_py"), vertrauen="niedrig",
         anmerkung="Ergebnis hängt fast linear an der unbekannten Kistenrate pro Spielerstunde. Die Gesamtzahl der Besitzer "
                   "(Season + 3x + 10x) liegt damit irgendwo zwischen einigen 10.000 und ~1 Mio.; die parametrisierte "
                   "Spanne 50.000/200.000/500.000/1.000.000 deckt das ab. Maßgeblich ist das Modell von Agent 6."),
    dict(id="N01_seltenheit", thema="Seltenheit Nutzer",
         aussage="Anteil der Token-Besitzer an 100 Mio. Treasure-Hunters-Spielern (parametrisiert).",
         wert="50.000 -> 0,05 % (1 von 2.000); 200.000 -> 0,2 % (1 von 500); 500.000 -> 0,5 % (1 von 200); "
              "1 Mio. -> 1 % (1 von 100)",
         label="SCHÄTZUNG", quellen=qs("agent7_py", "fnbru_100m"), vertrauen="mittel",
         anmerkung="Bezogen auf ~60 Mio. Spieler am 5.12.: 1 von 1.200 / 300 / 120 / 60."),
    dict(id="N02_exante", thema="Seltenheit Nutzer",
         aussage="Persönliche Ex-ante-Chance im 10x-Fenster: 100 eigene Kisten solo = 0,73 % (1 von 138); "
                 "im 4er-Squad, in dem jeder 100 Kisten öffnet = 2,87 % (1 von 35).",
         wert="solo 1 von 138 | 4er-Squad 1 von 35 (je 100 Kisten pro Kopf)", label="SCHÄTZUNG", quellen=qs("agent7_py"),
         vertrauen="hoch", anmerkung="Gleiche Menge Kisten außerhalb eines Boosts: 10x seltener (solo 1 von 1.376)."),
    dict(id="V01_lotto", thema="Vergleiche",
         aussage="Lotto 6aus49: 6 Richtige + Superzahl 1:139.838.160; 6 Richtige ohne Superzahl 1:15.537.573; "
                 "6 Richtige gesamt 1:13.983.816; 5+SZ 1:542.008; 5 Richtige 1:60.223; 4+SZ 1:10.324; 4 Richtige 1:1.147; "
                 "3+SZ 1:567; 3 Richtige 1:63; 2+SZ 1:76.",
         wert="1:139.838.160 / 1:15.537.573", label="SCHÄTZUNG", quellen=qs("lotto", "agent7_py"), vertrauen="hoch",
         anmerkung="Exakt per Kombinatorik nachgerechnet (C(49,6)=13.983.816; Superzahl 1/10). Live-Abgleich mit lotto.de "
                   "war wegen gesperrtem Webzugriff nicht möglich; die Werte entsprechen den bekannten amtlichen Angaben."),
    dict(id="V02_vergleich_kiste", thema="Vergleiche",
         aussage="Eine einzelne Kiste: Basis 1:137.500 ~ 17 x Kopf in Folge beim Münzwurf (1:131.072), liegt zwischen "
                 "'5 Richtige' (1:60.223) und '5 Richtige + Superzahl' (1:542.008). Im 10x-Fenster 1:13.750 ~ 13,7 x Kopf "
                 "in Folge, ähnlich '4 Richtige + Superzahl' (1:10.324, Token-Kiste 1,33x seltener).",
         wert="17 Münzwürfe | 4 Richtige + SZ", label="SCHÄTZUNG", quellen=qs("agent7_py"), vertrauen="hoch",
         anmerkung="Vergleiche jeweils pro Kiste bzw. pro Lottotipp."),
]

tabellen = {
    "quoten_uebersicht": [{k: t[k] for k in ("id", "name", "label", "gueltig", "quote", "p", "p_prozent",
                                             "erwartete_kisten_mittel", "median_kisten_exakt",
                                             "median_kisten_naeherung_ln2_p")} for t in quoten_tab],
    "p_mind_einer_nach_n": {t["id"]: t["p_nach_n"] for t in quoten_tab},
    "n_fuer_fundchance": {t["id"]: t["n_fuer_ziel"] for t in quoten_tab},
    "squad_jeder_n": squad["b_jeder_n"],
    "squad_gemeinsam_N": squad["a_gemeinsam_N"],
    "typical_gamer": {k: tg[k] for k in ("kisten_varianten", "pro_quote", "likelihood_verhaeltnis_basis_vs_700k",
                                         "mle_1_zu", "ki95_1_zu", "szenario_squad_gesamt", "szenario_boostmix")},
    "andere_streamer": erg["andere_streamer"],
    "seltenheit_nutzer": seltenheit,
    "nutzer_ex_ante": exante,
    "plausibilitaet_besitzer_finale": erg["plausibilitaet_besitzer_finale"],
    "lotto_6aus49": erg["lotto_6aus49"],
    "vergleiche_quote": vergleiche,
}

OUT_FAKTEN.write_text(json.dumps({"agent": "Agent 7 - Wahrscheinlichkeiten", "stand": erg["meta"]["stand"],
                                  "fakten": fakten, "tabellen": tabellen, "kurven": kurven},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
print("geschrieben:", OUT_FAKTEN)
