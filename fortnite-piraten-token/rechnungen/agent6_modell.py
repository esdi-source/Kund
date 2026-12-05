#!/usr/bin/env python3
"""
Agent 6 - Schaetzung: Wie viele Accounts haben den Fortnite "Pirate Shop Access"-Token?

Parametrisiertes Modell + Monte Carlo. Ausfuehren:
    python3 agent6_modell.py            (schreibt agent6_ergebnisse.json daneben)

Modellidee (pro Phase i):
    Kisten_i   = N_BR,i * (c_i / 10) * T_i * s_i
                 N_BR,i : Ø gleichzeitige Spieler in token-faehigen BR-Matches (inkl. Lobby/Queue-Zeit)
                 c_i    : Kisten pro SPIELER pro 10 Minuten Spielzeit (inkl. Lobby/Queue/Bus)
                 T_i    : Dauer in Minuten
                 s_i    : Serverfaktor (Anteil der Zeit, in der Matchmaking/Login normal lief)
    Funde_i    = Kisten_i * p_basis * mult_i                     (erwartete Token-DROPS)
    Empf_i     = Funde_i * m_squad                               (erwartete Token-EMPFAENGER, linear)
                 m_squad = Summe_Modi anteil_mod * (1 + (k_mod - 1) * f_bleib)
                 anteil_mod : Anteil der SPIELER (nicht Teams!) in Solo/Duo/Trio/Squad
                 k_mod      : tatsaechliche Ø-Teamgroesse in dem Modus (Squads nicht immer voll)
                 f_bleib    : Anteil der Teammitglieder, die beim Fund noch im Match sind
    Saettigung: Ein Account kann den Token nur einmal haben -> Poisson/Gamma-Mischung
                 Halter = U * (1 - (1 + lambda/kappa)^(-kappa)),  lambda = Empf/U
                 U = Anzahl verschiedener Accounts, kappa = Heterogenitaet (klein = sehr ungleich)
    Gesamt     = Halter_vor_Finale + Halter_Finale * (1 - Ueberlapp)

Kisten werden pro Spieler gezaehlt (jeder oeffnet eigene Kisten). Die Team-Teilung steckt
NUR in m_squad (ein Fund -> alle Teammitglieder im Match). Dadurch keine Doppelzaehlung:
"Kisten pro Team" = k * c, aber Funde werden pro Kiste gezaehlt, Empfaenger pro Fund * Teamgroesse.

Labels: OFFIZIELL (Epic), TRACKER, LEAK, PRESSE, SCHAETZUNG (eigene Annahme/Rechnung).
"""
from __future__ import annotations

import copy
import json
import math
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np

ET = ZoneInfo("America/New_York")
BER = ZoneInfo("Europe/Berlin")
UTC = ZoneInfo("UTC")

# ---------------------------------------------------------------------------------------------
# 1) ZEITFENSTER (Phasen)
# ---------------------------------------------------------------------------------------------
# Quellen siehe Bericht. Alle Zeiten ET (November/Dezember: ET = UTC-5, MEZ = UTC+1).
SEASON_START = datetime(2026, 11, 1, 9, 0, tzinfo=ET)    # SCHAETZUNG: Mini-Season ab 1.11. (PRESSE), Uhrzeit angenommen
DROPS_ENDE = datetime(2026, 12, 5, 13, 20, tzinfo=ET)    # PRESSE: BR-Playlists schliessen mit Doors-Open 1:20 PM ET

# (Start ET, Dauer min, Multiplikator, Typ, Label, Kommentar, P(2x statt 1,5x) fuer unsichere Abend-Sessions)
# Im Basislauf wird bei unsicheren Sessions der Erwartungswert 1,5 + 0,5*P(2x) verwendet, im MC eine Bernoulli-Ziehung.
BOOST_FENSTER = [
    (datetime(2026, 11, 7, 14, 0, tzinfo=ET), 120, 1.5, "th_nachmittag", "OFFIZIELL (1,5x Standard)", "Sa 07.11. 2-4 PM ET, 1,5x", None),
    (datetime(2026, 11, 7, 21, 0, tzinfo=ET), 120, 1.5, "th_abend", "PRESSE (widerspruechlich)", "Sa 07.11. 9-11 PM ET, 1,5x oder 2x", 0.5),
    (datetime(2026, 11, 14, 14, 0, tzinfo=ET), 120, 1.5, "th_nachmittag", "OFFIZIELL (1,5x Standard)", "Sa 14.11. 2-4 PM ET, 1,5x", None),
    (datetime(2026, 11, 14, 21, 0, tzinfo=ET), 120, 1.5, "th_abend", "PRESSE (unsicher)", "Sa 14.11. 9-11 PM ET, 1,5x oder 2x", 0.5),
    (datetime(2026, 11, 21, 14, 0, tzinfo=ET), 120, 1.5, "th_nachmittag", "OFFIZIELL (1,5x Standard)", "Sa 21.11. 2-4 PM ET, 1,5x", None),
    (datetime(2026, 11, 21, 21, 0, tzinfo=ET), 120, 1.5, "th_abend", "PRESSE (Vice: 2x)", "Sa 21.11. 9-11 PM ET, 2x lt. Vice", 0.7),
    (datetime(2026, 11, 28, 14, 0, tzinfo=ET), 120, 1.5, "th_nachmittag", "OFFIZIELL (Epic-Community)", "Sa 28.11. Golden Week, 1,5x", None),
    (datetime(2026, 11, 28, 21, 0, tzinfo=ET), 120, 1.5, "th_abend", "OFFIZIELL (Epic-Community)", "Sa 28.11. Golden Week, 1,5x", None),
    (datetime(2026, 12, 4, 18, 0, tzinfo=ET), 180, 3.0, "dez4", "PRESSE/LEAK", "Fr 04.12. 6-9 PM ET Ueberraschung, 3x (Vice, HYPEX)", None),
    (datetime(2026, 12, 5, 11, 20, tzinfo=ET), 120, 10.0, "finale", "PRESSE (Epic-Ankuendigung zitiert)", "Sa 05.12. 11:20 AM-1:20 PM ET, 10x", None),
]


def basis_mult(mult, p2x):
    return mult if p2x is None else 1.5 + 0.5 * p2x


def phasen_minuten():
    """Minuten je Phase: normale Zeit = Season-Fenster minus alle Boost-Fenster."""
    gesamt = (DROPS_ENDE - SEASON_START).total_seconds() / 60
    boost = sum(d for (_, d, *_rest) in BOOST_FENSTER)
    return gesamt, gesamt - boost


def normal_minuten_bis(stichtag: datetime) -> float:
    """Normale (ungeboostete) Minuten von Season-Start bis stichtag (fuer Beebom-Vergleich)."""
    ges = (min(stichtag, DROPS_ENDE) - SEASON_START).total_seconds() / 60
    for (s, d, *_rest) in BOOST_FENSTER:
        e = s + timedelta(minutes=d)
        lo, hi = max(s, SEASON_START), min(e, stichtag)
        if hi > lo:
            ges -= (hi - lo).total_seconds() / 60
    return ges


# ---------------------------------------------------------------------------------------------
# 2) PARAMETER (Basiswerte = Mediane der MC-Verteilungen)
# ---------------------------------------------------------------------------------------------
# MC-Verteilungen (Lognormal ueber P10/P90; Median = geometrisches Mittel). Begruendung im Bericht.
VERTEILUNGEN = {
    # Ø gleichzeitige Spieler in token-faehigen BR-Modi (inkl. Lobby/Queue). Verankert an Agent 5:
    # Season-Tagespeak gesamt Median 5,0 Mio. (Werktag 2,9 / Samstag 7,8), Ø/Peak 0,5-0,65, BR-Anteil 54-70 %.
    "N_normal": (0.9e6, 2.2e6),
    "N_th_nachmittag": (3.2e6, 6.5e6),   # Sa-Peaks 6,4-9,6 Mio. gesamt (TRACKER), BR 4,47 Mio. (7.11.) bis ~7 Mio. (14.11., LEAK)
    "N_th_abend": (1.9e6, 4.4e6),        # 03-05 MEZ, nur Amerika/Asien zur Prime Time
    "N_dez4": (2.8e6, 5.2e6),            # 4.12.: Peak 6,1 Mio. gesamt, ~4,6 Mio. in Matches (TRACKER)
    "N_finale": (9.5e6, 14.0e6),         # 5.12.: 15,6-18 Mio. online, 12,3-13,3 Mio. in Matches, >10 Mio. BR (Agent 5)
    # Kisten pro Spieler pro 10 Min. (Populationsdurchschnitt, bezogen auf Gesamtzeit inkl. Lobby)
    "c_normal": (2.3, 7.0),
    "c_th": (3.5, 10.3),
    "c_finale": (4.8, 14.0),
    # verschiedene BR-Accounts 1.11.-4.12.
    "U_vor_finale": (40e6, 90e6),
}


def median_aus(name):
    lo, hi = VERTEILUNGEN[name]
    return math.sqrt(lo * hi)


PARAMS_BASIS = {
    # Drop-Chance pro Kiste, normales Match. OFFIZIELL (Fortnite Status / Epic-Hilfeartikel)
    "p_basis": 1 / 137_500,
    # Ø gleichzeitige Spieler in token-faehigen BR-Modi (Build+Zero Build, ranked/unranked).
    # SCHAETZUNG - wird durch Agent-5-Werte ersetzt.
    "N_normal": median_aus("N_normal"),
    "N_th_nachmittag": median_aus("N_th_nachmittag"),
    "N_th_abend": median_aus("N_th_abend"),
    "N_dez4": median_aus("N_dez4"),
    "N_finale": median_aus("N_finale"),
    # Kisten pro Spieler pro 10 Min. (Populationsdurchschnitt inkl. Lobby/Queue). SCHAETZUNG,
    # verankert an TRACKER-Daten (21-34 Kisten/Match bei selbst-selektierten Farmern) und Typical Gamer.
    "c_normal": median_aus("c_normal"),
    "c_th": median_aus("c_th"),
    "c_finale": median_aus("c_finale"),
    # Serverfaktor (Anteil effektiver Spielzeit). Finale: Login-/Matchmaking-Ausfall 17:27-17:38 MEZ = 11 von 120 Min.
    "s_normal": 0.98,
    "s_th": 0.97,
    "s_finale": 0.90,
    # Spieler-Anteile je Modus (Solo, Duo, Trio, Squad) - SCHAETZUNG (keine Playlist-Daten verfuegbar)
    "anteil_normal": [0.20, 0.25, 0.15, 0.40],
    "anteil_boost": [0.12, 0.22, 0.16, 0.50],   # Guides empfahlen Squads -> Verschiebung
    # tatsaechliche Ø-Teamgroesse je Modus (Fill nicht immer voll) - SCHAETZUNG
    "k_modus": [1.0, 1.95, 2.8, 3.5],
    # Anteil der Teammitglieder, die beim Fund noch im Match sind (Token geht an Team im selben Match) - SCHAETZUNG
    "f_bleib": 0.85,
    # Saettigung
    "U_vor_finale": median_aus("U_vor_finale"),  # verschiedene BR-Accounts 1.11.-4.12. - SCHAETZUNG
    "kappa_vor_finale": 0.4,    # starke Ungleichverteilung (Vielspieler/Farmer)
    "S_finale_min": 120.0,      # Ø Sessiondauer; verschiedene Spieler U = N*(1+T/S) (Agent 5, Little's Law)
    "kappa_finale": 1.0,
    "ueberlapp_anreicherung": 2.5,  # Token-Halter spielen ueberproportional im Finale mit
}


def m_squad(anteile, k_modus, f_bleib) -> float:
    """Ø Anzahl Empfaenger pro Fund (Spieler-gewichtet). Finder + (k-1)*f_bleib Teammitglieder."""
    return float(sum(a * (1 + (k - 1) * f_bleib) for a, k in zip(anteile, k_modus)))


def saettigung(erwartet, U, kappa):
    """Gamma-Poisson: Anteil Accounts mit >=1 Empfang, skaliert auf U Accounts."""
    lam = erwartet / U
    return U * (1 - (1 + lam / kappa) ** (-kappa))


def modell(params: dict) -> dict:
    """Deterministischer Modelllauf. Gibt Kisten, Funde, Empfaenger und Halter je Phase zurueck."""
    P = params
    p = P["p_basis"]
    _, min_normal = phasen_minuten()
    m_norm = m_squad(P["anteil_normal"], P["k_modus"], P["f_bleib"])
    m_boost = m_squad(P["anteil_boost"], P["k_modus"], P["f_bleib"])

    phasen = []
    # Normale Zeit
    kisten = P["N_normal"] * P["c_normal"] / 10 * min_normal * P["s_normal"]
    funde = kisten * p
    phasen.append(dict(name="normal (1.11.-5.12., ohne Boost-Fenster)", typ="normal", minuten=min_normal,
                       mult=1.0, N=P["N_normal"], c=P["c_normal"], s=P["s_normal"], m=m_norm,
                       kisten=kisten, funde=funde, empfaenger=funde * m_norm))
    # Boost-Fenster
    for i, (start, dauer, mult, typ, label, kommentar, p2x) in enumerate(BOOST_FENSTER):
        mult = basis_mult(mult, p2x)
        if typ == "finale":
            N, c, s = P["N_finale"], P["c_finale"], P["s_finale"]
        else:
            N = P["N_" + typ]
            c, s = P["c_th"], P["s_th"]
        kisten = N * c / 10 * dauer * s
        funde = kisten * p * mult
        phasen.append(dict(name=kommentar, typ=typ, minuten=dauer, mult=mult, N=N, c=c, s=s, m=m_boost,
                           kisten=kisten, funde=funde, empfaenger=funde * m_boost,
                           start_mez=start.astimezone(BER).strftime("%a %d.%m. %H:%M MEZ")))

    vor = [ph for ph in phasen if ph["typ"] != "finale"]
    fin = [ph for ph in phasen if ph["typ"] == "finale"][0]
    E_vor = sum(ph["empfaenger"] for ph in vor)
    H_vor = saettigung(E_vor, P["U_vor_finale"], P["kappa_vor_finale"])
    U_fin = P["N_finale"] * (1 + 120 / P["S_finale_min"])
    H_fin = saettigung(fin["empfaenger"], U_fin, P["kappa_finale"])
    ueberlapp = min(1.0, P["ueberlapp_anreicherung"] * H_vor / P["U_vor_finale"])
    gesamt = H_vor + H_fin * (1 - ueberlapp)

    def summe(typen):
        return sum(ph["empfaenger"] for ph in phasen if ph["typ"] in typen)

    return dict(
        phasen=phasen,
        m_squad_normal=m_norm, m_squad_boost=m_boost,
        empfaenger_normal=summe({"normal"}),
        empfaenger_samstag_th=summe({"th_nachmittag", "th_abend"}),
        empfaenger_dez4=summe({"dez4"}),
        empfaenger_finale_linear=fin["empfaenger"],
        halter_vor_finale=H_vor, halter_finale=H_fin, U_finale=U_fin,
        ueberlapp=ueberlapp, halter_gesamt=gesamt,
        kisten_gesamt=sum(ph["kisten"] for ph in phasen),
        funde_gesamt=sum(ph["funde"] for ph in phasen),
    )


# ---------------------------------------------------------------------------------------------
# 3) SENSITIVITAET
# ---------------------------------------------------------------------------------------------
C_GRID = [3, 5, 10, 20, 35]
N_GRID = [8e6, 10e6, 12e6, 14e6]


def sensitivitaet(params: dict):
    basis = modell(params)
    fin, ges = [], []
    for c in C_GRID:
        zf, zg = [], []
        for N in N_GRID:
            P = copy.deepcopy(params)
            P["c_finale"], P["N_finale"] = c, N
            r = modell(P)
            zf.append(round(r["halter_finale"]))
            zg.append(round(r["halter_gesamt"]))
        fin.append(zf)
        ges.append(zg)
    return fin, ges, basis


def sensitivitaet_nutzerannahmen(params: dict):
    """Gleiches Raster, aber mit Nutzerannahmen: alle in vollen 4er-Squads, alle bleiben, kein Ausfall."""
    P = copy.deepcopy(params)
    P["anteil_boost"] = [0, 0, 0, 1.0]
    P["k_modus"] = [1, 2, 3, 4]
    P["f_bleib"] = 1.0
    P["s_finale"] = 1.0
    P["S_finale_min"] = 1e9      # gleiche Leute die vollen 2 h (U = N), wie in der Nutzerrechnung
    P["kappa_finale"] = 1e6      # alle gleich intensiv
    tab = []
    for c in C_GRID:
        zeile = []
        for N in N_GRID:
            P["c_finale"], P["N_finale"] = c, N
            zeile.append(round(modell(P)["halter_finale"]))
        tab.append(zeile)
    return tab


# ---------------------------------------------------------------------------------------------
# 4) MONTE CARLO
# ---------------------------------------------------------------------------------------------
Z90 = 1.2815515655446004


def lognorm(rng, p10, p90, z):
    """Lognormal ueber P10/P90, gesteuert durch Standardnormal-Ziehung z (fuer Korrelation)."""
    mu = (math.log(p10) + math.log(p90)) / 2
    sigma = (math.log(p90) - math.log(p10)) / (2 * Z90)
    return np.exp(mu + sigma * z)


def montecarlo(n=200_000, seed=20261205):
    rng = np.random.default_rng(seed)
    p = PARAMS_BASIS["p_basis"]
    _, min_normal = phasen_minuten()

    # korrelierte Ziehungen: gemeinsamer Faktor fuer Spielerzahlen (rho=0,5) und Kistenraten (rho=0,6)
    zN = rng.standard_normal(n)
    zC = rng.standard_normal(n)

    def korr(zc, rho):
        return math.sqrt(rho) * zc + math.sqrt(1 - rho) * rng.standard_normal(n)

    N = {k: lognorm(rng, *VERTEILUNGEN[k], korr(zN, 0.5)) for k in
         ["N_normal", "N_th_nachmittag", "N_th_abend", "N_dez4", "N_finale"]}
    C = {k: lognorm(rng, *VERTEILUNGEN[k], korr(zC, 0.6)) for k in ["c_normal", "c_th", "c_finale"]}

    s_normal = rng.uniform(0.95, 1.0, n)
    s_th = rng.uniform(0.90, 1.0, n)
    s_fin = rng.triangular(0.80, 0.90, 0.97, n)

    a_norm = rng.dirichlet(np.array(PARAMS_BASIS["anteil_normal"]) * 40, n)
    a_boost = rng.dirichlet(np.array(PARAMS_BASIS["anteil_boost"]) * 40, n)
    k2 = rng.uniform(1.85, 2.0, n)
    k3 = rng.uniform(2.55, 3.0, n)
    k4 = rng.uniform(3.1, 3.85, n)
    f = rng.triangular(0.55, 0.85, 1.0, n)

    def m(a):
        return a[:, 0] + a[:, 1] * (1 + (k2 - 1) * f) + a[:, 2] * (1 + (k3 - 1) * f) + a[:, 3] * (1 + (k4 - 1) * f)

    m_norm, m_boost = m(a_norm), m(a_boost)

    E_normal = N["N_normal"] * C["c_normal"] / 10 * min_normal * s_normal * p * m_norm
    E_sat = np.zeros(n)
    E_dez4 = np.zeros(n)
    E_fin = np.zeros(n)
    for i, (start, dauer, mult, typ, _, _, p2x) in enumerate(BOOST_FENSTER):
        mu = mult if p2x is None else np.where(rng.random(n) < p2x, 2.0, 1.5)
        if typ == "finale":
            E_fin = N["N_finale"] * C["c_finale"] / 10 * dauer * s_fin * p * mu * m_boost
        elif typ == "dez4":
            E_dez4 = N["N_dez4"] * C["c_th"] / 10 * dauer * s_th * p * mu * m_boost
        else:
            E_sat = E_sat + N["N_" + typ] * C["c_th"] / 10 * dauer * s_th * p * mu * m_boost

    U_vor = lognorm(rng, *VERTEILUNGEN["U_vor_finale"], rng.standard_normal(n))
    kap_vor = rng.uniform(0.2, 0.8, n)
    E_vor = E_normal + E_sat + E_dez4
    H_vor = saettigung(E_vor, U_vor, kap_vor)
    S_fin = rng.uniform(60, 180, n)
    U_fin = N["N_finale"] * (1 + 120 / S_fin)
    H_fin = saettigung(E_fin, U_fin, rng.uniform(0.5, 2.0, n))
    ueb = np.minimum(1.0, rng.uniform(1.0, 5.0, n) * H_vor / U_vor)
    H_ges = H_vor + H_fin * (1 - ueb)

    def q(x):
        return {"p10": float(np.percentile(x, 10)), "p50": float(np.percentile(x, 50)),
                "p90": float(np.percentile(x, 90)), "mittel": float(np.mean(x))}

    # Treiberanalyse: Spearman-Rangkorrelation Eingang -> Ergebnis
    from scipy.stats import spearmanr
    eingaenge = {"N_normal": N["N_normal"], "c_normal": C["c_normal"], "N_finale": N["N_finale"],
                 "c_finale": C["c_finale"], "s_finale": s_fin, "m_squad_boost": m_boost,
                 "f_bleib": f, "U_vor_finale": U_vor}
    treiber = {"gesamt": {k: round(float(spearmanr(v, H_ges)[0]), 3) for k, v in eingaenge.items()},
               "finale": {k: round(float(spearmanr(v, H_fin)[0]), 3) for k, v in eingaenge.items()}}

    # Anteil Finale an Gesamt
    return {
        "laeufe": n, "seed": seed,
        "normal_linear": q(E_normal), "samstag_th_linear": q(E_sat), "dez4_linear": q(E_dez4),
        "halter_vor_finale": q(H_vor), "halter_finale": q(H_fin), "halter_gesamt": q(H_ges),
        "anteil_finale_an_gesamt": q(H_fin * (1 - ueb) / H_ges),
        "m_squad_boost": q(m_boost),
        "treiber_spearman": treiber,
    }


# ---------------------------------------------------------------------------------------------
# 5) PRUEFUNG DER NUTZER-RECHNUNG
# ---------------------------------------------------------------------------------------------
def nutzer_rechnung(params):
    p = 1 / 13_750
    kisten_spieler = 35 / 10 * 120
    kisten_squad = kisten_spieler * 4
    lam = kisten_squad * p
    exakt = 1 - (1 - p) ** kisten_squad
    poisson = 1 - math.exp(-lam)
    out = dict(kisten_pro_spieler=kisten_spieler, kisten_pro_squad=kisten_squad, lambda_linear=lam,
               p_squad_exakt=exakt, p_squad_poisson=poisson, jeder_n_te_squad_linear=1 / lam,
               jeder_n_te_squad_exakt=1 / exakt, halter_10mio_linear=10e6 * lam, halter_10mio_exakt=10e6 * exakt)
    # Variante: 35 Kisten/10 Min. gelten pro SQUAD (wie ein Team-Zaehler)
    out["halter_10mio_wenn_35_pro_squad"] = 10e6 * (1 - (1 - p) ** (35 / 10 * 120))

    # Schrittweise Korrektur (jeweils mit Saettigung, ausgehend von Nutzerannahmen)
    P = copy.deepcopy(params)
    P.update(anteil_boost=[0, 0, 0, 1.0], k_modus=[1, 2, 3, 4], f_bleib=1.0, s_finale=1.0,
             S_finale_min=1e9, c_finale=35.0, N_finale=10e6, kappa_finale=1e6)
    schritte = [("Nutzerannahmen (35/10 Min., volle 4er-Squads, 10 Mio. x 2 h, kein Ausfall)", modell(P)["halter_finale"])]
    P["c_finale"] = params["c_finale"]
    schritte.append((f"+ Kisten realistisch: {params['c_finale']:.1f}/10 Min. statt 35", modell(P)["halter_finale"]))
    P["anteil_boost"], P["k_modus"] = params["anteil_boost"], params["k_modus"]
    schritte.append(("+ Modusmix Solo/Duo/Trio/Squad, Squads nicht immer voll", modell(P)["halter_finale"]))
    P["f_bleib"] = params["f_bleib"]
    schritte.append((f"+ nur {params['f_bleib']:.0%} der Mitspieler noch im Match", modell(P)["halter_finale"]))
    P["s_finale"] = params["s_finale"]
    schritte.append((f"+ Serverstoerung (Faktor {params['s_finale']})", modell(P)["halter_finale"]))
    P["N_finale"] = params["N_finale"]
    schritte.append((f"+ Ø {params['N_finale']/1e6:.1f} Mio. in BR statt 10 Mio.", modell(P)["halter_finale"]))
    P["S_finale_min"], P["kappa_finale"] = params["S_finale_min"], params["kappa_finale"]
    schritte.append(("+ Rotation/Heterogenitaet (Saettigung)", modell(P)["halter_finale"]))
    out["korrekturschritte"] = [(t, round(v)) for t, v in schritte]
    return out


# ---------------------------------------------------------------------------------------------
# 6) WEITERE PLAUSIBILITAETSCHECKS
# ---------------------------------------------------------------------------------------------
def checks(params):
    res = {}
    # Typical Gamer: 197.180 Kisten (esports.gg) bis 02.12.; >97.000 bis 13.11. (Vice)
    tg = 197_180
    res["typical_gamer_lambda_basis"] = tg / 137_500
    res["typical_gamer_p_kein_token_bis_197k"] = math.exp(-tg / 137_500)
    res["typical_gamer_lambda_700k"] = tg / 700_000
    tage1, tage2 = 12.5, 19.0   # 1.11.-13.11. und 13.11.-2.12.
    for std in (8, 12):
        r1 = 97_000 / (tage1 * std)
        r2 = (tg - 97_000) / (tage2 * std)
        res[f"typical_gamer_kisten_pro_h_{std}h_tag"] = (round(r1), round(r2))
        res[f"typical_gamer_pro_10min_zaehler_{std}h_tag"] = (round(r1 / 6, 1), round(r2 / 6, 1))
        res[f"typical_gamer_pro_10min_pro_spieler_wenn_squadzaehler_{std}h_tag"] = (round(r1 / 24, 1), round(r2 / 24, 1))
    # Waere der Zaehler nur seine eigenen Kisten, haette sein 4er-Squad ~4x so viele geoeffnet:
    res["typical_gamer_p_kein_token_wenn_zaehler_nur_eigene"] = math.exp(-4 * tg / 137_500)

    # Beebom: 13.000-28.500 Halter bis 26.11.; 500-1.500/Tag
    stichtag = datetime(2026, 11, 26, 23, 59, tzinfo=ET)
    nm = normal_minuten_bis(stichtag)
    m_norm = m_squad(params["anteil_normal"], params["k_modus"], params["f_bleib"])
    m_boost = m_squad(params["anteil_boost"], params["k_modus"], params["f_bleib"])
    e = params["N_normal"] * params["c_normal"] / 10 * nm * params["s_normal"] * params["p_basis"] * m_norm
    for (s, d, mult, typ, _, _, p2x) in BOOST_FENSTER:
        if s < stichtag and typ in ("th_nachmittag", "th_abend"):
            e += (params["N_" + typ] * params["c_th"] / 10 * d * params["s_th"] * params["p_basis"]
                  * basis_mult(mult, p2x) * m_boost)
    res["modell_bis_26_11"] = e
    res["modell_pro_normalem_tag"] = params["N_normal"] * params["c_normal"] / 10 * 1440 * params["s_normal"] * params["p_basis"] * m_norm
    # Welche Kistenrate impliziert Beebom (1.000/Tag) bei unseren N und m?
    for p_name, pb in (("137500", 1 / 137_500), ("700000", 1 / 700_000)):
        kisten_tag = 1000 / m_norm / pb
        res[f"beebom_implizierte_kisten_pro_tag_bei_1zu{p_name}"] = kisten_tag
        res[f"beebom_implizierte_c_pro_10min_bei_1zu{p_name}"] = kisten_tag / (params["N_normal"] * 144)
    # Szenario 1:700.000 (Community-Wert) bei sonst gleichen Annahmen
    P = copy.deepcopy(params)
    P["p_basis"] = 1 / 700_000
    r = modell(P)
    res["szenario_1zu700000"] = dict(halter_vor_finale=r["halter_vor_finale"], halter_finale=r["halter_finale"],
                                     halter_gesamt=r["halter_gesamt"])
    # Angebotsgrenze: Kisten, die pro Match bei 100 Spielern noetig waeren
    res["kisten_pro_match_noetig_bei_35_pro_10min_und_14min_zyklus"] = 35 / 10 * 14 * 100
    res["kisten_pro_match_noetig_bei_basis_c_und_14min_zyklus"] = params["c_finale"] / 10 * 14 * 100
    return res


def main():
    gesamt_min, normal_min = phasen_minuten()
    r = modell(PARAMS_BASIS)
    sens_fin, sens_ges, _ = sensitivitaet(PARAMS_BASIS)
    sens_nutzer = sensitivitaet_nutzerannahmen(PARAMS_BASIS)
    mc = montecarlo()
    nut = nutzer_rechnung(PARAMS_BASIS)
    ch = checks(PARAMS_BASIS)

    print(f"Season-Fenster: {gesamt_min:,.0f} min, davon normal {normal_min:,.0f} min")
    print(f"m_squad normal={r['m_squad_normal']:.3f}  boost={r['m_squad_boost']:.3f}")
    print("\nPHASEN (Basis, linear, Empfaenger):")
    for ph in r["phasen"]:
        print(f"  {ph['name'][:62]:<62} T={ph['minuten']:>7.0f} N={ph['N']/1e6:5.1f}M c={ph['c']:4.1f} "
              f"mult={ph['mult']:4.1f} Kisten={ph['kisten']/1e9:7.2f} Mrd  Funde={ph['funde']:9,.0f}  Empf={ph['empfaenger']:9,.0f}")
    print(f"\n  Summe normal        : {r['empfaenger_normal']:,.0f}")
    print(f"  Summe Sa-TH         : {r['empfaenger_samstag_th']:,.0f}")
    print(f"  4.12. 3x            : {r['empfaenger_dez4']:,.0f}")
    print(f"  Finale linear       : {r['empfaenger_finale_linear']:,.0f}")
    print(f"  Halter vor Finale   : {r['halter_vor_finale']:,.0f}")
    print(f"  Halter Finale       : {r['halter_finale']:,.0f}  (U_finale={r['U_finale']/1e6:.1f} Mio)")
    print(f"  Ueberlapp           : {r['ueberlapp']:.3%}")
    print(f"  HALTER GESAMT       : {r['halter_gesamt']:,.0f}")
    print(f"  Kisten gesamt       : {r['kisten_gesamt']/1e9:,.1f} Mrd, Funde gesamt {r['funde_gesamt']:,.0f}")

    def tab(t, titel):
        print(f"\n{titel}")
        print("  c/10min | " + " | ".join(f"{n/1e6:>5.0f} Mio" for n in N_GRID))
        for c, z in zip(C_GRID, t):
            print(f"  {c:>7} | " + " | ".join(f"{v:>9,}" for v in z))

    tab(sens_fin, "SENSITIVITAET FINALE (Halter, Basisannahmen Squad/Server)")
    tab(sens_ges, "SENSITIVITAET GESAMT (Finale + Basis vor Finale, mit Ueberlapp)")
    tab(sens_nutzer, "SENSITIVITAET FINALE mit Nutzerannahmen (volle 4er, kein Ausfall)")

    print("\nMONTE CARLO:", json.dumps({k: v for k, v in mc.items()}, indent=1, default=float))
    print("\nNUTZER-RECHNUNG:", json.dumps(nut, indent=1, ensure_ascii=False))
    print("\nCHECKS:", json.dumps(ch, indent=1, default=float))

    out = {
        "erstellt": "2026-12-06T00:35+01:00",
        "modellformel": ("Halter = Saettigung( Summe_i N_i * c_i/10 * T_i * s_i * p_basis * mult_i * m_squad ) ; "
                         "m_squad = Summe_mod anteil_mod*(1+(k_mod-1)*f_bleib)"),
        "zeit": {"season_minuten": gesamt_min, "normal_minuten": normal_min},
        "parameter_basis": PARAMS_BASIS,
        "mc_verteilungen_p10_p90": VERTEILUNGEN,
        "basis": {k: v for k, v in r.items() if k != "phasen"},
        "phasen": [{k: (v if not isinstance(v, float) else round(v, 4)) for k, v in ph.items()} for ph in r["phasen"]],
        "sensitivitaet": {"c_pro_10min": C_GRID, "N_finale": N_GRID, "finale": sens_fin, "gesamt": sens_ges,
                          "finale_nutzerannahmen": sens_nutzer},
        "montecarlo": mc,
        "nutzer_rechnung": nut,
        "checks": ch,
    }
    pfad = Path(__file__).with_name("agent6_ergebnisse.json")
    pfad.write_text(json.dumps(out, indent=2, ensure_ascii=False, default=float))
    print(f"\ngeschrieben: {pfad}")


if __name__ == "__main__":
    main()
