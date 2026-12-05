#!/usr/bin/env python3
"""
Agent 3 - Wert & Umrechnungen zum Fortnite "Pirate Shop Access"-Token (Piraten-Token).

Alle Rechnungen sind parametrisiert, damit sie mit finalen Shop-Daten (paralleler Agent)
neu laufen koennen. Nur Standardbibliothek.

Ausfuehren:
    python3 agent3_wert.py
    python3 agent3_wert.py --shopdaten pfad/zu/shop_tage.json   # optional, echte Tagesdaten

Format fuer --shopdaten (Liste von Shop-Tagen, jeder Tag = Liste von Angeboten):
    [ {"datum": "2026-12-05",
       "angebote": [ {"id": "CID_123", "typ": "outfit", "preis": 1500, "bundle": false}, ... ]},
      ... ]
    - "id" muss ueber Tage stabil sein (z. B. fortnite-api.com Cosmetic-ID / offerId)
    - "bundle": true -> wird fuer den Netto-Wert (ohne Doppelzaehlung) ignoriert

Labels in der Ausgabe:
    OFFIZIELL (Epic / Bundesregierung), TRACKER, LEAK, PRESSE, SCHAETZUNG (eigene Rechnung)
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# 0) EINGANGSDATEN (mit Label + Quelle)
# ---------------------------------------------------------------------------
QUELLEN = {
    "epic_preis": "https://www.fortnite.com/news/fortnite-v-bucks-price-increase?lang=de",
    "pcgames": "https://www.pcgames.de/Fortnite-Spiel-16272/News/Epic-Games-erhoeht-Preise-fuer-V-Bucks-1521658/",
    "guided": "https://guided.news/spielangebot/weniger-v-bucks-fuers-gleiche-geld-so-holst-du-nach-der-preiserhoehung-noch-das-meiste-raus/",
    "epic_rewards": "https://store.epicgames.com/discover/v-bucks",
    "mindestlohn": "https://www.bundesregierung.de/breg-de/aktuelles/mindestlohn-steigt-2391010",
    "crew": "https://www.epicgames.com/help/c-34254770/c-39884448/was-andert-sich-am-05-12-2026-bei-der-fortnite-crew-a19484226?lang=de",
    "gamesgg_wert": "https://games.gg/fortnite/guides/how-much-is-a-pirate-token-worth/",
    "beebom_wert": "https://beebom.com/how-much-is-the-fortnite-pirate-token-worth/",
    "allthings_shop": "https://allthings.how/fortnite-item-shop-today/",
    "beebom_skins": "https://beebom.com/how-many-fortnite-skins-total-count/",
    "gamespace_preise": "https://gamespace.com/all-articles/news/v-bucks-cost-more-in-2026-what-should-you-buy-first/",
}

# V-Bucks-Pakete Deutschland seit 19.03.2026 (PRESSE pcgames/guided.news, deckungsgleich mit
# Epic-Ankuendigung; EUR-Betraege unveraendert, Mengen reduziert)
PAKETE = [
    # (name, vbucks, eur, vbucks_vor_19_03_2026)
    ("800 V-Bucks", 800, 8.99, 1000),
    ("2.400 V-Bucks", 2400, 22.99, 2800),
    ("4.500 V-Bucks", 4500, 36.99, 5000),
    ("12.500 V-Bucks", 12500, 89.99, 13500),
]
EXAKT_BETRAG = (50, 0.99)        # OFFIZIELL: 0,99 EUR je 50 V-Bucks ("Genauer Betrag"), vorher ~0,50 EUR
EPIC_REWARDS_QUOTE = 0.20        # OFFIZIELL: 20 % zurueck als Epic Rewards (nur Epic-Zahlungssystem)

MINDESTLOHN_2026 = 13.90         # OFFIZIELL bundesregierung.de, EUR brutto/h seit 01.01.2026
MINDESTLOHN_2027 = 14.60         # OFFIZIELL bundesregierung.de, ab 01.01.2027
MINIJOB_GRENZE_2026 = 603.0      # OFFIZIELL bundesregierung.de, EUR/Monat
BATTLE_PASS_VB = 800             # OFFIZIELL (Epic, seit 19.03.2026; vorher 1.000)
CREW_VB_STUFEN = {"Core (1-2 Mon.)": 1000, "Bronze": 1200, "Silber": 1400, "Gold (12+ Mon.)": 1600}  # OFFIZIELL ab 05.12.2026
CREW_PREIS_USD = 11.99           # OFFIZIELL (US-Preis, Epic-Hilfe); EUR-Preis NICHT live verifiziert
CREW_PREIS_EUR_ANNAHME = 11.99   # SCHAETZUNG: Annahme analog zur 1:1-Zahlengleichheit der V-Bucks-Pakete ($8.99 <-> 8,99 EUR)


# ---------------------------------------------------------------------------
# 1) V-BUCKS -> EURO
# ---------------------------------------------------------------------------
def euro_pro_vbuck(pakete=PAKETE, rewards=0.0):
    """Euro je V-Buck je Paket, optional abzueglich Epic-Rewards-Rueckerstattung."""
    return {n: eur * (1 - rewards) / vb for n, vb, eur, _ in pakete}


def guenstigste_kombination(ziel_vb: int, pakete=PAKETE, exakt=EXAKT_BETRAG, mit_exakt=True):
    """Minimale Euro-Kosten, um MINDESTENS ziel_vb V-Bucks zu besitzen.

    V-Bucks sind nicht stueckweise kaufbar -> unbeschraenktes Rucksackproblem (Ueberdeckung).
    Gerechnet in 50er-Einheiten (alle Paketgroessen sind Vielfache von 50).
    Fuer grosse Ziele: Rest ueber 12.500er-Pakete, DP nur fuer den Rest (< 4 * 12.500).
    """
    einheit = 50
    opts = [(n, vb // einheit, eur) for n, vb, eur, _ in pakete]
    if mit_exakt:
        opts.append(("Genauer Betrag 50", exakt[0] // einheit, exakt[1]))
    ziel = math.ceil(ziel_vb / einheit)
    gross = max(opts, key=lambda o: o[1])
    # Grosse Ziele: so viele Grosspakete vorab, dass Rest-DP klein bleibt
    vorab = max(0, ziel // gross[1] - 3)
    rest = ziel - vorab * gross[1]
    INF = float("inf")
    kosten = [INF] * (rest + gross[1] + 1)
    wahl = [None] * len(kosten)
    kosten[0] = 0.0
    for z in range(1, len(kosten)):
        for o in opts:
            vorher = max(0, z - o[1])
            k = kosten[vorher] + o[2]
            if k < kosten[z] - 1e-9:
                kosten[z], wahl[z] = k, (o, vorher)
    # Ueberdeckung: billigste Loesung fuer z >= rest
    best_z = min(range(rest, len(kosten)), key=lambda z: kosten[z])
    zaehler = {}
    z = best_z
    while z > 0:
        o, vorher = wahl[z]
        zaehler[o[0]] = zaehler.get(o[0], 0) + 1
        z = vorher
    if vorab:
        zaehler[gross[0]] = zaehler.get(gross[0], 0) + vorab
    total_eur = kosten[best_z] + vorab * gross[2]
    total_vb = (best_z + vorab * gross[1]) * einheit
    return round(total_eur, 2), total_vb, zaehler


def vb_in_euro_spanne(vb):
    """(billigster Listenpreis 12.500er, mit Epic Rewards, teuerstes 800er, reale Paketkombi)."""
    e = euro_pro_vbuck()
    e_r = euro_pro_vbuck(rewards=EPIC_REWARDS_QUOTE)
    kombi = guenstigste_kombination(vb)
    return {
        "eur_12500er_linear": vb * e["12.500 V-Bucks"],
        "eur_12500er_mit_rewards": vb * e_r["12.500 V-Bucks"],
        "eur_800er_linear": vb * e["800 V-Bucks"],
        "eur_reale_kombi": kombi[0],
        "kombi": kombi,
    }


# ---------------------------------------------------------------------------
# 2) WERT EINES 14-TAGE-FENSTERS (Modell)
# ---------------------------------------------------------------------------
@dataclass
class FensterSzenario:
    name: str
    items_tag1: int                 # Angebote im Shop am Aktivierungstag
    wert_tag1_vb: float             # Summe Listenpreise Tag 1 (inkl. Bundles)
    resets_im_fenster: int          # Shop-Resets (00:00 UTC) innerhalb des Fensters
    verweildauer_tage: float        # mittlere Verweildauer eines Angebots im Shop
    wert_neues_angebot_vb: float    # mittlerer Listenpreis eines neu hinzukommenden Angebots
    bundle_doppelanteil: float      # Anteil des Listenwerts, der Bundles = Doppelzaehlung ist
    berechtigt_anteil: float        # Anteil per Token claimbar (Echtgeld-Angebote etc. ausgeschlossen)
    outfits_tag1: int
    outfit_preis_vb: float          # mittlerer Outfit-Preis
    extra_neue_outfits: int = 0     # Sonder-Schub (Kapitelstart, Grossevent)

    def zugaenge_pro_reset(self):
        return self.items_tag1 / self.verweildauer_tage

    def wert_brutto(self):
        return self.wert_tag1_vb + self.resets_im_fenster * self.zugaenge_pro_reset() * self.wert_neues_angebot_vb

    def items_brutto(self):
        return self.items_tag1 + self.resets_im_fenster * self.zugaenge_pro_reset()

    def wert_netto(self):
        return self.wert_brutto() * (1 - self.bundle_doppelanteil) * self.berechtigt_anteil

    def outfits(self):
        return self.outfits_tag1 + self.resets_im_fenster * self.outfits_tag1 / self.verweildauer_tage + self.extra_neue_outfits

    def outfit_wert(self):
        return self.outfits() * self.outfit_preis_vb


# Kalibrierung:
#  - games.gg (PRESSE): 18.11.2026 -> 373 Angebote, 258.100 VB; +~493.000 VB in 13 Folgetagen
#    => ~37.900 VB je Reset; 258.100/373 = 692 VB je Angebot => ~55 Zugaenge/Reset => Verweildauer ~6,8 d
#  - allthings.how (PRESSE): 26.07.2026: 336 Items, 41 Outfits, 26 Bundles, 123 Musik-Tracks;
#                             06.07.2026: 353 Items, 56 Outfits, 30 Bundles
#  - Beebom (PRESSE): 600.000-1.200.000 VB je 14 Tage
#  - Aktivierung Nutzer 05.12.2026 ~19:25 MEZ = 18:25 UTC -> Ende 19.12. 18:25 UTC
#    -> Shop-Resets 06.12. ... 19.12. 00:00 UTC = 14 Resets, 15 verschiedene Shop-Tage
SZENARIEN_2026 = [
    FensterSzenario("niedrig", items_tag1=336, wert_tag1_vb=336 * 692, resets_im_fenster=14,
                    verweildauer_tage=8.0, wert_neues_angebot_vb=650, bundle_doppelanteil=0.30,
                    berechtigt_anteil=0.90, outfits_tag1=41, outfit_preis_vb=1300, extra_neue_outfits=0),
    FensterSzenario("mittel", items_tag1=373, wert_tag1_vb=258_100, resets_im_fenster=14,
                    verweildauer_tage=373 / (493_000 / 13 / 692), wert_neues_angebot_vb=692,
                    bundle_doppelanteil=0.25, berechtigt_anteil=0.95, outfits_tag1=48,
                    outfit_preis_vb=1475, extra_neue_outfits=10),
    FensterSzenario("hoch", items_tag1=373, wert_tag1_vb=258_100, resets_im_fenster=14,
                    verweildauer_tage=4.5, wert_neues_angebot_vb=740, bundle_doppelanteil=0.20,
                    berechtigt_anteil=1.00, outfits_tag1=56, outfit_preis_vb=1600, extra_neue_outfits=20),
]


def wert_aus_tagesdaten(tage):
    """Echter Fensterwert aus Tagesdaten: jede ID nur einmal (Vereinigungsmenge)."""
    brutto, netto, outfits = {}, {}, {}
    for tag in tage:
        for a in tag["angebote"]:
            brutto[a["id"]] = a["preis"]
            if not a.get("bundle"):
                netto[a["id"]] = a["preis"]
                if a.get("typ") == "outfit":
                    outfits[a["id"]] = a["preis"]
    return {
        "angebote_unique": len(brutto), "wert_brutto_vb": sum(brutto.values()),
        "items_unique_ohne_bundles": len(netto), "wert_netto_vb": sum(netto.values()),
        "outfits_unique": len(outfits), "outfit_wert_vb": sum(outfits.values()),
    }


# Persoenlicher Wert (c): was der Nutzer wirklich nutzen/haben will
PERSOENLICH = {
    #            Outfits, andere Items, Preis Outfit, Preis anderes Item, Ersparnis-EUR (haette sonst gekauft)
    "niedrig": (10, 20, 1475, 450, 0),
    "mittel":  (30, 60, 1475, 450, 50),
    "hoch":    (80, 200, 1500, 500, 200),
}


# ---------------------------------------------------------------------------
# 3) 2027-FENSTER: SAISONALITAET + UEBERSCHNEIDUNG
# ---------------------------------------------------------------------------
# Monatsfaktor fuer NEUE Shop-Outfits (1,0 = Jahresmittel). SCHAETZUNG, Vertrauen niedrig:
# qualitatives Muster frueherer Jahre (Season-Starts ~Maerz/Juni/Aug., Star-Wars-Mai,
# Geburtstag Sept., Fortnitemares Okt., Kapitelstart Ende Nov./Anf. Dez., Winterfest Mitte Dez.).
# Live belegt sind nur: Kapitel-7-S1-Ende ~18./19.03.2026 (PRESSE vice.com) und
# Kapitel-8-Start 05./06.12.2026 (PRESSE theclick.gg / Epic-Status).
MONATE = [
    # (Monat, Faktor neue Outfits, Faktor Shop-Groesse/Rotation, saisonaler Anteil der Wiederholungen,
    #  P(saisonale Wiederholung war schon im Dez-2026-Fenster), Anlass)
    ("Jan", 0.70, 0.95, 0.10, 0.40, "Winterfest-Ausklang, Lunar New Year (spaet Jan./Feb.)"),
    ("Feb", 0.90, 1.00, 0.15, 0.03, "Valentinstag, Lunar New Year"),
    ("Mrz", 1.30, 1.10, 0.05, 0.02, "Season-Start (2026: ~19./20.03.)"),
    ("Apr", 0.80, 1.00, 0.10, 0.02, "Fruehling/Ostern"),
    ("Mai", 1.10, 1.05, 0.10, 0.02, "Star-Wars-Monat (4. Mai), Mini-Season moeglich"),
    ("Jun", 1.30, 1.10, 0.05, 0.02, "Season-Start Sommer"),
    ("Jul", 0.90, 1.00, 0.10, 0.02, "Sommer-Event"),
    ("Aug", 1.10, 1.05, 0.05, 0.02, "Season-Start Spaetsommer"),
    ("Sep", 0.90, 1.00, 0.10, 0.02, "Geburtstag, Schulstart"),
    ("Okt", 1.40, 1.10, 0.35, 0.03, "Fortnitemares (Halloween-Skins kehren zurueck)"),
    ("Nov", 0.80, 1.00, 0.10, 0.05, "Kapitel-Finale-Vorlauf"),
    ("Dez1-15", 1.60, 1.15, 0.30, 0.50, "Kapitelstart + Winter-Skins (Ueberschneidung mit Dez-2026!)"),
]


@dataclass
class UeberschneidungsParameter:
    pool_shop_outfits: int = 1850      # Shop-Outfits im Rotationspool (SCHAETZUNG: ~2.642 Outfits gesamt
                                       # Mai 2026 lt. Beebom x ~70 % Shop-Anteil)
    outfits_pro_tag: float = 48        # Outfits gleichzeitig im Shop (PRESSE allthings.how: 41-56)
    verweildauer: float = 6.0          # Tage pro Auftritt (SCHAETZUNG, kalibriert an games.gg)
    gamma_form: float = 0.6            # Heterogenitaet der Auftrittsraten (klein = wenige Dauerbrenner)
    persistenz: float = 0.7            # 0 = Beliebtheit 2026/2027 unabhaengig, 1 = identisch
    neue_outfits_pro_jahr: float = 265 # SCHAETZUNG: Beebom 2.554 (Feb 26) -> 2.642 (Mai 26) ~ +350/J. x 75 % Shop
    neue_2026_fenster: float = 25      # neue Outfits im Dez-2026-Fenster (Kapitelstart), SCHAETZUNG
    lambda_neu_pro_jahr: float = 3.0   # Auftritte/Jahr eines neuen Outfits im Folgejahr, SCHAETZUNG
    fenster_tage: int = 14


def _gamma_momente(m, k, t):
    """E[q], E[q^2] fuer q = 1-exp(-lambda*t), lambda ~ Gamma(Form k, Mittel m)."""
    theta = m / k
    e1 = 1 - (1 + theta * t) ** (-k)
    e2 = 1 - 2 * (1 + theta * t) ** (-k) + (1 + 2 * theta * t) ** (-k)
    return e1, e2


def ueberschneidung(monat_idx: int, p: UeberschneidungsParameter = UeberschneidungsParameter()):
    _, f_neu, f_shop, saison_anteil, p_saison, _ = MONATE[monat_idx]
    D = p.outfits_pro_tag * f_shop
    m = D * 365 / (p.pool_shop_outfits * p.verweildauer)       # mittlere Auftritte/Jahr
    t = (p.fenster_tage + p.verweildauer - 1) / 365              # Sichtfenster
    e1, e2 = _gamma_momente(m, p.gamma_form, t)
    wiederholungen = p.pool_shop_outfits * e1                     # unique alte Outfits im Fenster
    p_unabh = _gamma_momente(p.outfits_pro_tag * 365 / (p.pool_shop_outfits * p.verweildauer),
                             p.gamma_form, t)[0]
    p_korr = e2 / e1
    p_allg = p_unabh + p.persistenz * (p_korr - p_unabh)
    neu27 = p.neue_outfits_pro_jahr * p.fenster_tage / 365 * f_neu
    # Outfits, die im Dez-2026-Fenster NEU waren und 2027 im Fenster wiederkehren (waren sicher 2026 drin)
    q_neu26 = 1 - math.exp(-p.lambda_neu_pro_jahr * t)
    ov_neu26 = p.neue_2026_fenster * q_neu26
    wdh_saison = wiederholungen * saison_anteil
    wdh_allg = wiederholungen - wdh_saison
    overlap = wdh_allg * p_allg + wdh_saison * p_saison + ov_neu26
    u27 = wiederholungen + neu27 + ov_neu26
    return {
        "monat": MONATE[monat_idx][0], "anlass": MONATE[monat_idx][5],
        "outfits_im_fenster": u27, "davon_neu": neu27, "davon_wdh": wiederholungen + ov_neu26,
        "p_wdh_schon_2026": overlap / (wiederholungen + ov_neu26),
        "erwartete_doppelte": overlap, "effektiv_neu_fuer_nutzer": u27 - overlap,
    }


def fenster_2026_outfits(p: UeberschneidungsParameter = UeberschneidungsParameter()):
    """Unique Outfits im Dez-2026-Fenster nach dem gleichen Pool-Modell (Konsistenzcheck)."""
    m = p.outfits_pro_tag * 1.15 * 365 / (p.pool_shop_outfits * p.verweildauer)
    t = (p.fenster_tage + p.verweildauer - 1) / 365
    e1, _ = _gamma_momente(m, p.gamma_form, t)
    return p.pool_shop_outfits * e1 + p.neue_2026_fenster


def export_tabellen():
    """Tabellen fuer agent3_fakten.json (vbucks_pakete, monats_saisonalitaet)."""
    e = euro_pro_vbuck()
    e_r = euro_pro_vbuck(rewards=EPIC_REWARDS_QUOTE)
    pakete = []
    for n, vb, preis, alt in PAKETE:
        pakete.append({
            "paket": n, "vbucks": vb, "eur": preis, "vbucks_vor_19_03_2026": alt,
            "cent_pro_vbuck": round(e[n] * 100, 3),
            "cent_pro_vbuck_mit_20pct_epic_rewards": round(e_r[n] * 100, 3),
            "epic_rewards_eur": math.floor(preis * EPIC_REWARDS_QUOTE * 100) / 100,
            "label": "PRESSE (EUR-Betraege; Mengen deckungsgleich mit OFFIZIELL Epic-Ankuendigung)",
            "quellen": [QUELLEN["epic_preis"], QUELLEN["pcgames"], QUELLEN["guided"]],
        })
    pakete.append({
        "paket": "Genauer Betrag", "vbucks": 50, "eur": 0.99, "vbucks_vor_19_03_2026": 50,
        "cent_pro_vbuck": 1.98, "cent_pro_vbuck_mit_20pct_epic_rewards": None, "epic_rewards_eur": None,
        "label": "OFFIZIELL (0,99 EUR* je 50 V-Bucks, *oder regionale Werte; vorher ~0,50 EUR)",
        "quellen": [QUELLEN["epic_preis"]],
    })
    p = UeberschneidungsParameter()
    saison = []
    for i, m in enumerate(MONATE):
        r = ueberschneidung(i, p)
        saison.append({
            "monat": m[0], "anlass": m[5], "faktor_neue_outfits": m[1], "faktor_shopgroesse": m[2],
            "saisonaler_anteil_wiederholungen": m[3], "p_saisonale_wdh_schon_dez2026": m[4],
            "modell_outfits_im_14d_fenster": round(r["outfits_im_fenster"]),
            "modell_neue_outfits": round(r["davon_neu"], 1),
            "modell_p_wdh_schon_2026_pct": round(r["p_wdh_schon_2026"] * 100, 1),
            "modell_erwartet_doppelt": round(r["erwartete_doppelte"], 1),
            "modell_effektiv_neu": round(r["effektiv_neu_fuer_nutzer"]),
            "label": "SCHAETZUNG", "vertrauen": "niedrig",
        })
    return pakete, saison


# ---------------------------------------------------------------------------
# AUSGABE
# ---------------------------------------------------------------------------
def eur(x):
    return f"{x:,.2f} EUR".replace(",", "X").replace(".", ",").replace("X", ".")


def zahl(x, nk=0):
    s = f"{x:,.{nk}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shopdaten", help="JSON mit echten Shop-Tagesdaten (Format siehe Docstring)")
    args = ap.parse_args()

    print("=" * 100)
    print("1) V-BUCKS-PAKETE DEUTSCHLAND (seit 19.03.2026)  [PRESSE pcgames/guided.news; Epic-Tabelle]")
    print("=" * 100)
    e = euro_pro_vbuck()
    e_r = euro_pro_vbuck(rewards=EPIC_REWARDS_QUOTE)
    print(f"{'Paket':<16}{'EUR':>8}{'VB vorher':>11}{'Cent/VB':>9}{'mit 20% Rewards':>17}{'VB je EUR':>11}{'Verlust ggü. alt':>18}")
    for n, vb, preis, alt in PAKETE:
        print(f"{n:<16}{zahl(preis,2):>8}{zahl(alt):>11}{zahl(e[n]*100,3):>9}{zahl(e_r[n]*100,3):>17}"
              f"{zahl(vb/preis,1):>11}{zahl((1-vb/alt)*100,1)+' %':>18}")
    print(f"Genauer Betrag: {zahl(EXAKT_BETRAG[1]/EXAKT_BETRAG[0]*100,3)} Cent/VB (0,99 EUR je 50)  [OFFIZIELL]")
    print(f"Kleinstes vs. groesstes Paket: {zahl(e['800 V-Bucks']/e['12.500 V-Bucks'],3)}x teurer je V-Buck")
    print("Epic Rewards (Epic-Zahlungssystem PC/Web/Mobile, NICHT Konsole):",
          ", ".join(f"{eur(p[2])} -> +{eur(math.floor(p[2]*EPIC_REWARDS_QUOTE*100)/100)}" for p in PAKETE))
    print("\nReale Kosten (V-Bucks nicht stueckweise kaufbar; billigste Paketkombi inkl. 'Genauer Betrag'):")
    for ziel in (800, 1000, 1500, 2000, 2800, 10_000, 100_000):
        k = guenstigste_kombination(ziel)
        k2 = guenstigste_kombination(ziel, mit_exakt=False)
        print(f"  {zahl(ziel):>8} VB -> {eur(k[0]):>14} ({zahl(k[1])} VB: {k[2]})   ohne 'Genauer Betrag': {eur(k2[0])} {k2[2]}")

    print("\n" + "=" * 100)
    print("2) WERT DES DEZ-2026-FENSTERS (05.12. 19:25 MEZ -> 19.12. 19:25 MEZ; 14 Resets, 15 Shop-Tage)  [SCHAETZUNG]")
    print("=" * 100)
    ergebnisse = {}
    for s in SZENARIEN_2026:
        r = {
            "angebote": s.items_brutto(), "brutto": s.wert_brutto(), "netto": s.wert_netto(),
            "outfits": s.outfits(), "outfit_wert": s.outfit_wert(),
        }
        ergebnisse[s.name] = r
        print(f"\nSzenario {s.name.upper()}: Tag1 {s.items_tag1} Angebote / {zahl(s.wert_tag1_vb)} VB; "
              f"Verweildauer {s.verweildauer_tage:.1f} d -> {s.zugaenge_pro_reset():.0f} Zugaenge/Reset")
        for lbl, vb in (("(a) alles 1x, Listensumme brutto (games.gg-Methode)", r["brutto"]),
                        ("(a') alles 1x, netto (ohne Bundle-Doppelzaehlung, nur claimbar)", r["netto"]),
                        ("(b) nur Outfits", r["outfit_wert"])):
            sp = vb_in_euro_spanne(vb)
            print(f"  {lbl:<66} {zahl(vb):>10} VB | {eur(sp['eur_12500er_linear']):>14} (12.500er) | "
                  f"{eur(sp['eur_800er_linear']):>14} (800er) | real {eur(sp['eur_reale_kombi'])}")
        print(f"  -> ~{r['angebote']:.0f} Angebote, ~{r['outfits']:.0f} verschiedene Outfits im Fenster")

    print("\nVergleich PRESSE-Schaetzungen: games.gg 751.000 VB (18.11.-Aktivierung, 13 Folgetage) | "
          "Beebom 600.000-1.200.000 VB | iGeeksBlog 650.000-700.000 VB")
    mittel_gamesgg = 258_100 + 493_000
    print(f"games.gg 751.100 VB -> {eur(vb_in_euro_spanne(mittel_gamesgg)['eur_12500er_linear'])} (12.500er) / "
          f"{eur(vb_in_euro_spanne(mittel_gamesgg)['eur_800er_linear'])} (800er)")

    print("\n(c) Realistischer persoenlicher Wert  [SCHAETZUNG]")
    for name, (o, a, po, pa, ersparnis) in PERSOENLICH.items():
        vb = o * po + a * pa
        sp = vb_in_euro_spanne(vb)
        print(f"  {name:<8}: {o:>3} Outfits + {a:>3} andere Items = {zahl(vb):>7} VB -> "
              f"{eur(sp['eur_12500er_linear'])} bis {eur(sp['eur_800er_linear'])} Listenwert; "
              f"echte Ersparnis (haette sonst ausgegeben): ~{ersparnis} EUR")

    print("\n" + "=" * 100)
    print("3) 2027-FENSTER: SAISONALITAET + 4) UEBERSCHNEIDUNG MIT DEZ-2026  [SCHAETZUNG, Vertrauen niedrig]")
    print("=" * 100)
    p = UeberschneidungsParameter()
    u26 = fenster_2026_outfits(p)
    print(f"Dez-2026-Fenster (Pool-Modell): ~{u26:.0f} verschiedene Outfits (davon ~{p.neue_2026_fenster:.0f} neu)")
    print(f"{'Monat':<9}{'Outfits':>8}{'neu':>6}{'Wdh':>6}{'P(Wdh schon 2026)':>19}{'doppelt':>9}{'effektiv neu':>13}"
          f"{'beide Fenster unique':>22}  Anlass")
    zeilen = []
    for i in range(len(MONATE)):
        r = ueberschneidung(i, p)
        r["beide_unique"] = u26 + r["effektiv_neu_fuer_nutzer"]
        zeilen.append(r)
        print(f"{r['monat']:<9}{r['outfits_im_fenster']:>8.0f}{r['davon_neu']:>6.1f}{r['davon_wdh']:>6.0f}"
              f"{r['p_wdh_schon_2026']*100:>18.1f}%{r['erwartete_doppelte']:>9.1f}{r['effektiv_neu_fuer_nutzer']:>13.0f}"
              f"{r['beide_unique']:>22.0f}  {r['anlass']}")
    best = sorted(zeilen, key=lambda r: -r["effektiv_neu_fuer_nutzer"])[:3]
    print("Top 3 nach effektiv neuen Outfits:", ", ".join(f"{r['monat']} ({r['effektiv_neu_fuer_nutzer']:.0f})" for r in best))

    print("\nSensitivitaet (Monat Okt vs. Dez1-15 vs. Mai):")
    varianten = {
        "Basis": {},
        "wenig Heterogenitaet (gamma_form=2)": {"gamma_form": 2.0},
        "starke Heterogenitaet (gamma_form=0.3)": {"gamma_form": 0.3},
        "Persistenz 0 (Beliebtheit unabh.)": {"persistenz": 0.0},
        "kleiner Pool 1.400": {"pool_shop_outfits": 1400},
        "grosser Pool 2.300": {"pool_shop_outfits": 2300},
        "Verweildauer 4 d": {"verweildauer": 4.0},
        "Verweildauer 8 d": {"verweildauer": 8.0},
    }
    idx = {m[0]: i for i, m in enumerate(MONATE)}
    for name, kw in varianten.items():
        pv = UeberschneidungsParameter(**kw)
        u = fenster_2026_outfits(pv)
        werte = []
        for mon in ("Okt", "Dez1-15", "Mai"):
            r = ueberschneidung(idx[mon], pv)
            werte.append(f"{mon}: {r['outfits_im_fenster']:.0f} Outfits, P={r['p_wdh_schon_2026']*100:.0f}%, "
                         f"doppelt {r['erwartete_doppelte']:.0f}, eff. neu {r['effektiv_neu_fuer_nutzer']:.0f}")
        print(f"  {name:<40} (2026: {u:.0f})  " + " | ".join(werte))

    print("\nWert 2027-Fenster in VB (mittleres Szenario x Monatsfaktor Shop-Groesse), Euro mit 12.500er:")
    mittel = SZENARIEN_2026[1]
    for mon in ("Jan", "Mrz", "Mai", "Jun", "Okt", "Dez1-15"):
        f = MONATE[idx[mon]][2]
        vb = mittel.wert_brutto() / 1.15 * f       # 2026-Fenster war Kapitelstart (Faktor 1,15)
        r = ueberschneidung(idx[mon], p)
        anteil_doppelt = r["erwartete_doppelte"] / r["outfits_im_fenster"]
        vb_eff = vb * (1 - anteil_doppelt)
        print(f"  {mon:<8} brutto {zahl(vb):>9} VB = {eur(vb_in_euro_spanne(vb)['eur_12500er_linear']):>14} | "
              f"ohne bereits Besessenes (Outfit-Doppelquote {anteil_doppelt*100:.0f} %): {zahl(vb_eff):>9} VB")

    print("\n" + "=" * 100)
    print("5) LUSTIGE VERGLEICHE  [SCHAETZUNG auf Basis OFFIZIELL-Werten]")
    print("=" * 100)
    for name in ("niedrig", "mittel", "hoch"):
        vb = ergebnisse[name]["brutto"]
        euro = vb_in_euro_spanne(vb)["eur_12500er_linear"]
        print(f"Szenario {name}: {zahl(vb)} VB = {eur(euro)} (12.500er-Satz)")
        print(f"  = {zahl(euro/MINDESTLOHN_2026)} h Mindestlohn 2026 (13,90 EUR) "
              f"= {zahl(euro/MINDESTLOHN_2026/8)} Achtstundentage = {zahl(euro/MINDESTLOHN_2026/40,1)} 40-h-Wochen")
        print(f"  = {zahl(euro/MINIJOB_GRENZE_2026,1)} Monate Minijob-Verdienstgrenze (603 EUR)")
        print(f"  = {zahl(vb/BATTLE_PASS_VB)} Battle Passes a 800 VB (ohne die 800 VB Rueckgabe je Pass)")
        print(f"  = {zahl(vb/CREW_VB_STUFEN['Core (1-2 Mon.)']/12,1)} Jahre Crew-V-Bucks (Core 1.000 VB/Mon.) bzw. "
              f"{zahl(vb/CREW_VB_STUFEN['Gold (12+ Mon.)']/12,1)} Jahre (Gold 1.600 VB/Mon.)")
        print(f"  = {zahl(vb/12500,1)} x 12.500er-Paket")
    vb = ergebnisse["mittel"]["outfit_wert"]
    print(f"Nur Outfits mittel: {zahl(vb)} VB = {eur(vb_in_euro_spanne(vb)['eur_12500er_linear'])} = "
          f"{zahl(vb_in_euro_spanne(vb)['eur_12500er_linear']/MINDESTLOHN_2026)} h Mindestlohn")
    vb27 = mittel.wert_brutto() / 1.15 * MONATE[idx['Okt']][2]
    e27 = vb_in_euro_spanne(vb27)['eur_12500er_linear']
    print(f"2027-Fenster (Okt, mittel): {eur(e27)} = {zahl(e27/MINDESTLOHN_2027)} h Mindestlohn 2027 (14,60 EUR)")
    print(f"Crew-Monatspreis (Annahme 11,99 EUR, US 11,99 $ OFFIZIELL): Fensterwert mittel = "
          f"{zahl(vb_in_euro_spanne(ergebnisse['mittel']['brutto'])['eur_12500er_linear']/CREW_PREIS_EUR_ANNAHME)} Crew-Monate (in Euro gerechnet)")

    if args.shopdaten:
        print("\n" + "=" * 100)
        print("6) AUSWERTUNG ECHTER SHOP-TAGESDATEN")
        print("=" * 100)
        with open(args.shopdaten, encoding="utf-8") as fh:
            tage = json.load(fh)
        w = wert_aus_tagesdaten(tage)
        for k, v in w.items():
            print(f"  {k}: {zahl(v)}")
        for k in ("wert_brutto_vb", "wert_netto_vb", "outfit_wert_vb"):
            sp = vb_in_euro_spanne(w[k])
            print(f"  {k}: {eur(sp['eur_12500er_linear'])} (12.500er) | {eur(sp['eur_800er_linear'])} (800er) | real {eur(sp['eur_reale_kombi'])}")


if __name__ == "__main__":
    main()
