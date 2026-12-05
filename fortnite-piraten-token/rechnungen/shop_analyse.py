"""Analyse eines fortnite-api.com /v2/shop-Abrufs (TRACKER-Rohdaten von Epic-Shopdaten).
Aufruf: python3 -I shop_analyse.py shop.json ausgabe.json
Zählt Einträge, Einzel-Cosmetics nach Typ, Preise, Outfits, Echtgeld-Angebote.
"""
import json, sys, statistics, collections
d = json.load(open(sys.argv[1]))["data"]
E = d["entries"]
typ = collections.Counter(); outfits = {}; preise = []; skinpreise = []
einzel_wert = 0; bundle_wert = 0; n_bundle = 0; ohne_vbucks = 0
items_gesehen = {}
for e in E:
    p = e.get("finalPrice"); reg = e.get("regularPrice")
    is_bundle = bool(e.get("bundle"))
    teile = []
    for key in ("brItems", "tracks", "instruments", "cars", "legoKits"):
        for it in e.get(key) or []:
            t = (it.get("type") or {}).get("value") if isinstance(it.get("type"), dict) else key
            teile.append((it["id"], t or key, it.get("name") or it.get("title")))
    if p is None or p == 0:
        ohne_vbucks += 1
    if is_bundle:
        n_bundle += 1; bundle_wert += p or 0
    else:
        einzel_wert += p or 0
        preise.append(p)
    for iid, t, name in teile:
        if iid not in items_gesehen:
            items_gesehen[iid] = (t, name)
            typ[t] += 1
    o = [x for x in teile if x[1] == "outfit"]
    if not is_bundle and len(o) == 1:
        skinpreise.append(p); outfits[o[0][0]] = (o[0][2], p)
res = {
    "shop_datum_utc": d.get("date"),
    "eintraege": len(E), "bundles": n_bundle, "einzelangebote": len(E) - n_bundle,
    "verschiedene_cosmetics": len(items_gesehen),
    "typen": dict(typ.most_common()),
    "summe_einzelangebote_vbucks": einzel_wert,
    "summe_bundles_vbucks": bundle_wert,
    "mittel_preis_einzelangebot": round(statistics.mean(preise)) if preise else None,
    "median_preis_einzelangebot": statistics.median(preise) if preise else None,
    "outfits_einzeln": len(skinpreise),
    "mittel_preis_outfit": round(statistics.mean(skinpreise)) if skinpreise else None,
    "median_preis_outfit": statistics.median(skinpreise) if skinpreise else None,
    "outfit_preisstufen": dict(collections.Counter(skinpreise).most_common()),
    "eintraege_ohne_vbucks_preis": ohne_vbucks,
    "outfits_liste": sorted([[n, pr] for n, pr in outfits.values()], key=lambda z: -z[1]),
}
json.dump(res, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
