"""Baut die fertige Seite fortnite-piraten-token/index.html aus seite/vorlage.html + seite/basis.css + Daten.
Label-Makros in der Vorlage: [[OF|url]] [[TR|url]] [[LK|url]] [[PR|url]] [[SC]]
Aufruf: python3 -I rechnungen/bauen.py
"""
import html, json, re
from pathlib import Path
from urllib.parse import urlparse

H = Path(__file__).resolve().parent
P = H.parent
D_ = H / "daten"
NAMEN = {"OF": "OFFIZIELL", "TR": "TRACKER", "LK": "LEAK", "PR": "PRESSE", "SC": "SCHÄTZUNG"}

vorlage = (P / "seite/vorlage.html").read_text(encoding="utf-8")
css = (P / "seite/basis.css").read_text(encoding="utf-8")


def lb(code, url=None):
    n = NAMEN[code]
    if url:
        return f'<a class="lb {code.lower()}" href="{html.escape(url)}" target="_blank" rel="noopener">{n}</a>'
    return f'<span class="lb {code.lower()}">{n}</span>'


# ---------- Daten ----------
k = json.load(open(D_ / "konsolidiert.json"))
fndb = json.load(open(D_ / "fndb_archiv_auswertung.json"))
shop = json.load(open(D_ / "shop_2026-12-05_analyse.json"))
saison = json.load(open(D_ / "itemshopgg_14tage_verlauf.json"))
a6 = json.load(open(H / "agent6_ergebnisse.json"))["sensitivitaet"]

fz = fndb["zusammenfassung"]
saisonindex = saison.get("saisonindex_2024_2026") or saison.get("saisonindex")
if saisonindex is None:  # Fallback: Werte aus dem Lauf vom 06.12.2026
    saisonindex = {"1": 0.818, "2": 0.853, "3": 0.914, "4": 1.087, "5": 1.016, "6": 1.031, "7": 0.974,
                   "8": 0.988, "9": 1.052, "10": 1.013, "11": 1.09, "12": 1.249}

ISG = "https://itemshop.gg/fortnite/pirate-token"
FNLK = "https://x.com/FortniteFNLK/status/2128965829450690713"
plan = [
    ("So 06.12.", 3, "Neu u. a. <b>LISA</b> (bis Mi 9.12.), Snowstrike (bis Di 8.12.), Ventura. Drake nur als Jam-Tracks (bis 26.12.). Lil Uzi Vert bis 12.12. Die angekündigten Drake-Outfits, hololive und der Scout Elf fehlen (Stand 01:00).", lb("TR", "https://fortnite-api.com/v2/shop")),
    ("Mo 07.12.", 2, "Chill Vibez Pack: Echtgeld, also vermutlich nicht per Token. Sonst normale Rotation.", lb("LK", FNLK)),
    ("Di 08.12.", 3, "<b>Game of Thrones Skin + Direwolf Pup</b> (Sidekick, 1.500 V-Bucks): Sidekick-Entscheidung.", lb("LK", FNLK)),
    ("Mi 09.12.", 3, "<b>Letzter Tag für Doki Doki Literature Club</b> (z. B. Monika) und LISA: bis Do 10.12., 00:59 Uhr.", lb("TR", "https://fortnite-api.com/v2/shop")),
    ("Do 10.12.", 2, "Keine Leaks.", lb("SC")),
    ("Fr 11.12.", 2, "Lil Uzi Vert spätestens jetzt holen.", lb("TR", ISG)),
    ("Sa 12.12.", 2, "Lil Uzi Vert verlässt den Shop. Wochenend-Rotation.", lb("TR", ISG)),
    ("So 13.12.", 2, "Keine Leaks.", lb("SC")),
    ("Mo 14.12.", 3, "<b>Cap'n Hatsune Miku letzter Tag.</b>", lb("TR", ISG)),
    ("Di 15.12.", 2, "Aktivierungsfrist für andere Token-Besitzer (bis Mi 01:00). Für dich nur relevant, falls Epic doch kappt: dann ist das dein letzter Shop.", lb("SC")),
    ("Mi 16.12.", 3, "<b>Angry Birds</b>: Insel offiziell, Shop-Items laut Leak.", lb("OF", "https://noisypixel.net/angry-birds-new-games-fortnite-roblox-nex-playground-mobile/") + " " + lb("LK", "https://happygamer.com/angry-birds-fortnite-crossover-december-16-191366/")),
    ("Do 17.12.", 3, "<b>v44.10 + Winterfest-Start</b> (Wartung vermutlich ca. 10–12 Uhr). Neue Shop-Items wahrscheinlich.", lb("OF", "https://forums.unrealengine.com/t/v44-00-known-issues-and-pre-release-updates/2876693") + " " + lb("LK", "https://esportnow.gg/games/news/fortnite-winterfest-2026-start-date-free-presents-leaks")),
    ("Fr 18.12.", 3, "Kinostart <b>Avengers: Doomsday</b>: Marvel-Items möglich.", lb("LK", "https://happygamer.com/fortnite-avengers-doomsday-doctor-doom-skin-leak-191098/")),
    ("Sa 19.12.", 3, "<b>Letzter Tag:</b> Shop ab 01:00, bis spätestens ca. 19:00 alles holen. Sicherheitsplan: Wichtiges schon in der Nacht nach 01:00.", lb("SC")),
]

rekorde = [  # (datum, ereignis, wert_text, typ, url, hl)
    ("Nov 2018", "14 Days of Fortnite", "8,3 Mio.", "PRESSE", "https://www.theverge.com/2018/11/26/18112702/fortnite-peak-concurrent-players-8-million", False),
    ("02.02.2019", "Marshmello-Konzert", "10,7 Mio.", "PRESSE", "https://variety.com/2019/gaming/news/fortnite-in-game-marshmello-concert-draws-nearly-11-million-players-1203144953/", False),
    ("Apr 2020", "Astronomical (Travis Scott), 27,7 Mio. verschiedene", "12,3 Mio.", "PRESSE", "https://en.wikipedia.org/wiki/Astronomical_(Fortnite_event)", False),
    ("01.12.2020", "Galactus", "15,3 Mio.", "PRESSE", "https://turbosmurfs.gg/article/fortnite-player-count", False),
    ("04.11.2023", "OG-Season-Start (44,7 Mio. an einem Tag)", "6,2 Mio.", "TRACKER", "https://fortnite.gg/player-count", False),
    ("02.12.2023", "The Big Bang (Eminem)", "11,6 Mio.", "TRACKER", "https://fortnite.gg/player-count", False),
    ("30.11.2024", "Remix: The Finale (Epic: „über 14 Mio.“)", "14,3 Mio.", "TRACKER", "https://fortnite.gg/player-count", False),
    ("29.11.2025", "Zero Hour (Epic)", "10,5 Mio.", "PRESSE", "https://turbosmurfs.gg/article/fortnite-player-count", False),
    ("14.11.2026", "Treasure Hour (Season-Hoch vorher)", "9,6 Mio.", "TRACKER", "https://fn360.gg/stats", False),
    ("05.12.2026", "Out of Time / Drake (Epic: „mehr als 18 Mio.“)", "> 18 Mio.", "OFFIZIELL", "https://www.billboard.com/music/rb-hip-hop/drake-fortnite-concert-recap-highlights-1236396269/", True),
    ("05.12.2026", "Out of Time, ca. 20:20 MEZ", "19.436.387", "TRACKER", "https://fortnite.gg/player-count", True),
]
def jahr(d):
    m = re.match(r"(?:(\d\d)\.)?(\d\d)\.(\d{4})", d)
    if m:
        return int(m.group(3)) + (int(m.group(2)) - 1) / 12 + (int(m.group(1) or 15) - 1) / 365
    m = re.match(r"(\w+) (\d{4})", d)
    mon = {"Nov": 10.5, "Apr": 3.5}[m.group(1)]
    return int(m.group(2)) + mon / 12
def mio(t):
    return float(t.replace("> ", "").replace(" Mio.", "").replace(".", "").replace(",", ".")) if "Mio" in t else int(t.replace(".", "")) / 1e6
epic = [(d, w) for d, e, w, ty, u, h in rekorde if ty in ("OFFIZIELL", "PRESSE") and d != "29.11.2025"]
gg = [(d, w) for d, e, w, ty, u, h in rekorde if ty == "TRACKER" and "fortnite.gg" in u]
rekorde_chart = {"epic": [{"x": round(jahr(d), 3), "y": mio(w), "l": d} for d, w in epic],
                 "gg": [{"x": round(jahr(d), 3), "y": round(mio(w), 2), "l": d} for d, w in gg]}

# Sensitivität (Agent 6)
sens = {"N": a6["N_finale"], "c": a6["c_pro_10min"], "finale": a6["finale"]}

# ---------- Prüfbericht (falls vorhanden) ----------
pruef_html = '<p>Die unabhängige Prüfung läuft noch. Diese Seite wird danach aktualisiert.</p>'
kj = P / "recherche/korrekturen.json"
if kj.exists():
    kd = json.load(open(kj))
    SW = {"hoch": "sc", "mittel": "tr", "niedrig": "pr"}
    def esc(x): return html.escape(str(x))
    teile = [f'<p>Ein separater Prüf-Agent hat am {esc(kd["stand"][8:10] + "." + kd["stand"][5:7] + "." + kd["stand"][:4])} um {esc(kd["stand"][11:16])} Uhr alle Kernzahlen gegen die Quellen gehalten, '
             f'frische Daten geladen und die Rechnungen mit eigenem Code nachgerechnet (<code>rechnungen/pruefung.py</code>). '
             f'Ergebnis: <b>{len(kd["bestaetigt"])} bestätigt</b>, <b>{len(kd["korrekturen"])} Korrekturen</b>, <b>{len(kd["nicht_pruefbar"])} nicht prüfbar</b>. '
             'Alle Korrekturen sind in dieser Seite bereits eingearbeitet.</p>',
             '<h3>Korrekturen</h3><ul class="korr">']
    for x in kd["korrekturen"]:
        teile.append(f'<li><span class="lb {SW.get(x["schwere"], "pr")}">{esc(x["id"])} · {esc(x["schwere"])}</span> '
                     f'<b>Vorher:</b> {esc(x["aussage_alt"])}<br><b>Jetzt:</b> {esc(x["korrektur"])}</li>')
    teile.append('</ul><h3>Bestätigt</h3><ul class="korr">')
    for x in kd["bestaetigt"]:
        teile.append(f'<li>✔ {esc(x["aussage"])}</li>' if isinstance(x, dict) else f'<li>✔ {esc(x)}</li>')
    teile.append('</ul><h3>Nicht prüfbar</h3><ul class="korr">')
    for x in kd["nicht_pruefbar"]:
        teile.append(f'<li>? {esc(x if isinstance(x, str) else x.get("aussage", x))}</li>')
    teile.append('</ul>')
    pruef_html = "\n".join(teile)

# ---------- Ersetzen ----------
out = vorlage.replace("/*CSS*/", css)
out = out.replace("<!--PRUEFUNG-->", pruef_html)

quellen = {}
def makro(m):
    code, url = m.group(1), m.group(2)
    if url:
        quellen.setdefault(url, code.lower())
    return lb(code, url)
out = re.sub(r"\[\[(OF|TR|LK|PR|SC)(?:\|([^\]]+))?\]\]", makro, out)
for p in plan:
    for code, url in re.findall(r'class="lb (\w\w)" href="([^"]+)"', p[3]):
        quellen.setdefault(url, code)
for d, e, w, ty, u, h in rekorde:
    quellen.setdefault(u, {"OFFIZIELL": "of", "TRACKER": "tr", "PRESSE": "pr"}[ty])
quellen = {u: c for u, c in quellen.items() if u.startswith("http")}
rang = {"of": 0, "tr": 1, "pr": 2, "lk": 3}
def titel(u):
    p = urlparse(u)
    slug = [s for s in p.path.split("/") if s][-1:] or [""]
    s = re.sub(r"[-_]+", " ", slug[0])[:70]
    return f"{p.netloc.replace('www.', '')}: {s}" if s else p.netloc.replace("www.", "")
qliste = sorted(([c, titel(u), u] for u, c in quellen.items()), key=lambda x: (rang[x[0]], x[1]))
qliste += [["tr", "fndb.gg Shop-Archiv (86 Tagesseiten, eigene Auswertung)", "https://fndb.gg/item-shop/history/"],
           ["tr", "fortnite-api.com /v2/shop (Shop 05.12.2026, live abgefragt)", "https://fortnite-api.com/v2/shop"],
           ["of", "Epic Games Server-Status", "https://status.epicgames.com/"]]

daten = {
    "k": k,
    "fndb": {x: fz[x] for x in ("mittel_karten", "mittel_outfits", "mittel_o_preis_outfit", "mittel_neu_ggue_vortag")},
    "fndb_tage": [{"tag": t["tag"], "karten": t["karten"], "outfits": t["outfits"], "neu_ggue_vortag": t["neu_ggue_vortag"]} for t in fndb["tage"]],
    "shop": {x: shop[x] for x in ("eintraege", "bundles", "verschiedene_cosmetics", "typen", "summe_einzelangebote_vbucks",
                                   "mittel_preis_einzelangebot", "mittel_preis_outfit")},
    "saison": {int(a): b for a, b in saisonindex.items()},
    "plan": [{"d": d, "p": p, "t": t, "l": l} for d, p, t, l in plan],
    "rekorde": [{"datum": d, "ereignis": e, "wert": w, "typ": ty, "url": u, "hl": h} for d, e, w, ty, u, h in rekorde],
    "rekorde_chart": rekorde_chart,
    "sens": sens,
    "quellen": qliste,
}
out = out.replace("/*DATEN*/", json.dumps(daten, ensure_ascii=False).replace("</", "<\\/"))
assert not re.search(r"\[\[(OF|TR|LK|PR|SC)", out) and "/*DATEN*/" not in out
(P / "index.html").write_text(out, encoding="utf-8")
print("index.html", len(out), "Bytes,", len(qliste), "Quellen")
