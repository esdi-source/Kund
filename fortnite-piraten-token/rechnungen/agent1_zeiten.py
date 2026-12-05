#!/usr/bin/env python3
"""
Agent 1 - Zeitrechnungen zum Fortnite "Pirate Shop Access"-Token (Piraten-Token).

Alle Umrechnungen mit zoneinfo (IANA-Zeitzonen), keine festen Offsets "von Hand"
ausser dort, wo die Quelle selbst einen festen Offset nennt (z. B. "GMT-6").

Ausfuehren:  python3 agent1_zeiten.py
"""
from datetime import datetime, timedelta, timezone
from math import log
from zoneinfo import ZoneInfo

BER = ZoneInfo("Europe/Berlin")      # MEZ/MESZ
NY = ZoneInfo("America/New_York")    # ET (EST/EDT)
UTC = timezone.utc
GMT_MINUS_6 = timezone(timedelta(hours=-6))  # so im In-Game-Screenshot angegeben ("GMT-6")

WOCHENTAG = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]


def fmt(dt: datetime) -> str:
    """Ein Zeitpunkt in Berlin, UTC und New York."""
    b = dt.astimezone(BER)
    u = dt.astimezone(UTC)
    n = dt.astimezone(NY)
    return (f"{WOCHENTAG[b.weekday()]} {b:%d.%m.%Y %H:%M} {b.tzname()} | "
            f"{u:%d.%m.%Y %H:%M} UTC | "
            f"{n:%d.%m.%Y %I:%M %p} {n.tzname()}")


def zeile(titel: str, dt: datetime) -> None:
    print(f"  {titel:<62} {fmt(dt)}")


def naechster_reset(dt: datetime) -> datetime:
    """Naechster taeglicher Item-Shop-Reset (00:00 UTC) nach dt."""
    u = dt.astimezone(UTC)
    mitternacht = u.replace(hour=0, minute=0, second=0, microsecond=0)
    return mitternacht if mitternacht >= u else mitternacht + timedelta(days=1)


def letzter_reset(dt: datetime) -> datetime:
    """Letzter taeglicher Item-Shop-Reset (00:00 UTC) vor/gleich dt."""
    u = dt.astimezone(UTC)
    return u.replace(hour=0, minute=0, second=0, microsecond=0)


print("=" * 110)
print("1) AKTIVIERUNG 2026 DES NUTZERS UND MOEGLICHE FENSTER-ENDEN")
print("=" * 110)
aktivierung = datetime(2026, 12, 5, 19, 25, tzinfo=BER)  # Angabe des Nutzers, ca.-Wert
zeile("Aktivierung (Nutzerangabe, ca.)", aktivierung)

# Szenario A: exakt 14 x 24 h (Echtzeit-Countdown ab Klick auf "Aktivieren")
# exakt 336 h Echtzeit: ueber UTC rechnen (Wanduhr-Addition waere bei DST-Wechsel falsch)
ende_a = (aktivierung.astimezone(UTC) + timedelta(days=14)).astimezone(BER)
zeile("A) exakt 14x24h ab Aktivierung (wahrscheinlichstes Szenario)", ende_a)

# Kontrolle: liegt eine Zeitumstellung dazwischen? (Dez. -> nein)
print(f"     UTC-Offset Start {aktivierung.utcoffset()}, Ende {ende_a.astimezone(BER).utcoffset()} "
      f"-> keine Zeitumstellung, Wanduhrzeit bleibt gleich")

# Szenario B: Ende wird auf den naechsten Shop-Reset aufgerundet
ende_b = naechster_reset(ende_a)
zeile("B) aufgerundet auf naechsten Shop-Reset (00:00 UTC)", ende_b)

# Szenario C: 14 'Shop-Tage' inkl. Aktivierungstag, Ende am Reset (konservativstes Szenario)
ende_c = letzter_reset(aktivierung) + timedelta(days=14)
zeile("C) 14 Shop-Tage inkl. Aktivierungstag (konservativ)", ende_c)

# Shop-Rotationen, die der Nutzer im Fenster erlebt
erste_rotation = letzter_reset(aktivierung)
print("\n  Item-Shop-Tage (Reset 00:00 UTC = 01:00 MEZ), die im Fenster A liegen:")
tag = erste_rotation
n = 0
while tag < ende_a:
    n += 1
    ende_tag = tag + timedelta(days=1)
    teil = " (nur teilweise)" if (tag < aktivierung or ende_tag > ende_a) else ""
    b0, b1 = tag.astimezone(BER), min(ende_tag, ende_a).astimezone(BER)
    print(f"    Shop-Tag {n:2d}: {WOCHENTAG[b0.weekday()]} {b0:%d.%m. %H:%M} -> "
          f"{WOCHENTAG[b1.weekday()]} {b1:%d.%m. %H:%M} MEZ{teil}")
    tag = ende_tag
print(f"  -> {n} unterschiedliche Shop-Tage beruehrt (erster und letzter nur teilweise).")

print("\n" + "=" * 110)
print("2) GLOBALE FRISTEN 2026 (Aktivierungs-Deadline)")
print("=" * 110)
dl_screenshot = datetime(2026, 12, 15, 18, 0, tzinfo=GMT_MINUS_6)
zeile("In-Game-Screenshot: 'activated by Dec 15, 2026, 6 PM GMT-6'", dl_screenshot)
dl_et = datetime(2026, 12, 15, 19, 0, tzinfo=NY)
zeile("Presse: 'Dec 15, 2026, 7 PM ET'", dl_et)
print(f"     identisch? {dl_screenshot == dl_et}")
dl_falsch = datetime(2026, 12, 16, 19, 0, tzinfo=NY)
zeile("Abweichende Angabe: 'Mi 16.12.2026 7 PM EST' (vermutl. Fehler)", dl_falsch)
print(f"     Differenz zur Screenshot-Deadline: {dl_falsch - dl_screenshot}")
spaetestes_ende_2026 = dl_screenshot.astimezone(UTC) + timedelta(days=14)
zeile("Theor. spaetestes 2026-Fensterende (Aktivierung genau zur Deadline)", spaetestes_ende_2026)
beebom_31 = datetime(2026, 12, 31, 0, 0, tzinfo=UTC)
zeile("Beebom-Angabe 'bis 31.12.2026' (00:00 UTC angenommen)", beebom_31)
print(f"     Differenz Beebom-31.12. vs. Deadline+14d: {beebom_31 - spaetestes_ende_2026}")

print("\n" + "=" * 110)
print("3) TREASURE HUNTERS: FINALER TAG 05.12.2026")
print("=" * 110)
for titel, dt in [
    ("Finale Treasure Hours Start (Variante 11:00 AM ET)", datetime(2026, 12, 5, 11, 0, tzinfo=NY)),
    ("Finale Treasure Hours Start (Variante 11:20 AM ET)", datetime(2026, 12, 5, 11, 20, tzinfo=NY)),
    ("Finale Treasure Hours Ende 1:20 PM ET", datetime(2026, 12, 5, 13, 20, tzinfo=NY)),
    ("Out of Time: Doors/Pre-Show 1:20 PM ET (By-Epic-Playlists zu)", datetime(2026, 12, 5, 13, 20, tzinfo=NY)),
    ("Out of Time: Event-Start 2:00 PM ET", datetime(2026, 12, 5, 14, 0, tzinfo=NY)),
    ("Hope-Outfits: Aktivierungs-Cutoff 05.12. 20:00 UTC", datetime(2026, 12, 5, 20, 0, tzinfo=UTC)),
]:
    zeile(titel, dt)

hope_cutoff = datetime(2026, 12, 5, 20, 0, tzinfo=UTC)
print(f"\n  Aktivierung des Nutzers vor Hope-Cutoff? {aktivierung < hope_cutoff} "
      f"(Puffer: {hope_cutoff - aktivierung})")
zeile("Hope-Outfits spaetestens (Aktivierung + 72 h)", aktivierung + timedelta(hours=72))
zeile("Hope-Outfits spaetestens (Cutoff + 72 h, konservativ)", hope_cutoff + timedelta(hours=72))
th_ende = datetime(2026, 12, 5, 13, 20, tzinfo=NY)
print(f"  Abstand Ende finale Treasure Hours -> Aktivierung: {aktivierung - th_ende}")

print("\n" + "=" * 110)
print("4) FRUEHERE TREASURE HOURS (nur Zeiten, die in Quellen genannt wurden)")
print("=" * 110)
zeile("07.11. 9:00 PM ET (Abend-Session, Presse: 2,0x?)", datetime(2026, 11, 7, 21, 0, tzinfo=NY))
zeile("07.11. 11:00 PM ET (Ende)", datetime(2026, 11, 7, 23, 0, tzinfo=NY))
print("  Hinweis: US-Sommerzeit endete am 01.11.2026, EU-Sommerzeit am 25.10.2026 ->"
      " im November gilt ET = UTC-5, MEZ = UTC+1 (6 h Differenz).")

print("\n" + "=" * 110)
print("5) 2027-FENSTER")
print("=" * 110)
for titel, dt in [
    ("Start 01.01.2027 00:00 UTC (falls UTC-basiert)", datetime(2027, 1, 1, 0, 0, tzinfo=UTC)),
    ("Start 01.01.2027 00:00 ET (falls ET-basiert)", datetime(2027, 1, 1, 0, 0, tzinfo=NY)),
    ("Start 01.01.2027 00:00 MEZ (falls lokal)", datetime(2027, 1, 1, 0, 0, tzinfo=BER)),
    ("Deadline 15.12.2027 7 PM ET (Analogie zu 2026, unbestaetigt)", datetime(2027, 12, 15, 19, 0, tzinfo=NY)),
]:
    zeile(titel, dt)
dl27 = datetime(2027, 12, 15, 19, 0, tzinfo=NY)
zeile("Theor. spaetestes 2027-Fensterende (Deadline + 14 d)", dl27.astimezone(UTC) + timedelta(days=14))
print("  Zeitumstellungen 2027 in Berlin: 28.03. und 31.10.2027 -> ein 14-Tage-Fenster, das")
print("  darueber laeuft, verschiebt die Berliner Wanduhrzeit des Endes um 1 h. Pruefung:")
for start in [datetime(2027, 3, 20, 19, 25, tzinfo=BER), datetime(2027, 10, 25, 19, 25, tzinfo=BER)]:
    print(f"    Start {fmt(start)}\n    Ende  {fmt(start + timedelta(days=14))}  (Python-Wanduhr-Addition)")
    echt = (start.astimezone(UTC) + timedelta(days=14)).astimezone(BER)
    print(f"    Ende  {fmt(echt)}  (exakt 336 h Echtzeit)")

print("\n" + "=" * 110)
print("6) DROP-QUOTEN (SCHAETZUNG auf Basis der Epic-Angabe 1:137.500 pro Kiste)")
print("=" * 110)
basis = 1 / 137_500
for name, mult in [("normal", 1.0), ("Treasure Hours 1,5x", 1.5),
                   ("Presse: 2,0x (07.11.?)", 2.0), ("finale Treasure Hours 10x", 10.0)]:
    p = basis * mult
    n50 = log(0.5) / log(1 - p)
    print(f"  {name:<28} p = 1:{1/p:>9,.0f} pro Kiste | Kisten fuer 50 % Chance: {n50:>9,.0f}"
          f" | P(>=1 in 100 Kisten) = {1-(1-p)**100:.4%}")
print("  Community-Zahl 1:700.000 ist ~5,1x seltener als die Epic-Angabe:",
      f"{700_000/137_500:.2f}x")
