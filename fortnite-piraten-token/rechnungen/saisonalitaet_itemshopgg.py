"""Saisonalität des 14-Tage-Werts aus der itemshop.gg-Grafik "Every 14 days since 2017".
Quelle (TRACKER): https://itemshop.gg/fortnite/pirate-token  (abgerufen 06.12.2026 ~00:50 MEZ)
Die Grafik ist ein SVG-Polygon (viewBox 0 0 1000 260). y=260 -> 0 V-Bucks, y=0 -> 1.000.000 V-Bucks
(Gitterlinien 200k bei y=208, 400k bei y=156 usw. -> linear, geprüft).
x läuft linear vom ersten Datum (26.10.2017) bis zum letzten vollständigen 14-Tage-Fenster.
ANNAHME: letztes Fenster startet am 22.11.2026 (Fenster 22.11.–5.12.). Die Punkte sind ca. wochenweise.
"""
import re, json, sys, statistics
from datetime import date, timedelta
roh = sys.argv[1]
t = open(roh, encoding="utf-8", errors="replace").read()
pts = re.search(r'"0,260 (.*?) 1000,260"', t).group(1).split()
xy = [tuple(map(float, p.split(","))) for p in pts]
start, ende = date(2017, 10, 26), date(2026, 11, 22)
span = (ende - start).days
rows = []
for x, y in xy:
    d = start + timedelta(days=round(x / 1000 * span))
    rows.append((d, (260 - y) / 260 * 1_000_000))
print("Punkte:", len(rows), "erstes", rows[0], "letztes", rows[-1])
print("Maximum:", max(rows, key=lambda r: r[1]))
# Monats-Saisonalität 2023-12 .. 2026-11: Wert relativ zum gleitenden Jahresmittel (Trend herausrechnen)
out = {}
for jahr in (2024, 2025, 2026):
    vals = [v for d, v in rows if d.year == jahr]
    m = statistics.mean(vals)
    for mon in range(1, 13):
        mv = [v for d, v in rows if d.year == jahr and d.month == mon]
        if mv:
            out.setdefault(mon, []).append(statistics.mean(mv) / m)
saison = {mon: round(statistics.mean(v), 3) for mon, v in sorted(out.items())}
print("Saisonindex (1.0 = Jahresmittel), Mittel 2024-2026:", saison)
monate2026 = {}
for mon in range(1, 12):
    mv = [v for d, v in rows if d.year == 2026 and d.month == mon]
    monate2026[mon] = round(statistics.mean(mv))
print("2026 Monatsmittel (V-Bucks je 14 Tage):", monate2026)
json.dump({"quelle": "https://itemshop.gg/fortnite/pirate-token", "abgerufen": "2026-12-06T00:50+01:00",
           "label": "TRACKER (aus Grafik dekodiert, Punkte ca. wöchentlich)",
           "punkte": [[d.isoformat(), round(v)] for d, v in rows],
           "saisonindex_2024_2026": saison, "monatsmittel_2026": monate2026},
          open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
