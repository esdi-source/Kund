#!/usr/bin/env python3
"""Agent 4 - Zeitumrechnungen fuer Roadmap / Tagesplan (Piraten-Token-Fenster).

Alle Eingangszeiten stammen aus den in agent4_roadmap.md genannten Quellen.
Ausgabe: MEZ (Europe/Berlin) - im Dezember = UTC+1 (keine Sommerzeit).
"""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

BER = ZoneInfo("Europe/Berlin")
UTC = ZoneInfo("UTC")
ET = ZoneInfo("America/New_York")

WT = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def fmt(dt):
    b = dt.astimezone(BER)
    return f"{WT[b.weekday()]} {b:%d.%m.%Y %H:%M} MEZ (UTC {dt.astimezone(UTC):%d.%m. %H:%M}, ET {dt.astimezone(ET):%d.%m. %H:%M})"


print("=== 1) Event / Downtime 5./6.12.2026 ===")
event_start = datetime(2026, 12, 5, 14, 0, tzinfo=ET)          # Out of Time, 2 PM ET
preshow = datetime(2026, 12, 5, 13, 20, tzinfo=ET)              # Pre-Show 1:20 PM ET
dt_start = datetime(2026, 12, 5, 20, 37, tzinfo=UTC)            # Epic Status: Wartung ab 20:37 UTC
dt_end = datetime(2026, 12, 6, 0, 7, tzinfo=UTC)                # Epic Status: bis 00:07 UTC
dt_end_alt = datetime(2026, 12, 5, 18, 37, tzinfo=ET)           # Nacionale (fruehere Angabe) 6:37 PM ET
twitch_start = datetime(2026, 12, 5, 9, 0, tzinfo=ET)
twitch_end = datetime(2026, 12, 7, 9, 0, tzinfo=ET)
login_start = datetime(2026, 12, 5, 9, 0, tzinfo=ET)
login_end = datetime(2026, 12, 5, 15, 0, tzinfo=ET)
for name, t in [("Pre-Show Out of Time", preshow), ("Out of Time Start", event_start),
                ("v44.00 Wartung Beginn", dt_start), ("v44.00 Wartung Ende (Epic Status)", dt_end),
                ("v44.00 Ende (fruehere Schaetzung Nacionale)", dt_end_alt),
                ("Login-Belohnung Beginn", login_start), ("Login-Belohnung Ende", login_end),
                ("Twitch-Drops Beginn", twitch_start), ("Twitch-Drops Ende", twitch_end)]:
    print(f"{name:45s} {fmt(t)}")
print(f"Dauer Wartung laut Epic-Status: {(dt_end - dt_start)}")

print("\n=== 2) Shop-Reset 00:00 UTC in MEZ ===")
for d in range(5, 21):
    r = datetime(2026, 12, d, 0, 0, tzinfo=UTC)
    print(f"Shop {d:02d}.12. ab {fmt(r)}")

print("\n=== 3) Token-Fenster ===")
akt = datetime(2026, 12, 5, 19, 25, tzinfo=BER)
ende_a = akt + timedelta(days=14)
print(f"Aktivierung                      {fmt(akt)}")
print(f"Variante A: Ende (+14 x 24 h)    {fmt(ende_a)}")
letzter_reset = datetime(2026, 12, 19, 0, 0, tzinfo=UTC)
print(f"Letzter Shop-Reset im Fenster A  {fmt(letzter_reset)}")
print(f"Zeit fuer Shop 19.12. in A       {ende_a - letzter_reset}")
naechster = datetime(2026, 12, 20, 0, 0, tzinfo=UTC)
print(f"Naechster Reset (ausserhalb A)   {fmt(naechster)}")
# Anzahl voll/teilweise nutzbarer Shop-Tage in Variante A
tage = []
for d in range(5, 21):
    s = datetime(2026, 12, d, 0, 0, tzinfo=UTC)
    e = s + timedelta(days=1)
    lo, hi = max(s, akt), min(e, ende_a)
    if hi > lo:
        tage.append((d, hi - lo))
print("Shop-Tage (UTC-Datum) mit Nutzungsdauer in A:")
for d, dur in tage:
    print(f"   Shop {d:02d}.12.: {dur}")
print(f"=> {len(tage)} Shop-Rotationen beruehrt (davon erste/letzte nur teilweise)")

print("\n--- Variante B: moegliche globale Kappung (andere Agenten pruefen) ---")
kappungen = {
    "15.12. 23:59 UTC": datetime(2026, 12, 15, 23, 59, tzinfo=UTC),
    "15.12. 23:59 ET": datetime(2026, 12, 15, 23, 59, tzinfo=ET),
    "16.12. 00:00 UTC": datetime(2026, 12, 16, 0, 0, tzinfo=UTC),
    "16.12. 23:59 UTC": datetime(2026, 12, 16, 23, 59, tzinfo=UTC),
    "16.12. 23:59 ET": datetime(2026, 12, 16, 23, 59, tzinfo=ET),
}
for k, t in kappungen.items():
    verlust = ende_a - t
    print(f"Kappung {k:18s} -> {fmt(t)} | Verlust ggü. A: {verlust}")

print("\n=== 4) Winterfest / v44.10 (Leak) ===")
wf = datetime(2026, 12, 17, 0, 0, tzinfo=UTC)
print(f"Winterfest-Shop fruehestens      {fmt(wf)}")
# typischer Patch-Downtime-Beginn bei Epic: 4 AM ET (SCHAETZUNG, historisches Muster)
patch = datetime(2026, 12, 17, 4, 0, tzinfo=ET)
print(f"Typ. Downtime-Beginn 4 AM ET     {fmt(patch)}  [SCHAETZUNG]")
wf_ende = datetime(2027, 1, 7, 0, 0, tzinfo=UTC)
print(f"Winterfest Ende (Leak, 7.1.27)   {fmt(wf_ende)}  [Uhrzeit SCHAETZUNG]")

print("\n=== 5) Restzeit ab jetzt ===")
jetzt = datetime(2026, 12, 6, 0, 35, tzinfo=BER)
print(f"Jetzt                            {fmt(jetzt)}")
print(f"Rest bis Ende A                  {ende_a - jetzt}")
print(f"Rest bis Kappung 16.12. 00:00 UTC {kappungen['16.12. 00:00 UTC'] - jetzt}")
print(f"Lil Uzi Vert verlaesst Shop 12.12. -> letzter sicherer Zeitpunkt: vor {fmt(datetime(2026,12,12,0,0,tzinfo=UTC))} (konservativ) bzw. vor {fmt(datetime(2026,12,13,0,0,tzinfo=UTC))}")

print("\n=== 6) 2027-Aktivierung (Nutzerangabe 1.1.-15.12.2027) ===")
a27 = datetime(2027, 12, 15, 23, 59, tzinfo=BER)
print(f"Spaeteste Aktivierung 15.12.2027 23:59 MEZ -> Ende {fmt(a27 + timedelta(days=14))}")
a27b = datetime(2027, 1, 1, 1, 0, tzinfo=BER)
print(f"Aktivierung 1.1.2027 01:00 MEZ -> Ende {fmt(a27b + timedelta(days=14))}")
