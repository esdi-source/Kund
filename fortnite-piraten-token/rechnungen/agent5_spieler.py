#!/usr/bin/env python3
"""
Agent 5 - Spielerzahlen & Rekorde (Fortnite "Pirate Shop Access"-Token, Mini-Season "Treasure Hunters")

Inhalt:
  1. Zeitumrechnungen 5.12.2026 (ET/CT/UTC -> MEZ)
  2. Wochentage der Season-Datenpunkte
  3. Season-Tagespeaks (TRACKER-Werte, gesammelt per WebSearch am 6.12.2026) + Kennzahlen
  4. Modell: gleichzeitige Spieler (CCU) -> verschiedene Spieler in Zeitraum T bzw. pro Tag
Alle Eingangswerte stammen aus den im Bericht genannten Quellen (Labels dort).
Annahmen sind als ANNAHME markiert.
"""
from datetime import datetime, date, timedelta, timezone
from statistics import mean, median

UTC = timezone.utc
ET = timezone(timedelta(hours=-5), "ET (EST)")    # Dez.: US-Ostküste Normalzeit
CT = timezone(timedelta(hours=-6), "CT (CST)")
MEZ = timezone(timedelta(hours=1), "MEZ")          # Europe/Berlin im Dezember

def mez(dt):
    return dt.astimezone(MEZ).strftime("%d.%m. %H:%M MEZ")

print("=" * 78)
print("1) ZEITUMRECHNUNGEN 5.12.2026")
print("=" * 78)
events = [
    ("Finale Treasure Hours Start (11:20 AM ET)",          datetime(2026, 12, 5, 11, 20, tzinfo=ET)),
    ("Ausfall Login/Matchmaking Start (16:27 UTC)",        datetime(2026, 12, 5, 16, 27, tzinfo=UTC)),
    ("Ausfall behoben (11:38 AM ET)",                      datetime(2026, 12, 5, 11, 38, tzinfo=ET)),
    ("HYPEX: 16 Mio.+ online, '2 h vor Event' (~12:00 ET)", datetime(2026, 12, 5, 12, 0, tzinfo=ET)),
    ("Treasure Hours Ende / Event-Tueren offen (1:20 PM ET)", datetime(2026, 12, 5, 13, 20, tzinfo=ET)),
    ("Out of Time Start (2:00 PM ET = 19:00 UTC)",         datetime(2026, 12, 5, 19, 0, tzinfo=UTC)),
    ("Peak 19.436.387 (ca. 1:20 PM CT)",                   datetime(2026, 12, 5, 13, 20, tzinfo=CT)),
    ("v44.00-Downtime Start (20:37 UTC)",                  datetime(2026, 12, 5, 20, 37, tzinfo=UTC)),
    ("v44.00-Ende urspr. geplant (23:37 UTC = 6:37 PM ET)", datetime(2026, 12, 5, 23, 37, tzinfo=UTC)),
    ("v44.00-Ende verlaengert (00:07 UTC = 7:07 PM ET)",   datetime(2026, 12, 6, 0, 7, tzinfo=UTC)),
]
for name, dt in events:
    print(f"  {name:58s} -> {mez(dt)}  ({dt.astimezone(UTC).strftime('%H:%M UTC')})")

out_start = datetime(2026, 12, 5, 16, 27, tzinfo=UTC)
out_end = datetime(2026, 12, 5, 11, 38, tzinfo=ET)
print(f"\n  Ausfalldauer Login/Matchmaking: {(out_end - out_start).seconds // 60} min")
th_start = datetime(2026, 12, 5, 11, 20, tzinfo=ET)
print(f"  Ausfall begann {(out_start - th_start).seconds // 60} min nach Start der finalen Treasure Hours")
th_len = (datetime(2026, 12, 5, 13, 20, tzinfo=ET) - th_start).seconds / 60
print(f"  Laenge finale Treasure Hours: {th_len:.0f} min; davon gestoert: {(out_end - out_start).seconds/60/th_len:.1%}")
dt_s = datetime(2026, 12, 5, 20, 37, tzinfo=UTC)
print(f"  v44.00-Downtime geplant: {(datetime(2026,12,5,23,37,tzinfo=UTC)-dt_s).seconds/3600:.1f} h, "
      f"nach Verlaengerung: {(datetime(2026,12,6,0,7,tzinfo=UTC)-dt_s).seconds/3600:.1f} h")

print("\n" + "=" * 78)
print("2) WOCHENTAGE")
print("=" * 78)
WT = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
for d in [date(2026, 11, 1), date(2026, 11, 7), date(2026, 11, 14), date(2026, 11, 21),
          date(2026, 11, 28), date(2026, 12, 4), date(2026, 12, 5), date(2024, 11, 30),
          date(2023, 11, 4), date(2020, 12, 1)]:
    print(f"  {d.isoformat()} = {WT[d.weekday()]}")

print("\n" + "=" * 78)
print("3) SEASON-TAGESPEAKS 1.11.-4.12.2026 (TRACKER)")
print("=" * 78)
# (datum, peak_gesamt, peak_in_matches, peak_br, quelle)
# gesamt = 'connected/online' (FN360/livecounts, laut Seiten Epics 10-Min-Werte)
# in_matches = FortCharts bzw. FN360; br = Battle Royale (Quelle siehe Bericht)
season = [
    ("2026-11-01", 4_500_000, None, None, "Insider via TheGamer/CDKeyPrices (ca. 4,5-5 Mio., Launch-Queue 12 min)"),
    ("2026-11-07", 8_254_546, None, 4_470_000, "FN360 (gesamt); BR 4,47 Mio. via turbosmurfs (Tracker)"),
    ("2026-11-11", None, 3_132_744, None, "FortCharts (in Matches)"),
    ("2026-11-13", None, 3_203_597, None, "FortCharts (in Matches)"),
    ("2026-11-14", 9_564_240, 7_284_780, 7_000_000, "FN360/livecounts gesamt; FortCharts in Matches; BR ~7 Mio. 'queuing' (Leaker)"),
    ("2026-11-15", 6_009_925, 4_437_357, None, "FN360 gesamt; FortCharts in Matches"),
    ("2026-11-21", 6_446_456, None, None, "FN360"),
    ("2026-11-22", 4_335_487, None, None, "FN360"),
    ("2026-11-24", 2_864_233, None, None, "FN360/livecounts"),
    ("2026-11-25", 3_154_951, None, None, "FN360/livecounts"),
    ("2026-11-26", 2_933_340, None, None, "FN360/livecounts"),
    ("2026-11-27", 3_490_114, None, None, "FN360/livecounts"),
    ("2026-11-28", 6_827_862, 5_240_024, None, "FN360 (gesamt + in Matches)"),
    ("2026-11-29", 4_995_142, None, None, "FN360/livecounts"),
    ("2026-11-30", 2_762_303, None, None, "FN360/livecounts"),
    ("2026-12-04", 6_107_278, 4_580_000, None, "FN360 (gesamt); in Matches ca. 4,58 Mio."),
]
print(f"  {'Datum':10s} {'WT':2s} {'Peak gesamt':>12s} {'in Matches':>12s} {'BR':>11s}  Quelle")
for d, g, m, br, q in season:
    wd = WT[date.fromisoformat(d).weekday()]
    f = lambda x: f"{x:,}".replace(",", ".") if x else "-"
    print(f"  {d} {wd} {f(g):>12s} {f(m):>12s} {f(br):>11s}  {q}")

tot = [g for d, g, m, br, q in season if g and d != "2026-11-01"]
sat = [g for d, g, m, br, q in season if g and date.fromisoformat(d).weekday() == 5]
week = [g for d, g, m, br, q in season if g and date.fromisoformat(d).weekday() in (0, 1, 2, 3)]
print(f"\n  Tagespeak gesamt (n={len(tot)}): Median {median(tot)/1e6:.2f} Mio., Mittel {mean(tot)/1e6:.2f} Mio., "
      f"Min {min(tot)/1e6:.2f}, Max {max(tot)/1e6:.2f}")
print(f"  Samstage (n={len(sat)}): Mittel {mean(sat)/1e6:.2f} Mio. | Mo-Do (n={len(week)}): Mittel {mean(week)/1e6:.2f} Mio.")
ratios = [(d, m / g) for d, g, m, br, q in season if g and m]
for d, r in ratios:
    print(f"  Anteil in Matches am Gesamtpeak {d}: {r:.1%}")
r_dec5 = 12_274_043 / 15_631_527
print(f"  Anteil in Matches 5.12. (Fortnite.GG-Snapshot 12.274.043 / 15.631.527): {r_dec5:.1%}")
br_share_1107 = 4_470_000 / 8_254_546
print(f"  BR-Anteil am Gesamtpeak 7.11.: {br_share_1107:.1%}")
print(f"  BR-Anteil 14.11. (Leaker: ~7 Mio. BR von ~10 Mio.): {7/10:.0%}")
# BR-Peaks grob aus Gesamtpeaks ableiten (SCHAETZUNG)
BR_SHARE = (0.50, 0.70)
print(f"\n  SCHAETZUNG BR-Tagespeak typischer Tag (Median gesamt {median(tot)/1e6:.2f} Mio. x {BR_SHARE}): "
      f"{median(tot)*BR_SHARE[0]/1e6:.1f}-{median(tot)*BR_SHARE[1]/1e6:.1f} Mio.")
print(f"  SCHAETZUNG BR-Tagespeak Samstag (Mittel {mean(sat)/1e6:.2f} Mio.): "
      f"{mean(sat)*BR_SHARE[0]/1e6:.1f}-{mean(sat)*BR_SHARE[1]/1e6:.1f} Mio.")

print("\n" + "=" * 78)
print("4) 5.12.2026 - Kennzahlen")
print("=" * 78)
peak_gg = 19_436_387
epic = 18_000_000
prev_gg = 14_343_880
galactus = 15_300_000
print(f"  Fortnite.GG-Peak vs. alter Tracker-Rekord (14.343.880, 30.11.2024): +{peak_gg/prev_gg-1:.1%}")
print(f"  Epic '>18 Mio.' vs. Galactus 15,3 Mio. (Epic, 1.12.2020): +{epic/galactus-1:.1%}")
print(f"  Fortnite.GG-Peak vs. Epic-Wert: Differenz {(peak_gg-epic)/1e6:.2f} Mio. ({peak_gg/epic-1:.1%})")
print(f"  5.12.-Peak vs. Season-Median-Tagespeak: x{peak_gg/median(tot):.1f}; vs. 4.12.: x{peak_gg/6_107_278:.1f}")

print("\n" + "=" * 78)
print("5) MODELL: gleichzeitig (CCU) -> verschiedene Spieler")
print("=" * 78)
print("""  Ansatz A (Fenster T): N(T) ~ CCU_avg * (1 + T/S)
     S = mittlere Sessiondauer. Herleitung: Im Gleichgewicht kommen pro Minute
     CCU/S neue Spieler hinzu (Little's Law: CCU = Ankunftsrate * S).
     Zu Beginn sind CCU Spieler da, in T Minuten kommen CCU*T/S dazu.
  Ansatz B (Tag): DAU ~ CCU_avg_Tag * 24 h / Spielzeit_pro_DAU
                 = PeakCCU * (avg/peak) * 24 / h_pro_Spieler
  Ansatz C: DAU ~ PeakCCU * r,  r = DAU/PeakCCU (ANNAHME 2-6, s. Bericht)""")

def n_window(ccu_avg, T, S):
    return ccu_avg * (1 + T / S)

print("\n  A) Faktor (1 + T/S):")
Ts = [60, 120, 240, 1440]
Ss = [45, 60, 90, 120, 180]
print("     S\\T   " + "".join(f"{T:>8d}" for T in Ts))
for S in Ss:
    print(f"     {S:>4d}  " + "".join(f"{1+T/S:>8.2f}" for T in Ts))

print("\n  A) Finale Treasure Hours 5.12. (T = 120 min), alle Modi:")
# ANNAHME: mittlere CCU im Fenster 16-18 Mio. (16 Mio.+ um ~18:00 MEZ, ~18 Mio. in TH laut Beebom/Polygon)
for ccu in (16e6, 18e6):
    vals = [n_window(ccu, 120, S) / 1e6 for S in (60, 90, 120, 180)]
    print(f"     CCU_avg {ccu/1e6:.0f} Mio.: S=60:{vals[0]:.0f}  S=90:{vals[1]:.0f}  S=120:{vals[2]:.0f}  S=180:{vals[3]:.0f}  (Mio.)")
print("  A) Finale Treasure Hours, nur Battle Royale (BR-CCU 10-12 Mio., ANNAHME):")
lo = n_window(10e6, 120, 180) / 1e6
mid = n_window(11e6, 120, 120) / 1e6
hi = n_window(12e6, 120, 60) / 1e6
print(f"     niedrig (10 Mio., S=180): {lo:.1f} Mio. | mittel (11 Mio., S=120): {mid:.1f} Mio. | hoch (12 Mio., S=60): {hi:.1f} Mio.")

print("\n  B) Tages-Unique (DAU) aus Kurvenintegral:")
def dau_b(peak, avg_over_peak, h_per_player):
    return peak * avg_over_peak * 24 / h_per_player
# typischer Season-Tag
p = median(tot)
for a in (0.5, 0.6):
    for h in (1.5, 2.0, 3.0):
        print(f"     typ. Tag Peak {p/1e6:.2f} Mio., avg/peak={a}, {h} h/Spieler -> DAU {dau_b(p,a,h)/1e6:5.1f} Mio. "
              f"(DAU/Peak {dau_b(p,a,h)/p:.1f})")
print("     livecounts 24h-Chart: Tief 1.943.218 / Hoch 6.113.600 -> Tief/Hoch = "
      f"{1_943_218/6_113_600:.2f} (stuetzt avg/peak ~0,5-0,65)")

print("\n  B/C) 5.12.2026 (Event-Tag: spitzer Peak -> niedrigeres avg/peak):")
for a in (0.35, 0.45, 0.55):
    for h in (2.0, 3.0):
        d = dau_b(peak_gg, a, h)
        print(f"     Peak 19,44 Mio., avg/peak={a}, {h} h/Spieler -> DAU {d/1e6:5.1f} Mio. (r={d/peak_gg:.1f})")
print("  C) r = DAU/PeakCCU:")
for r in (2.0, 2.5, 3.0, 4.0):
    print(f"     r={r}: typ. Tag {p*r/1e6:5.1f} Mio. | 5.12. {peak_gg*r/1e6:5.1f} Mio.")

print("\n  Plausibilitaets-Check gegen Epic-Rekord 44,7 Mio. Spieler an einem Tag (4.11.2023):")
for r in (3, 4, 5):
    print(f"     bei r={r} entspraeche das einem Tagespeak von {44.7/r:.1f} Mio. gleichzeitig")

print("\n  B') 5.12.2026 Tageskurve stueckweise (UTC-Tag; Segmentmittel = ANNAHME, gestuetzt auf Snapshots):")
# Segment: (von_UTC, bis_UTC, mittlere CCU niedrig, hoch)
segs = [
    ("00:00-16:00 UTC (01-17 MEZ)", 16.0, 4e6, 8e6),    # 00 UTC ~6 Mio. (US-Abend), Nachttief ~2-3 Mio., Ramp auf 15 Mio.+ bis 16 UTC
    ("16:00-20:37 UTC (17-21:37 MEZ)", 4.6, 15e6, 17.5e6),  # 15,6-16,9 Mio. vor Event, ~18 Mio. TH, 19,4 Mio. Peak
    ("20:37-24:00 UTC (21:37-01 MEZ)", 3.4, 0.0, 0.0),  # v44.00-Downtime, Server offline
]
ph_lo = sum(h * lo for _, h, lo, hi in segs)
ph_hi = sum(h * hi for _, h, lo, hi in segs)
for n, h, lo, hi in segs:
    print(f"     {n:32s} {h:4.1f} h x {lo/1e6:4.1f}-{hi/1e6:4.1f} Mio.")
print(f"     Spielerstunden: {ph_lo/1e6:.0f}-{ph_hi/1e6:.0f} Mio. h -> avg/peak {ph_lo/24/peak_gg:.2f}-{ph_hi/24/peak_gg:.2f}")
res = []
for h in (2.0, 2.5, 3.0, 4.0):
    a, b = ph_lo / h, ph_hi / h
    res += [a, b]
    print(f"     {h} h Spielzeit/Spieler -> DAU {a/1e6:5.1f}-{b/1e6:5.1f} Mio. (r={a/peak_gg:.1f}-{b/peak_gg:.1f})")

print("\n  ZUSAMMENFASSUNG (SCHAETZUNG):")
print("     2-h-Fenster: verschiedene Spieler ~ 1,7-3x mittlere CCU (zentral ~2x bei S~120 min)")
print("     Tag: DAU ~ 2,5-7x Peak-CCU; normaler Tag eher 4-7x, Event-Tag mit Downtime eher 2,5-5x")
lo5, hi5 = ph_lo / 4.0, ph_hi / 2.0
print(f"     5.12.2026 (UTC-Tag) grob: {lo5/1e6:.0f}-{hi5/1e6:.0f} Mio. verschiedene Spieler, "
      f"zentral ~{(ph_lo+ph_hi)/2/3.0/1e6:.0f} Mio. (3 h/Spieler) - sehr unsicher")
