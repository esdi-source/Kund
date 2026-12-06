"""Auswertung des fndb.gg-Shoparchivs (TRACKER), eine HTML-Seite pro Shop-Tag.
Quelle: https://fndb.gg/item-shop/JJJJ-MM-TT/  (Tagesarchiv seit 05.08.2026, Shop-Reset 00:00 UTC)
Aufruf: python3 -I fndb_archiv_analyse.py <ordner_mit_JJJJ-MM-TT.html> <ausgabe.json>

Pro Tag: Angebote (Kopfzeile), Cosmetics (Kopfzeile), Erstauftritte (Kopfzeile), Rückkehrer 30+ Tage,
Karten (Typ, Name, Preis), neu gegenüber Vortag, Outfits, Ø-Preise, Summenwert.
Als Identität eines Angebots dient der Link-Slug (z. B. /emote/bend-back/), sonst Typ-Label + Name.
"""
import html, json, os, re, statistics, sys
from collections import Counter

ordner, ausgabe = sys.argv[1], sys.argv[2]
KARTE = '<div class="relative flex flex-col gap-2">'
OUTFIT_LABELS = {"Outfit"}


def kopfwert(t, label):
    m = re.search(r'<dt class="label">' + re.escape(label) + r'</dt><dd[^>]*>([^<]+)</dd>', t)
    if not m:
        return None
    v = m.group(1).replace(",", "").replace("V-Bucks", "").strip()
    return int(v) if v.isdigit() else v


def karten(t):
    teil = t.split('<div class="flex flex-col gap-10">', 1)
    if len(teil) < 2:
        return []
    body = teil[1].split("Other days", 1)[0]
    out = []
    for sec in re.split(r'<h2 class="mb-4[^"]*">', body)[1:]:
        sektion = html.unescape(re.sub(r"<[^>]+>", "", sec.split("</h2>", 1)[0])).strip()
        for c in sec.split(KARTE)[1:]:
            href = re.search(r'href="(/[^"]+/)"', c)
            name = re.search(r'font-display text-base leading-tight">([^<]*)<', c)
            label = re.search(r'<div class="label mt-1 truncate">([^<]*)<', c)
            preis = re.search(r'text-vbucks">([\d,]+)<span', c)
            name = html.unescape(name.group(1)) if name else "?"
            label = html.unescape(label.group(1)) if label else "?"
            hreftyp = re.match(r"/([a-z-]+)/", href.group(1)).group(1) if href else None
            n_items = re.fullmatch(r"(\d+) items", label)
            if sektion == "Jam Tracks" or "·" in label:
                typ = "Jam-Track"          # Label = Interpret · Jahr
            elif n_items and int(n_items.group(1)) >= 3:
                typ = "Bundle"             # Paket mit 3+ Items (wie itemshop.gg nicht im Wert)
            elif n_items:                  # 2 Items = Outfit mit Rücken-Accessoire o. ä.
                typ = {"skin": "Outfit", "pickaxe": "Pickaxe", "emote": "Emote", "glider": "Glider",
                       "car": "Car"}.get(hreftyp, "Set (2 Items)")
            else:
                typ = label
            key = href.group(1) if href else f"{typ}|{name}"
            out.append({"key": key, "name": name, "typ": typ, "sektion": sektion,
                        "preis": int(preis.group(1).replace(",", "")) if preis else None})
    return out


tage = sorted(f[:-5] for f in os.listdir(ordner) if re.fullmatch(r"\d{4}-\d{2}-\d{2}\.html", f))
erg = []; vortag = None; typen_gesamt = Counter(); alle_keys = set()
for tag in tage:
    t = open(os.path.join(ordner, tag + ".html"), encoding="utf-8", errors="replace").read()
    k = karten(t)
    if not k:
        print("keine Karten:", tag); continue
    keys = {x["key"] for x in k}
    # Bundles erkennt fndb am Label "Bundle"; sie werden für Item-Zahl und Wert getrennt geführt
    einzel = [x for x in k if x["typ"] != "Bundle"]
    bundles = [x for x in k if x["typ"] == "Bundle"]
    outfits = [x for x in einzel if x["typ"] in OUTFIT_LABELS]
    typen = Counter(x["typ"] for x in einzel)
    typen_gesamt.update(typen)
    neu = len(keys - vortag) if vortag is not None else None
    preise_heute = {x["key"]: (x["preis"] or 0, x["typ"]) for x in einzel}
    zeile = {
        "tag": tag,
        "angebote_kopf": kopfwert(t, "Offers"), "cosmetics_kopf": kopfwert(t, "Cosmetics"),
        "erstauftritte": kopfwert(t, "First-ever offers"), "rueckkehr_30t": kopfwert(t, "Returns (30d+)"),
        "karten": len(k), "einzel": len(einzel), "bundles": len(bundles),
        "neu_ggue_vortag": neu,
        "outfits": len(outfits),
        "jamtracks": typen.get("Jam-Track", 0),
        "wert_einzel": sum(x["preis"] or 0 for x in einzel),
        "wert_einzel_ohne_jam": sum(x["preis"] or 0 for x in einzel if x["typ"] != "Jam-Track"),
        "wert_outfits": sum(x["preis"] or 0 for x in outfits),
        "o_preis_einzel": round(statistics.mean([x["preis"] for x in einzel if x["preis"]])) if einzel else None,
        "o_preis_outfit": round(statistics.mean([x["preis"] for x in outfits if x["preis"]])) if outfits else None,
        "keys": sorted(keys), "outfit_keys": sorted(x["key"] for x in outfits), "preise": preise_heute,
        "outfit_namen": sorted({x["name"] for x in outfits}),
    }
    erg.append(zeile); vortag = keys; alle_keys |= keys

# Fenster-Kennzahlen: verschiedene Angebote/Outfits in gleitenden 14 bzw. 15 Shop-Tagen
def fenster(n):
    """Jedes Einzelangebot zählt einmal, zum ersten im Fenster gesehenen Preis (wie itemshop.gg; Bundles nicht im Wert)."""
    res = []
    for i in range(len(erg) - n + 1):
        w = erg[i:i + n]
        ks = set().union(*[set(z["keys"]) for z in w])
        os_ = set().union(*[set(z["outfit_keys"]) for z in w])
        wert = {}
        for z in w:
            for k_, (pr, ty) in z["preise"].items():
                wert.setdefault(k_, (pr, ty))
        res.append({"start": w[0]["tag"], "verschiedene_angebote": len(ks), "verschiedene_outfits": len(os_),
                    "verschiedene_einzel": len(wert),
                    "wert": sum(v[0] for v in wert.values()),
                    "wert_ohne_jam": sum(v[0] for v in wert.values() if v[1] != "Jam-Track"),
                    "wert_outfits": sum(v[0] for v in wert.values() if v[1] == "Outfit")})
    return res

f15 = fenster(15)
zus = {
    "quelle": "https://fndb.gg/item-shop/JJJJ-MM-TT/", "label": "TRACKER (eigene Zählung aus Archivseiten)",
    "tage": len(erg), "von": erg[0]["tag"], "bis": erg[-1]["tag"],
    "mittel_karten": round(statistics.mean(z["karten"] for z in erg), 1),
    "mittel_einzel": round(statistics.mean(z["einzel"] for z in erg), 1),
    "mittel_outfits": round(statistics.mean(z["outfits"] for z in erg), 1),
    "mittel_neu_ggue_vortag": round(statistics.mean(z["neu_ggue_vortag"] for z in erg[1:]), 1),
    "anteil_neu_ggue_vortag": round(statistics.mean(z["neu_ggue_vortag"] / z["karten"] for z in erg[1:]), 3),
    "mittel_erstauftritte": round(statistics.mean(z["erstauftritte"] for z in erg if isinstance(z["erstauftritte"], int)), 1),
    "summe_erstauftritte": sum(z["erstauftritte"] for z in erg if isinstance(z["erstauftritte"], int)),
    "mittel_wert_einzel": round(statistics.mean(z["wert_einzel"] for z in erg)),
    "mittel_o_preis_einzel": round(statistics.mean(z["o_preis_einzel"] for z in erg)),
    "mittel_o_preis_outfit": round(statistics.mean(z["o_preis_outfit"] for z in erg if z["o_preis_outfit"])),
    "anteil_outfits": round(sum(z["outfits"] for z in erg) / sum(z["einzel"] for z in erg), 3),
    "anteil_jamtracks": round(sum(z["jamtracks"] for z in erg) / sum(z["einzel"] for z in erg), 3),
    "typen_anteile": {t: round(n / sum(typen_gesamt.values()), 3) for t, n in typen_gesamt.most_common(15)},
    "fenster15_verschiedene_angebote": {"min": min(x["verschiedene_angebote"] for x in f15),
                                         "median": statistics.median(x["verschiedene_angebote"] for x in f15),
                                         "max": max(x["verschiedene_angebote"] for x in f15)},
    "fenster15_verschiedene_outfits": {"min": min(x["verschiedene_outfits"] for x in f15),
                                        "median": statistics.median(x["verschiedene_outfits"] for x in f15),
                                        "max": max(x["verschiedene_outfits"] for x in f15)},
    "verschiedene_angebote_gesamt": len(alle_keys),
}
def quantile(xs, q):
    xs = sorted(xs); i = q * (len(xs) - 1); lo = int(i); hi = min(lo + 1, len(xs) - 1)
    return round(xs[lo] + (xs[hi] - xs[lo]) * (i - lo))
for n in (14, 15):
    f = fenster(n)
    for feld in ("verschiedene_einzel", "verschiedene_outfits", "wert", "wert_ohne_jam", "wert_outfits"):
        xs = [x[feld] for x in f]
        zus[f"fenster{n}_{feld}"] = {"p10": quantile(xs, .1), "p50": quantile(xs, .5), "p90": quantile(xs, .9),
                                      "min": min(xs), "max": max(xs), "n_fenster": len(xs)}
    letzte = f[-1]
    zus[f"fenster{n}_letztes"] = letzte
for z in erg:
    z.pop("keys"); z.pop("outfit_keys"); z.pop("preise")
json.dump({"zusammenfassung": zus, "tage": erg, "fenster15": f15}, open(ausgabe, "w"), ensure_ascii=False, indent=1)
print(json.dumps(zus, ensure_ascii=False, indent=1))
