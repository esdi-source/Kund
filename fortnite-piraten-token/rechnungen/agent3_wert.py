#!/usr/bin/env python3
"""
Agent 3 - Wert & Umrechnungen zum Fortnite "Pirate Shop Access"-Token (Piraten-Token).

Alle Rechnungen sind parametrisiert, damit sie mit finalen Shop-Daten (paralleler Agent 2)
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

Labels:  OFFIZIELL (Epic / Bundesregierung), TRACKER, LEAK, PRESSE, SCHAETZUNG (eigene Rechnung)

Datenlage (06.12.2026 ~00:45 MEZ): WebFetch fuer alle Hosts gesperrt, WebSearch-Kontingent
erschoepft. Tracker-Werte (fndb.gg, itemshop.gg, pirateshoptoken.org, fortnitenews.com,
metabot.gg) stammen aus den WebSearch-Auszuegen von Agent 2
(rechnungen/daten/agent2_rohdaten_websearch.json) und sind dort mit URL belegt.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass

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
    "isgg_token": "https://itemshop.gg/fortnite/pirate-token",
    "fndb_today": "https://fndb.gg/item-shop/",
    "pst_home": "https://pirateshoptoken.org/",
    "fnnews": "https://fortnitenews.com/how-much-is-fortnites-pirate-shop-token-worth-every-two-weeks-since-2017-priced/",
    "metabot": "https://metabot.gg/en/fortnite/skins",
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

# Tracker-/Presse-Referenzwerte fuer 14-Tage-Fenster (V-Bucks, Listensummen)
REFERENZ_14D = [
    # (Beschreibung, VB, Label, Quelle)
    ("itemshop.gg: Aktivierung 05.12.2026 (Nutzerfall)", 831_000, "TRACKER", "isgg_token"),
    ("itemshop.gg: Projektion Aktivierung 15.12.2026", 939_000, "TRACKER", "isgg_token"),
    ("itemshop.gg: Rekordfenster 20.11.-03.12.2026 (Black Friday/Kapitel-Finale)", 970_700, "TRACKER", "isgg_token"),
    ("fortnitenews: Aktivierung ~07.11.2026", 668_000, "TRACKER", "fnnews"),
    ("fortnitenews: Rekord bis Nov. 2026 = 23.04.-06.05.2026 (Star-Wars-Zeitraum)", 785_000, "TRACKER", "fnnews"),
    ("games.gg: Aktivierung 18.11.2026 (Tag 1 + Prognose)", 751_000, "PRESSE", "gamesgg_wert"),
    ("Beebom: Spanne unten", 600_000, "PRESSE", "beebom_wert"),
    ("Beebom: Spanne oben", 1_200_000, "PRESSE", "beebom_wert"),
]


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
    Fuer grosse Ziele: Vorab 12.500er-Pakete, DP nur fuer den Rest.
    'Genauer Betrag' gibt es nur beim Kauf eines konkreten Items (Restbetrag).
    """
    einheit = 50
    opts = [(n, vb // einheit, eur) for n, vb, eur, _ in pakete]
    if mit_exakt:
        opts.append(("Genauer Betrag 50", exakt[0] // einheit, exakt[1]))
    ziel = math.ceil(ziel_vb / einheit)
    gross = max(opts, key=lambda o: o[1])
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
    wert_tag1_vb: float             # Summe Listenpreise Tag 1 (inkl. Bundles/Jam Tracks)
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
        return (self.outfits_tag1 + self.resets_im_fenster * self.outfits_tag1 / self.verweildauer_tage
                + self.extra_neue_outfits)

    def outfit_wert(self):
        return self.outfits() * self.outfit_preis_vb


# Kalibrierung (Nutzerfenster 05.12.2026 19:25 MEZ = 18:25 UTC -> 19.12.2026 18:25 UTC:
#   Resets 06.-19.12. je 00:00 UTC = 14 Resets, 15 verschiedene Shop-Tage):
#  - Tag 1 (05.12.2026): 414 Angebote (TRACKER fndb.gg), 385 "countable offers" (TRACKER pirateshoptoken.org),
#    Listensumme 255.000 VB (TRACKER itemshop.gg) bzw. 297.900 VB inkl. ~65.000 VB Jam Tracks (pirateshoptoken.org),
#    77 Skins (TRACKER metabot.gg)
#  - itemshop.gg 14-Tage-Wert fuer Aktivierung 05.12.: 831.000 VB  => (831.000-255.000)/13 = 44.300 VB je Reset
#    => bei 616 VB/Angebot (255.000/414) ~72 Zugaenge/Reset => Verweildauer ~5,8 d
#  - games.gg (PRESSE) 18.11.: 373 Angebote, 258.100 VB, +493.000 VB in 13 Tagen (Kontrolle)
#  - Rekord 20.11.-03.12.2026: 970.700 VB (TRACKER itemshop.gg) -> Deckel fuer "hoch"
#  - Outfits/Tag: 41 (26.07.) / 56 (06.07.) (PRESSE allthings.how), 77 (05.12., TRACKER metabot.gg)
_MITTEL_ZUGANG = (831_000 - 255_000) / 13
SZENARIEN_2026 = [
    FensterSzenario("niedrig", items_tag1=385, wert_tag1_vb=255_000, resets_im_fenster=14,
                    verweildauer_tage=8.0, wert_neues_angebot_vb=600, bundle_doppelanteil=0.30,
                    berechtigt_anteil=0.90, outfits_tag1=55, outfit_preis_vb=1300, extra_neue_outfits=0),
    FensterSzenario("mittel", items_tag1=414, wert_tag1_vb=255_000, resets_im_fenster=14,
                    verweildauer_tage=414 / (_MITTEL_ZUGANG / (255_000 / 414)),
                    wert_neues_angebot_vb=255_000 / 414, bundle_doppelanteil=0.25, berechtigt_anteil=0.95,
                    outfits_tag1=70, outfit_preis_vb=1475, extra_neue_outfits=10),
    FensterSzenario("hoch", items_tag1=450, wert_tag1_vb=297_900, resets_im_fenster=14,
                    verweildauer_tage=5.5, wert_neues_angebot_vb=620, bundle_doppelanteil=0.20,
                    berechtigt_anteil=1.00, outfits_tag1=80, outfit_preis_vb=1600, extra_neue_outfits=20),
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


# Persoenlicher Wert (c): was der Nutzer wirklich nutzen/haben will  [SCHAETZUNG]
PERSOENLICH = {
    #            Outfits, andere Items, Preis Outfit, Preis anderes Item, Ersparnis-EUR (haette sonst gekauft)
    "niedrig": (10, 20, 1475, 450, 0),
    "mittel":  (30, 60, 1475, 450, 50),
    "hoch":    (80, 200, 1500, 500, 200),
}


# ---------------------------------------------------------------------------
# 3) 2027-FENSTER: KANDIDATEN, SAISONALITAET + UEBERSCHNEIDUNG
# ---------------------------------------------------------------------------
# Basis "normales" 14-Tage-Fenster: 668.000 VB (TRACKER fortnitenews, Aktivierung ~07.11.2026).
BASIS_NORMAL_14D = 668_000
# Wertindex: TRACKER-verankert, wo Daten existieren (2026 als einziges Referenzjahr), sonst SCHAETZUNG.
#   Apr/Mai 1,18 = 785.000/668.000 (Rekord bis Nov. 2026, 23.04.-06.05.2026)
#   Ende Nov. 1,45 = 970.700/668.000 (Rekord 20.11.-03.12.2026)
#   Dez 1-15 1,32 = Mittel aus 831.000 (Akt. 05.12.) und 939.000 (Projektion 15.12.) / 668.000
#   Okt <= 1,17 (Fortnitemares 2026 hat den Apr/Mai-Rekord NICHT geschlagen) -> 1,10 angesetzt
# Neue-Outfits-Faktor und saisonale Ueberschneidung: SCHAETZUNG (Muster frueherer Jahre, nicht live belegt).
KANDIDATEN = [
    # (kuerzel, Beispielzeitraum 2027, Wertindex, Label Wertindex, f_neu, f_shop, saisonaler Anteil Wdh,
    #  P(saisonale Wdh schon im Dez-2026-Fenster), Anlass)
    ("Jan", "02.01.-15.01.", 0.90, "SCHAETZUNG", 0.70, 0.95, 0.25, 0.50, "Winterfest-Ausklang (Winter-Skins wie Dez. 2026)"),
    ("Feb", "Mitte Feb.", 0.95, "SCHAETZUNG", 0.90, 1.00, 0.15, 0.03, "Valentinstag / Lunar New Year"),
    ("Mrz", "Season-Start (2026: ~19./20.03.)", 1.05, "SCHAETZUNG", 1.30, 1.05, 0.05, 0.02, "Season-Start"),
    ("AprMai", "22.04.-05.05.", 1.18, "TRACKER", 1.20, 1.10, 0.15, 0.02, "Star-Wars-Zeitraum (4. Mai); 2026er Rekord bis Nov."),
    ("Jun", "Season-Start Sommer", 1.05, "SCHAETZUNG", 1.30, 1.05, 0.05, 0.02, "Season-Start Sommer"),
    ("Jul", "Juli", 1.00, "SCHAETZUNG", 0.90, 1.00, 0.10, 0.02, "Sommer-Event"),
    ("Aug", "Season-Start Spaetsommer", 1.05, "SCHAETZUNG", 1.10, 1.05, 0.05, 0.02, "Season-Start"),
    ("Sep", "Sept.", 1.00, "SCHAETZUNG", 0.90, 1.00, 0.10, 0.02, "Geburtstag"),
    ("Okt", "18.10.-31.10.", 1.10, "SCHAETZUNG", 1.40, 1.10, 0.35, 0.03, "Fortnitemares (Halloween-Rueckkehrer)"),
    ("NovAnf", "Anf. Nov.", 1.00, "TRACKER", 0.80, 1.00, 0.10, 0.05, "Normalfenster (Referenz 668.000 VB)"),
    ("NovEnde", "19.11.-02.12.", 1.45, "TRACKER", 1.30, 1.40, 0.30, 0.35, "Black Friday + Kapitel-Finale; 2026er Allzeitrekord"),
    ("Dez", "Aktivierung 01.-15.12.", 1.32, "TRACKER", 1.60, 1.30, 0.35, 0.55, "Kapitelstart/Winterfest - wie Dez. 2026!"),
]


@dataclass
class UeberschneidungsParameter:
    pool_shop_outfits: int = 1850      # Shop-Outfits im Rotationspool (SCHAETZUNG: ~2.642 Outfits gesamt
                                       # Mai 2026 lt. Beebom x ~70 % Shop-Anteil)
    outfits_pro_tag: float = 55        # Jahresmittel gleichzeitig im Shop (41/56 im Juli, 77 am 05.12.)
    outfits_pro_tag_dez2026: float = 70  # Dez-2026-Fenster (Agent-2-Mittelwert, metabot 77 am 05.12.)
    verweildauer: float = 6.0          # Tage pro Auftritt (SCHAETZUNG, kalibriert an itemshop.gg/games.gg: 5,8-6,8)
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


def ueberschneidung(idx: int, p: UeberschneidungsParameter = UeberschneidungsParameter()):
    """Erwartete Outfits im 2027-Fenster, davon bereits im Dez-2026-Fenster gewesen (= doppelt)."""
    k = KANDIDATEN[idx]
    f_neu, f_shop, saison_anteil, p_saison = k[4], k[5], k[6], k[7]
    t = (p.fenster_tage + p.verweildauer - 1) / 365              # Sichtfenster
    m27 = p.outfits_pro_tag * f_shop * 365 / (p.pool_shop_outfits * p.verweildauer)
    e1, _ = _gamma_momente(m27, p.gamma_form, t)
    wiederholungen = p.pool_shop_outfits * e1                     # verschiedene alte Outfits im Fenster
    # P(allgemeine Wiederholung war im Dez-2026-Fenster): unabhaengig -> E[q26]; persistent -> E[q26*q27]/E[q27]
    m26 = p.outfits_pro_tag_dez2026 * 365 / (p.pool_shop_outfits * p.verweildauer)
    q26_mittel, _ = _gamma_momente(m26, p.gamma_form, t)
    # E[q26*q27] bei gleichem lambda-Rang: gemischtes Moment ueber Gamma mit beiden Raten
    th27, th26 = m27 / p.gamma_form, m26 / p.gamma_form      # gleiche Form, Raten proportional
    a = (1 + th26 * t) ** (-p.gamma_form)
    b = (1 + th27 * t) ** (-p.gamma_form)
    c = (1 + (th26 + th27) * t) ** (-p.gamma_form)
    e_q26q27 = 1 - a - b + c
    p_korr = e_q26q27 / e1
    p_allg = q26_mittel + p.persistenz * (p_korr - q26_mittel)
    neu27 = p.neue_outfits_pro_jahr * p.fenster_tage / 365 * f_neu
    q_neu26 = 1 - math.exp(-p.lambda_neu_pro_jahr * t)
    ov_neu26 = p.neue_2026_fenster * q_neu26                      # 2026-Neuheiten, die 2027 wiederkommen
    wdh_saison = wiederholungen * saison_anteil
    wdh_allg = wiederholungen - wdh_saison
    overlap = wdh_allg * p_allg + wdh_saison * p_saison + ov_neu26
    u27 = wiederholungen + neu27 + ov_neu26
    return {
        "kuerzel": k[0], "zeitraum": k[1], "anlass": k[8],
        "outfits_im_fenster": u27, "davon_neu": neu27, "davon_wdh": wiederholungen + ov_neu26,
        "p_wdh_schon_2026": overlap / (wiederholungen + ov_neu26),
        "erwartete_doppelte": overlap, "effektiv_neu_fuer_nutzer": u27 - overlap,
        "doppelquote": overlap / u27,
    }


def fenster_2026_outfits(p: UeberschneidungsParameter = UeberschneidungsParameter()):
    """Verschiedene Outfits im Dez-2026-Fenster nach dem Pool-Modell (Konsistenzcheck)."""
    m = p.outfits_pro_tag_dez2026 * 365 / (p.pool_shop_outfits * p.verweildauer)
    t = (p.fenster_tage + p.verweildauer - 1) / 365
    e1, _ = _gamma_momente(m, p.gamma_form, t)
    return p.pool_shop_outfits * e1 + p.neue_2026_fenster


def wert_2027(idx: int, basis=BASIS_NORMAL_14D, wachstum=1.0, p=UeberschneidungsParameter()):
    """Listenwert eines 2027-Fensters + Wert ohne bereits (2026) Besessenes."""
    vb = basis * KANDIDATEN[idx][2] * wachstum
    r = ueberschneidung(idx, p)
    return vb, vb * (1 - r["doppelquote"]), r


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
    for i, k in enumerate(KANDIDATEN):
        vb, vb_eff, r = wert_2027(i, p=p)
        saison.append({
            "kandidat": k[0], "zeitraum_2027": k[1], "anlass": k[8],
            "wertindex_vs_normalfenster": k[2], "label_wertindex": k[3],
            "faktor_neue_outfits": k[4], "faktor_shopgroesse": k[5],
            "saisonaler_anteil_wiederholungen": k[6], "p_saisonale_wdh_schon_dez2026": k[7],
            "modell_wert_vb": round(vb), "modell_wert_eur_12500er": round(vb_in_euro_spanne(vb)["eur_12500er_linear"]),
            "modell_wert_ohne_bereits_besessenes_vb": round(vb_eff),
            "modell_outfits_im_14d_fenster": round(r["outfits_im_fenster"]),
            "modell_neue_outfits": round(r["davon_neu"], 1),
            "modell_p_wdh_schon_2026_pct": round(r["p_wdh_schon_2026"] * 100, 1),
            "modell_erwartet_doppelt": round(r["erwartete_doppelte"], 1),
            "modell_effektiv_neu": round(r["effektiv_neu_fuer_nutzer"]),
            "label": "SCHAETZUNG" if k[3] == "SCHAETZUNG" else "SCHAETZUNG (Wertindex TRACKER-verankert)",
            "vertrauen": "niedrig" if k[3] == "SCHAETZUNG" else "mittel",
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
    for ziel in (800, 1000, 1200, 1500, 2000, 2800, 10_000, 100_000):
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
              f"Verweildauer {zahl(s.verweildauer_tage,1)} d -> {s.zugaenge_pro_reset():.0f} Zugaenge/Reset "
              f"a {s.wert_neues_angebot_vb:.0f} VB")
        for lbl, vb in (("(a) alles 1x, Listensumme brutto (Tracker-Methode)", r["brutto"]),
                        ("(a') alles 1x, netto (ohne Bundle-Doppelzaehlung, nur claimbar)", r["netto"]),
                        ("(b) nur Outfits", r["outfit_wert"])):
            sp = vb_in_euro_spanne(vb)
            print(f"  {lbl:<66} {zahl(vb):>10} VB | {eur(sp['eur_12500er_linear']):>14} (12.500er) | "
                  f"{eur(sp['eur_800er_linear']):>14} (800er) | real {eur(sp['eur_reale_kombi'])}")
        print(f"  -> ~{r['angebote']:.0f} Angebote, ~{r['outfits']:.0f} verschiedene Outfits im Fenster")

    print("\nReferenzwerte 14 Tage (Listensummen):")
    for besch, vb, lbl, q in REFERENZ_14D:
        sp = vb_in_euro_spanne(vb)
        print(f"  [{lbl:<8}] {besch:<78} {zahl(vb):>10} VB = {eur(sp['eur_12500er_linear']):>13} (12.500er) / "
              f"{eur(sp['eur_800er_linear']):>13} (800er)")
    print("  (Agent 2, Modell Szenario A 14x24h: 670.000 / 881.000 / 1.054.000 VB)")

    print("\n(c) Realistischer persoenlicher Wert  [SCHAETZUNG]")
    for name, (o, a, po, pa, ersparnis) in PERSOENLICH.items():
        vb = o * po + a * pa
        sp = vb_in_euro_spanne(vb)
        print(f"  {name:<8}: {o:>3} Outfits + {a:>3} andere Items = {zahl(vb):>7} VB -> "
              f"{eur(sp['eur_12500er_linear'])} bis {eur(sp['eur_800er_linear'])} Listenwert; "
              f"echte Ersparnis (haette sonst ausgegeben): ~{ersparnis} EUR")

    print("\n" + "=" * 100)
    print("3) 2027-FENSTER: KANDIDATEN + 4) UEBERSCHNEIDUNG MIT DEZ-2026  [SCHAETZUNG]")
    print("=" * 100)
    p = UeberschneidungsParameter()
    u26 = fenster_2026_outfits(p)
    print(f"Dez-2026-Fenster (Pool-Modell): ~{u26:.0f} verschiedene Outfits (davon ~{p.neue_2026_fenster:.0f} neu)")
    print(f"Basis Normalfenster: {zahl(BASIS_NORMAL_14D)} VB (TRACKER fortnitenews, Akt. ~07.11.2026)")
    print(f"{'Kand.':<8}{'Index':>6}{'Wert VB':>11}{'EUR 12.5k':>12}{'Outf.':>6}{'neu':>6}{'P(Wdh 2026)':>12}"
          f"{'doppelt':>8}{'eff.neu':>8}{'Wert o. Besitz':>15}{'beide unique':>13}  Anlass")
    zeilen = []
    for i in range(len(KANDIDATEN)):
        vb, vb_eff, r = wert_2027(i, p=p)
        r.update({"wert": vb, "wert_eff": vb_eff, "beide_unique": u26 + r["effektiv_neu_fuer_nutzer"]})
        zeilen.append(r)
        print(f"{r['kuerzel']:<8}{KANDIDATEN[i][2]:>6.2f}{zahl(vb):>11}{zahl(vb_in_euro_spanne(vb)['eur_12500er_linear']):>12}"
              f"{r['outfits_im_fenster']:>6.0f}{r['davon_neu']:>6.1f}{r['p_wdh_schon_2026']*100:>11.1f}%"
              f"{r['erwartete_doppelte']:>8.1f}{r['effektiv_neu_fuer_nutzer']:>8.0f}{zahl(vb_eff):>15}"
              f"{r['beide_unique']:>13.0f}  {r['anlass']}")
    print("Top 3 nach Wert ohne bereits Besessenes:",
          ", ".join(f"{r['kuerzel']} ({zahl(r['wert_eff'])} VB)" for r in sorted(zeilen, key=lambda r: -r["wert_eff"])[:3]))
    print("Top 3 nach effektiv neuen Outfits:",
          ", ".join(f"{r['kuerzel']} ({r['effektiv_neu_fuer_nutzer']:.0f})"
                    for r in sorted(zeilen, key=lambda r: -r["effektiv_neu_fuer_nutzer"])[:3]))

    print("\nSensitivitaet (AprMai vs. NovEnde vs. Okt vs. Dez):")
    varianten = {
        "Basis": {},
        "wenig Heterogenitaet (gamma_form=2)": {"gamma_form": 2.0},
        "starke Heterogenitaet (gamma_form=0.3)": {"gamma_form": 0.3},
        "Persistenz 0 (Beliebtheit unabh.)": {"persistenz": 0.0},
        "Persistenz 1": {"persistenz": 1.0},
        "kleiner Pool 1.400": {"pool_shop_outfits": 1400},
        "grosser Pool 2.300": {"pool_shop_outfits": 2300},
        "Verweildauer 4 d": {"verweildauer": 4.0},
        "Verweildauer 8 d": {"verweildauer": 8.0},
    }
    idx = {k[0]: i for i, k in enumerate(KANDIDATEN)}
    for name, kw in varianten.items():
        pv = UeberschneidungsParameter(**kw)
        u = fenster_2026_outfits(pv)
        werte = []
        for kand in ("AprMai", "NovEnde", "Okt", "Dez"):
            vb, vb_eff, r = wert_2027(idx[kand], p=pv)
            werte.append(f"{kand}: P={r['p_wdh_schon_2026']*100:.0f}% eff.neu {r['effektiv_neu_fuer_nutzer']:.0f} "
                         f"Wert o.B. {vb_eff/1000:.0f}k")
        print(f"  {name:<40} (2026: {u:.0f} Outf.)  " + " | ".join(werte))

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
        print(f"  = {zahl(vb/12500,1)} x 12.500er-Paket; in Crew-Abo-Euro (Annahme 11,99 EUR): "
              f"{zahl(euro/CREW_PREIS_EUR_ANNAHME)} Monate")
    vb = ergebnisse["mittel"]["outfit_wert"]
    print(f"Nur Outfits mittel: {zahl(vb)} VB = {eur(vb_in_euro_spanne(vb)['eur_12500er_linear'])} = "
          f"{zahl(vb_in_euro_spanne(vb)['eur_12500er_linear']/MINDESTLOHN_2026)} h Mindestlohn")
    for kand in ("AprMai", "NovEnde"):
        vb27, vb27_eff, _ = wert_2027(idx[kand])
        e27 = vb_in_euro_spanne(vb27)['eur_12500er_linear']
        e27b = vb_in_euro_spanne(vb27_eff)['eur_12500er_linear']
        print(f"2027-Fenster {kand}: {eur(e27)} = {zahl(e27/MINDESTLOHN_2027)} h Mindestlohn 2027 (14,60 EUR); "
              f"ohne bereits Besessenes {eur(e27b)} = {zahl(e27b/MINDESTLOHN_2027)} h")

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
            print(f"  {k}: {eur(sp['eur_12500er_linear'])} (12.500er) | {eur(sp['eur_800er_linear'])} (800er) | "
                  f"real {eur(sp['eur_reale_kombi'])}")


if __name__ == "__main__":
    main()
