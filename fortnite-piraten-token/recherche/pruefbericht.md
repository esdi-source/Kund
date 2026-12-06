# Prüfbericht: Piraten-Token ("Pirate Shop Access")

**Prüf-Agent (unabhängig, hat keine der geprüften Ergebnisse erstellt)**
**Stand:** So 06.12.2026, ca. 01:10 MEZ
**Prüfcode:** `rechnungen/pruefung.py` (eigener Code, ruft keine Agent-Scripts auf). Ergebnisse unter `/tmp/claude-0/s/910739545036/scratchpad/pruefung/pruefung_ergebnis.json`.
**Frische Downloads (06.12. ca. 01:06 MEZ):** `/tmp/claude-0/s/910739545036/scratchpad/pruefung/dl/`. Inhalt:
- itemshop.gg/fortnite/pirate-token
- fortnite-api.com/v2/shop (Shop vom 06.12., 00:00 UTC)
- status.epicgames.com, Incidents und Scheduled Maintenances (JSON-API)

**Websuchen:** 21, Modus "standard".
**Korrekturliste:** `recherche/korrekturen.json`.

---

## 0. Ergebnis in Kürze

- **Die Rechnungen stimmen.** Ich habe nachgerechnet:
  - Wahrscheinlichkeiten, Mediane, Typical-Gamer-Perzentil, Nutzerrechnung
  - Euro-Umrechnungen und Vergleiche in `konsolidiert.json`
  - alle Zeitumrechnungen
  - Agent 6 (Basislauf und Monte Carlo des Finales)

  Die Abweichungen liegen unter 0,5 € bzw. im Rundungsbereich. Mein eigenes Monte Carlo für das Finale reproduziert Agent 6 fast exakt: P10/P50/P90 = 97.467 / 173.762 / 308.588.
- **Die Kernzahlen sind bestätigt:**
  - Quote 1:137.500 und Treasure-Hours-Faktor 1,5x laut Epic-Hilfeartikel
  - 10x am 05.12., 17:20–19:20 MEZ (11:20–13:20 ET)
  - Ausfall 17:27–17:38 MEZ, jetzt **direkt von der Epic-Statusseite** belegt: 16:27:19–16:38:47 UTC, 11,5 min
  - Aktivierungsfrist 16.12., 01:00 MEZ
  - Hope-Stichtag 05.12., 21:00 MEZ
  - itemshop.gg-Werte (841.000 / 970.700)
  - Lil Uzi Vert bis 12.12., v44.10 am 17.12.
  - die historischen Epic-Rekorde (8,3 / 10,7 / 12,3 / 15,3 Mio.)
  - Mindestlohn 13,90 €, Battle Pass 800 V-Bucks
- **Wichtigste Korrekturen:**
  1. Der **Shop vom 06.12.** enthält laut API-Stand 00:00 UTC **weder Drake-Outfits noch hololive Fubuki/Pekora noch den Scout-Elf-Sidekick**. Agent 4 und Agent 8 hatten diese drei Leaks für den 06.12. mit ★★★ eingeplant. Der Befund ist vorläufig, weil Epic den Shop nach der Downtime noch ändern könnte.
  2. **Labels sind zu stark:**
     - Agent 7 markiert 10x, 2x (07.11.), 3x (04.12.) und "100 Mio. Spieler" als OFFIZIELL. Es gibt aber keine Epic-Primärquelle, also höchstens PRESSE.
     - Agent 5 stuft 1:137.500 umgekehrt als LEAK ein ("Epic hat nie Quoten veröffentlicht"). Das ist falsch, denn der Epic-Hilfeartikel existiert.
  3. **Doki Doki Literature Club** bleibt laut API bis **09.12., 23:59 UTC** im Shop (= 10.12., 00:59 MEZ). Agent 4 führte das nur als unbestätigten Leak.
  4. **Agent 2** nennt veraltete itemshop.gg-Werte (831.000 / 939.000 / 255.000). Die richtigen Werte: 841.000; bester Tag 933.000, inzwischen 945.000; Tageswert 264.300.
  5. **Quellenqualität:** Mehrere Agents zitieren Seiten, die Agent 1 als SEO-/KI-Spam einstuft, darunter pirateshoptoken.org, ofzenandcomputing.com, rosenberryrooms.com, beatcopgame.com, two-minute-drill.com und spritechecklist.org.
- **Nicht prüfbar:**
  - "mehr als 18 Mio." (Epic) und 19.436.387 (Fortnite.GG) für den 05.12. Meine Suchen fanden keinen einzigen Treffer, vermutlich weil der Suchindex noch nicht aktuell ist.
  - 3x-Boost am 04.12. und "100 Mio. Season-Spieler"
  - Direwolf Pup am 08.12. (bestätigt ist nur der Shop-Auftritt 22.–29.08.)
  - Euro-Preise der Pakete ab 2.400 V-Bucks

---

## 1. Stichprobe der wichtigsten Zahlen (Quellenprüfung)

| # | Aussage | Ergebnis | Beleg |
|---|---|---|---|
| 1 | Quote 1:137.500 pro Kiste, Treasure Hours 1,5x | **bestätigt, OFFIZIELL** | Epic-Hilfe a14361627 (im Suchindex: https://www.epicgames.com/help/c-34254770/c-33726977/a14361627); GGRecon, esports.gg, GameRiv |
| 2 | 07.11.: 2x | **teilweise.** Laut übereinstimmender PRESSE galt 1,5x in Session 1 (14–16 ET = 20–22 MEZ) und 2x in Session 2 (21–23 ET = 08.11., 03–05 MEZ). Einen @FortniteStatus-Post zu 2x habe ich **nicht** gefunden | timesaver.gg, theclick.gg, playnews.gg (Suchauszüge) |
| 3 | 3x am 04.12., 18–21 ET (= 05.12., 00:00–03:00 MEZ) | **nicht prüfbar**: Meine Suche fand keinen Beleg. Die Zeitumrechnung stimmt | Quellen von Agent 7 (VICE, esports.gg, @FNBRunderground) |
| 4 | 10x am 05.12., 17:20–19:20 MEZ (11:20–13:20 ET) | **bestätigt (PRESSE)**, mehrere Quellen. Ein Epic-Primärbeleg fehlt, ein Teil der Presse spricht von "Leakers" | games.gg, esportnow.gg, beebom.com, dexerto.fr |
| 5 | Ausfall 17:27–17:38 MEZ | **bestätigt, OFFIZIELL**: Incident "Fortnite Login & Matchmaking Issues", 16:27:19 bis 16:38:47 UTC = 11,5 min | status.epicgames.com/api/v2/incidents.json |
| 6 | Ausfall 18.11. dauerte 38 min | **bestätigt** (37,9 min). Damit ist die "38 Minuten" bei Agent 5 als anderer Vorfall richtig zugeordnet | ebd. |
| 7 | v44.00-Downtime 21:37 bis 01:07 MEZ | **bestätigt, OFFIZIELL** | status.epicgames.com/api/v2/scheduled-maintenances.json |
| 8 | Aktivierungsfrist "15.12., 7 PM ET" = "6 PM GMT-6" = 16.12., 01:00 MEZ | **bestätigt (PRESSE, In-Game-Screenshot)**, Rechnung identisch | playnews.gg, techstory.in; Rechnung `pruefung.py` A |
| 9 | Fensterende 19.12., 19:25 MEZ (14 × 24 h) | **Rechnung richtig.** Dass der Timer beim Klick startet und es keine Kappung gibt, berichtet nur die Presse. Eine Epic-Primärquelle fehlt, deshalb SCHÄTZUNG | Rechnung A; playnews.gg |
| 10 | Hope-Bonus bei Aktivierung bis 05.12., 20:00 UTC (= 21:00 MEZ); Gutschrift bis 72 h | **bestätigt (PRESSE übereinstimmend).** Den Epic-Artikel habe ich nicht selbst eingesehen. Der Nutzer hatte 95 min Puffer; Gutschrift spätestens Di 08.12., ca. 19:25 MEZ | tier1settings, theclick.gg, timesaver.gg (Suchauszüge); Rechnung A |
| 11 | Epic-Rekordkette 8,3 → 10,7 → 12,3 → 15,3 Mio. | **bestätigt** | PC Gamer ("exceeds 8.3 million"), Variety/PocketGamer (10,7), GameSpot/GamesRadar (12,3), GamesRadar (15,3) |
| 12 | "mehr als 18 Mio." (Epic, Out of Time) | **nicht prüfbar**: 3 Suchen ohne Treffer zu "Out of Time" | – |
| 13 | Fortnite.GG: 6,17 / 14,34 Mio. | **bestätigt** (PC Gamer 6M+, Dexerto/Insider Gaming 14,3) | Suchauszüge |
| 14 | Fortnite.GG: 11,62 Mio. (Big Bang) | nicht selbst geprüft; Agent 8 nennt Sportskeeda/Dexerto | – |
| 15 | Fortnite.GG: 19.436.387 | **nicht prüfbar** (fortnite.gg liefert 403; kein Suchtreffer) | – |
| 16 | Zero Hour 10,5 Mio. (29.11.2025) | **bestätigt** (Epic auf X, über PC Gamer und Push Square) | pushsquare.com, pcgamer.com |
| 17 | 44,7 Mio. Spieler an einem Tag (04.11.2023) | **bestätigt** | Fortune |
| 18 | 100 Mio. Season-Spieler (Stand 04.12.) | **nicht prüfbar.** Meine Suche fand nur allgemeine "100 Mio. MAU"-Meldungen. Agent 7s Label OFFIZIELL ist zu stark | – |
| 19 | 800 V-Bucks = 8,99 € seit 19.03.2026; Battle Pass 800 V-Bucks | **bestätigt (PRESSE + Epic-News im Index)** | PC Games, GosuGamers, Dot Esports, fortnite.com/news/fortnite-v-bucks-price-increase |
| 20 | 2.400 = 22,99 €, 4.500 = 36,99 €, 12.500 = 89,99 € | **nur teilweise.** 12.500 = 89,99 $ ist bestätigt (VICE). Die Euro-Beträge für die größeren Pakete fand ich nicht im Suchauszug; plausibel bei gleichen Zahlen in $ und € | VICE; Euro: nicht prüfbar |
| 21 | Mindestlohn 13,90 € (2026), 14,60 € (2027) | **bestätigt, OFFIZIELL** | bundesregierung.de |
| 22 | itemshop.gg: 841.000 bei Aktivierung 05.12. | **bestätigt** (Roh 05.12., 23:45 und frisch 06.12., 01:06: "~841,000"; davon 264.300 sicher, 370 Items) | itemshop_pirate.html, itemshop_pirate_neu.html |
| 23 | itemshop.gg: Rekord 970.700, 20.11.–03.12.2026 | **bestätigt** | ebd. |
| 24 | itemshop.gg: 933.000 bei Aktivierung 15.12. | **bestätigt für 05.12., 23:45**; frisch jetzt **~945.000** (Spanne 758k–1.392k). Die Prognose schwankt | ebd. |
| 25 | itemshop.gg zählt Bundles nicht im Wert | **bestätigt** ("Bundles are counted by number but not in the total, so every figure here is a floor") | ebd. |
| 26 | Typical Gamer 196.880 (Beebom) / 197.180 (esports.gg, On-Screen-Zähler); Fund am 02.12. durch LEGIQN | **bestätigt (PRESSE)** | beebom.com, esports.gg |
| 27 | Lil Uzi Vert bis 12.12. | **bestätigt (API)**: outDate 12.12., 23:59 UTC = **13.12., 00:59 MEZ** | fortnite-api.com/v2/shop (05.12. und 06.12.) |
| 28 | Cap'n Hatsune Miku bis 14.12. | **bestätigt (API)**: 14.12., 23:59 UTC | ebd. |
| 29 | DDLC "Ende 04.12. oder 09.12.?" | **geklärt (API)**: 09.12., 23:59 UTC | ebd. (Monika, outDate 2026-12-09) |
| 30 | Direwolf Pup am 08.12. | **nicht prüfbar (LEAK).** Bestätigt ist nur der frühere Shop-Auftritt 22.–29.08.2026 zu 1.500 V-Bucks (zwei Quellen nennen 1.200) | beebom.com, allthings.how |
| 31 | v44.10 am Do 17.12. | **bestätigt** ("Fix targeted for v44.10 (December 17)", Epic-Forum) | forums.unrealengine.com/t/v44-00-known-issues-and-pre-release-updates/2876693 |
| 32 | Winterfest 17.12.2026–07.01.2027 | **bestätigt als LEAK** (HYPEX), Epic noch nicht | gamsgo, esportnow |
| 33 | Shop 06.12.: Drake, hololive, Scout Elf | **nicht eingetreten** (Stand API 00:00 UTC, siehe K01) | shop_neu.json |
| 34 | Drake-Jam-Tracks | bereits im Shop vom **05.12.** (21:00 UTC), outDate 26.12. Für 3 Tracks plus 1 Paket lagen sie also schon vor der Downtime vor | shop_de.json, shop_neu.json |
| 35 | Beebom: 13.000–28.500 Token-Besitzer (26.11.) | **nicht auffindbar** (gezielte Suche); Quelle schwach | – |
| 36 | v43.00-Downtime 01.11., 06:00–09:00 MEZ | **neu belegt**. Agent 6 setzte den Season-Start auf 09:00 ET (= 15:00 MEZ), also 6 h zu spät; Wirkung +0,7 % | status.epicgames.com |
| 37 | Patch-Downtimes 2026 (v42.30, v42.40, v43.10, v43.11): jeweils 4 AM ET, geplant 90 min | **neu belegt**. Agent 4 schätzte für v44.10 "2–4 h"; realistischer sind ca. 10:00–12:00 MEZ | ebd. |
| 38 | Shop-Reset 00:00 UTC = 01:00 MEZ | **bestätigt** (fortnite-api: Shop-Datum 2026-12-06T00:00:00Z) | shop_neu.json |
| 39 | Lotto-Vergleichswerte (Agent 7) | **bestätigt** (Kombinatorik: C(49,6) = 13.983.816; GK1 1:139.838.160 usw.) | eigene Rechnung |
| 40 | Epics Scam-Warnung "every player has equal opportunity" | **bestätigt (PRESSE)** | beebom.com/fortnite-responds-to-pirate-shop-token-scams |

---

## 2. Unabhängige Nachrechnung

### 2.1 Wahrscheinlichkeiten (exakt: 1 − (1 − p)^N)

| N Kisten | 1:137.500 | 1:13.750 |
|---|---|---|
| 100 | 0,073 % | 0,725 % |
| 500 | 0,363 % | 3,571 % |
| 1.000 | 0,725 % | 7,015 % |
| 5.000 | 3,571 % | 30,49 % |
| 10.000 | 7,015 % | 51,68 % |
| 50.000 | 30,49 % | 97,37 % |
| 100.000 | 51,68 % | 99,93 % |
| 197.000 | 76,13 % | ≈100 % |
| 500.000 | 97,37 % | ≈100 % |

- **Erwartungswert 1/p:**
  - 1:137.500: 137.500 Kisten
  - 1:13.750: 13.750 Kisten
- **Median (exakt, entspricht ln2/p):**
  - 1:137.500: **95.308** Kisten
  - 1:13.750: **9.531** Kisten
- **Benötigte Kisten für 10 / 90 / 99 % Fundchance:**
  - 1:137.500: 14.488 / 316.605 / 633.209
  - 1:13.750: 1.449 / 31.660 / 63.319
- Alles **identisch mit Agent 7** und mit `konsolidiert.json` (median_basis 95.308, median_10x 9.531).

### 2.2 Typical Gamer

- **197.180 Kisten:** P(≥1) = **76,17 %**, P(kein Fund) = 23,83 %, λ = 1,434.
- **196.880 Kisten:** 76,11 %.
- Hätte er 4 × 197.180 Kisten geöffnet, läge P(kein Fund) bei 0,32 %. Bei einer Quote von 1:700.000 läge P(≥1) bei 24,55 %.
- **Likelihood-Verhältnis** 1:137.500 gegen 1:700.000: 1,608.
- **Exaktes 95-%-KI** für die Quote: 1:53.452 bis 1:7.788.194.
- **Fazit:** Agent 6 und Agent 7 liegen richtig, `konsolidiert.json` (typical_gamer_p 0,7617) ebenfalls.
- **Einschränkung:** Das Perzentil gilt nur, wenn der Zähler die Kisten des ganzen Squads zählt. Ob das so ist, ist nicht belegt; Agent 7 weist zu Recht darauf hin.

### 2.3 Nutzerrechnung (1:13.750, 35 Kisten/10 Min., 4er-Squad, 2 h, 10 Mio.)

| Schritt | Wert |
|---|---|
| Kisten pro Kopf | 35/10 × 120 = **420** |
| Kisten pro Squad | **1.680** |
| P(Squad findet ≥1) exakt | **11,50 %** (jeder 8,7.); linear 12,22 % |
| × 10 Mio. Spieler | **1.150.165** exakt / 1.221.818 linear |
| Gegenprobe: erwartete **Funde** | 10 Mio. × 420 / 13.750 = **305.455**. × 4 Empfänger = 1,22 Mio. (linear). Die Rechnung des Nutzers zählt also **nicht doppelt**, solange die 35 Kisten pro Spieler gelten und jeder Fund an 4 Personen geht |
| Falls "35 Kisten/10 Min." für den **ganzen Squad** gemeint war | ca. **301.000**. Dann wäre die × 4 eine Doppelzählung |

Die Kritik von Agent 6 ist richtig: Die Arithmetik stimmt, die Annahmen (35 pro Kopf als Durchschnitt, nur volle 4er-Squads) sind eine Obergrenze. Aus 35 Kisten pro 10 Min. für alle Spieler folgen etwa 4.900 geöffnete Kisten pro Match mit 100 Spielern. Das ist unrealistisch.

### 2.4 Euro und Vergleiche (`konsolidiert.json`)

| Größe | konsolidiert | nachgerechnet |
|---|---|---|
| niedrig / mittel / hoch, 12.500er-Satz | 4.763 / 6.055 / 6.604 € | 4.763,35 / 6.054,53 / 6.603,83 € |
| dto., 800er-Satz | 7.435 / 9.451 / 10.308 € | 7.435,29 / 9.450,74 / 10.308,16 € |
| Cent pro V-Buck | 1,124 / 0,958 / 0,822 / 0,720 | identisch |
| Stunden Mindestlohn | 436 | 435,6 |
| Arbeitstage zu 8 h | 54 | 54,4 |
| Battle Passes (800 V-Bucks) | 1.051 | 1.051,25 (Preis 800 V-Bucks bestätigt) |
| 12.500er-Pakete | 67,3 | 67,28 |
| V-Bucks pro Stunde | 2.503 | 2.502,98 |
| Euro pro Tag | 432 | 432,47 |
| itemshop.gg-Spanne | 683.300–1.196.300 | identisch (Stand 05.12., 23:45); frisch 679.300–1.182.300 |

**Bewertung:** Die Euro-Umrechnung ist korrekt. Zwei inhaltliche Hinweise:

1. **"Wert mittel" (841.000)** ist ein Tracker-Wert für einen Token, der am 05.12. aktiviert wird, also für die Shops 05.12. bis 18.12. Abweichungen zum Fenster des Nutzers:
   - Der Shop vom **19.12.** (bis 19:25 MEZ) fehlt darin. Agent 2 schätzt ihn auf etwa +45.000 V-Bucks.
   - Der Anteil vom 05.12. (264.300) war für den Nutzer nur von 19:25 bis zur Downtime um 21:37 MEZ voll nutzbar. Danach nur noch das, was auch am 06.12. im Shop blieb.
2. Der Euro-Wert ist ein **Listenpreis-Gegenwert**, keine Ersparnis. Agent 3 trennt das in wert-04 korrekt.

### 2.5 Zeiten (zoneinfo)

| Zeitpunkt | Ergebnis |
|---|---|
| 15.12., 19:00 ET = 15.12., 18:00 GMT−6 | **Mi 16.12., 01:00 MEZ** |
| 05.12., 19:25 MEZ + 336 h | **Sa 19.12., 19:25 MEZ**; 14 Resets, 15 Shop-Tage |
| Hope-Stichtag 20:00 UTC | 21:00 MEZ (Puffer 95 min); 72 h → Di 08.12., 19:25 MEZ |
| Finale 11:20–13:20 ET | 17:20–19:20 MEZ |
| 3x: 04.12., 18–21 ET | 05.12., 00:00–03:00 MEZ |
| 07.11., 21–23 ET | 08.11., 03:00–05:00 MEZ; Session 1 (14 ET) = 07.11., 20:00 MEZ |
| Spätestes Fensterende bei Aktivierung zur Frist | Mi 30.12., 01:00 MEZ (Beebom "31.12." ist um einen Tag zu großzügig, wie Agent 1 schreibt) |
| Lil Uzi / DDLC / Miku | bis 13.12., 00:59 / 10.12., 00:59 / 15.12., 00:59 MEZ |

### 2.6 fndb.gg-Fensterauswertung (eigene Nachzählung mit unabhängigem Parser)

**Methode:**
- Jam-Tracks erkenne ich über die Bild-URL `/tracks/`, nicht über das Label.
- Bundles sind Karten mit "N items" und N ≥ 3.
- Outfits erkenne ich über den Link `/skin/` oder das Label "Outfit".
- Jedes Einzelangebot zählt einmal, zum ersten Preis im Fenster.

| Fenster 21.11.–05.12. (15 Tage) | Original | eigene Zählung | Abweichung |
|---|---|---|---|
| verschiedene Einzelangebote | 1.287 | 1.286 | −0,1 % |
| verschiedene Outfits | 302 | 304 | +0,7 % |
| Wert (ohne Bundles) | 917.300 | 912.300 | −0,5 % |
| Wert ohne Jam-Tracks | 778.800 | 773.000 | −0,7 % |
| Wert nur Outfits | 376.100 | 374.600 | −0,4 % |

**Quantile der 15-Tage-Fenster (P10/P50/P90):**
- Original: Wert 611.650 / 661.650 / 792.670; Outfits 202 / 224 / 271
- eigene Zählung ab 11.09.: 610.710 / 661.950 / 788.020; Outfits 204 / 226 / 272
- **bestätigt**

**Logik von `fndb_archiv_analyse.py`:**
- Die Trennung ist sinnvoll:
  - Bundles mit 3+ Items stehen nicht im Wert. Das ist konsistent mit itemshop.gg, also eine Untergrenze.
  - Jam-Tracks laufen über das Label "Interpret · Jahr".
  - 2er-Sets werden nach Linktyp zugeordnet.
- Die Kartenzahl stimmt an allen 92 Tagen mit der fndb-Kopfzeile "Offers" überein.
- **Schwächen:**
  1. Outfits, die **nur** in Bundles verkauft werden, fehlen. Gleiches gilt für Zusatz-Items, die nur im Bundle stecken.
  2. Das Script hat nur **86 von 92** vorhandenen Tagen ausgewertet (05.–10.09. fehlen). Vermutlich lief es, bevor alle Dateien geladen waren. Mit allen 92 Tagen ergibt sich P50 = 658.300 statt 661.650, also vernachlässigbar.
  3. Der Preis wird pro Angebots-Slug gezählt. Rabattierte Wiederauftritte zählen zum ersten Preis; das ist vertretbar.

### 2.7 Agent 6 (Token-Besitzer-Modell)

**Nachrechnung des Basislaufs:**
- m_squad: normal 2,281, in Boost-Phasen 2,485
- Normalphase: 26,37 Mrd. Kisten, 191.805 Funde, 437.579 Empfänger
- Finale: 1,018 Mrd. Kisten, 74.068 Funde, 184.056 Empfänger
- Nach Sättigung (U = 23 Mio.): 181.519
- Alles deckungsgleich mit dem Bericht.

**Einheiten:** konsistent. N umfasst die gleichzeitigen Spieler inklusive Lobby, c die Kisten pro 10 Minuten Gesamtzeit.

**Doppelzählung:** keine. Kisten werden pro Spieler gezählt, die Squad-Teilung wirkt nur einmal über m_squad. m_squad ist korrekt **nach Spieleranteil** gewichtet: Die Wahrscheinlichkeit, dass der Finder in Modus X spielt, ist proportional zum Spieleranteil von X.

**Squad-Faktor:** Die Formel 1 + (k − 1) · f_bleib ist sachgerecht. Sie hängt an der PRESSE-Regel "ganzes Team bekommt den Token". Eine Epic-Primärquelle gibt es nur indirekt: das Cheating-Statement zu Squad-Fill-Mitspielern.

**P10/P50/P90:**
- Mein eigenes Monte Carlo des Finales mit Agent 6s Verteilungen ergibt 97.467 / 173.762 / 308.588 (Agent 6: 97.000 / 173.000 / 308.000). Die Rechnung ist also intern korrekt.
- Inhaltlich ist die Spanne **eher zu eng.** Die Kistenrate c (normal 2,3–7, Finale 4,8–14 pro 10 Min.) ist reine Annahme ohne Datengrundlage; c_normal korreliert mit dem Gesamtergebnis zu 0,77. Die echte Unsicherheit für "gesamt" dürfte eher einen Faktor 5 bis 10 umfassen als den Faktor 3,2 zwischen P10 und P90.
- Ich empfehle, die Zahlen nur als **"Größenordnung einige 100.000 (SCHÄTZUNG)"** zu kommunizieren.

**Kleinere Punkte:**
- Der Season-Start lag laut Statusseite bei ca. 09:13 MEZ am 01.11., nicht bei 09:00 ET. Die Normalphase verlängert sich dadurch um 347 min (+0,7 %).
- Die Herleitung "35 stammt aus Rechnern mit 35 Kisten pro Match" stützt sich auf spritechecklist.org, also eine SEO-Seite. Das ist Spekulation.

---

## 3. Widersprüche zwischen den Agents

| Thema | Agent A | Agent B | Prüfergebnis |
|---|---|---|---|
| Treasure Hours 07.11. | Agent 1: 1,5x glaubwürdiger, 2x ohne Epic-Beleg | Agent 7: 2x OFFIZIELL (@FortniteStatus) | Laut PRESSE: Session 1 1,5x, Session 2 (03–05 MEZ) 2x. Ein FortniteStatus-Post ist nicht auffindbar → **PRESSE**, nicht OFFIZIELL. Agent 6 modelliert das richtig als Unsicherheit |
| Ist 1:137.500 offiziell? | Agent 1/6/7: OFFIZIELL (Epic-Hilfe) | Agent 5 §5: "Epic hat nie Quoten veröffentlicht" (gameboost), alles LEAK | **Agent 5 irrt.** Der Epic-Hilfeartikel a14361627 existiert |
| 10x am 05.12. | Agent 1/6: PRESSE | Agent 7: OFFIZIELL | **PRESSE** (einige Quellen: "Leakers revealed") |
| Start der finalen Treasure Hours | Agent 1: 17:00 oder 17:20 | Agent 5/6/7: 17:20 | 17:20 MEZ (11:20 ET), mehrfach belegt |
| DDLC-Ende | Agent 4: 04.12. oder 09.12. (Leak) | – | API: **09.12., 23:59 UTC** |
| itemshop.gg-Werte | Agent 2/3: 831.000 / 939.000 / 255.000 | zentral.py: 841.000 / 933.000 | Rohdaten: **841.000 / 933.000 → jetzt 945.000 / 264.300** |
| pirateshoptoken.org | Agent 2: TRACKER, "gleich glaubwürdig" wie itemshop.gg | Agent 1/8: unzuverlässige SEO-Seite, nicht verwendet | Als schwach behandeln. Die Werte vom 05.12. (297.900) sind nicht gegengeprüft |
| Fund Typical Gamer | Agent 6: 02./03.12. | Agent 7: 02.12. | **02.12.** |
| Nutzbarkeit Shop 05.12. | Agent 2: 5,6 h | Agent 4: ca. 2 h bis zur Downtime | **ca. 2 h 12 min** (19:25–21:37) |
| Downtime v44.10 | Agent 4: 2–4 h, ca. 10–14 Uhr | Statusseite-Muster 2026 | geplant 90 min ab 10:00 MEZ, real ca. 1,5–2 h |
| Token-Besitzer | Agent 7: Beebom 13.000–28.500 als Bezug | Agent 6: ca. 0,7 Mio. | Beebom nicht auffindbar und mit der offiziellen Quote kaum vereinbar. Agent 6 ist methodisch belastbarer, aber annahmegetrieben |

---

## 4. Quellenqualität und zu starke Labels

**Zu starke Labels (OFFIZIELL nur bei Epic-Primärquelle):**
- **Agent 7:**
  - 10x (Finale): → PRESSE
  - 2x (07.11.): "OFFIZIELL @FortniteStatus" → PRESSE
  - 3x (04.12.): "OFFIZIELL (über Fan-Account)" → PRESSE/LEAK
  - "100 Mio. unique players": "OFFIZIELL (über Fan-Account)" → PRESSE/LEAK
- **Agent 8:** "OFFIZIELL = auch wenn nur über Presse zitiert". Diese Definition ist weicher als im Projekt vorgesehen. Betroffen sind "mehr als 18 Mio." (Billboard zitiert Epic, vertretbar) und Angry Birds (Rovio, Partner).
- **Agent 4:** Scout Elf als "OFFIZIELL (Partner Lumistella)". Für das **Datum** gibt es keinen Beleg, der Sidekick fehlt im Shop vom 05.12. und 06.12.
- **Agent 5:** "Ausfall laut Epic-Statusseite" wurde nur über nacionale.com bzw. SSBCrack zitiert. Jetzt ist er direkt bestätigt (OFFIZIELL).

**SEO-/KI-Spam oder Interessenkonflikt als Beleg verwendet.** Agent 1 hat diese Seiten selbst ausgeschlossen:
- **pirateshoptoken.org**: Agent 2 (Tageswerte 5.12., 21.11., 26.11.; 385 Offers; 130 Jam-Tracks), Agent 3 (shop-08)
- **ofzenandcomputing.com, rosenberryrooms.com**: Agent 3 (tok-01, shop-01, fun-02), Agent 4 (SpongeBob-Sidekick zu Winterfest 2025)
- **beatcopgame.com**: Agent 3 (shop-03, "Beebom/BeatCop")
- **two-minute-drill.com, fortnitetokencup.wiki, piratetokentracker.com**: Agent 6/7 (1:700.000, Squad-Zähler 122.950, Besitzerzahl)
- **spritechecklist.org, gamertagmythras.com, accountshark.net** (Händler): Agent 6 (Herkunft der "35"), Agent 8 (Sidekick-Regel)
- **beinsure.com** (Versicherungsseite): Agent 7 für den Ausfall. Ist jetzt durch die Statusseite ersetzbar.
- **Wikipedia-Artikel "Pirate Shop Token"** (Agent 5): Existenz und Inhalt nicht geprüft
- Aggregatoren wie nacionale.com, sureno.ai, suaralandak, archyde: Agent 4/5. Die Kernaussagen sind jetzt teils primär bestätigt (Downtime, Ausfall).

**Empfehlung für die Seite:**
- Wo eine Zahl nur auf diesen Seiten beruht, als "schwach belegt" kennzeichnen oder weglassen. Betroffen: pirateshoptoken.org-Tageswerte, 1:700.000-Herkunft, Squad-Zähler, Beebom-Besitzerzahl.

---

## 5. Nicht prüfbar (Stand 06.12., 01:10 MEZ)

**Spielerzahlen und Quoten:**
- Epic "mehr als 18 Mio." und Fortnite.GG 19.436.387 (05.12.); HYPEX "16 Mio.+". Keine Treffer im Suchindex, fortnite.gg liefert 403.
- 3x-Boost am 04.12.; "100 Mio. Season-Spieler"
- Fortnite.GG 11,62 Mio. (Big Bang): nicht selbst geprüft

**Shop und Termine:**
- Direwolf Pup und Game of Thrones am 08.12. (LEAK); Angry Birds im Shop am 16.12. (LEAK)
- Scout-Elf-Preis; Drake-Outfit-Preise

**Preise:**
- Euro-Preise für 2.400, 4.500 und 12.500 V-Bucks (nur 800 = 8,99 € bestätigt)

**Token-Regeln** (Epic-Primärtext nicht verfügbar, nur im Spiel prüfbar):
- Fensterende genau 19.12., 19:25 MEZ: den Countdown im Spiel prüfen
- Sidekick-Regel (1 Sidekick pro Aktivierung oder 1 je Sidekick)
- Squad-Teilung

**Annahmen ohne Daten:**
- Kistenrate der Gesamtbevölkerung (Haupttreiber bei Agent 6); Zählweise des Typical-Gamer-Zählers (Spieler oder Squad)

**Erst ab 06.12. nach der Downtime prüfbar:**
- ob die Hope-Outfits tatsächlich gutgeschrieben werden
- ob Epic den Shop vom 06.12. noch ändert

---

## 6. Konkrete Hinweise für die Zusammenführung (zentral.py / Seite)

1. **Tagesplan 06.12.:** Drake-Outfits, hololive und Scout Elf als "nicht im Shop (Stand 01:06)" markieren und nach der Downtime erneut prüfen.
   - Im Shop sind u. a. **LISA** (1.500, bis 09.12.), Ventura/Venturion, Snowstrike (2.300, bis 08.12.) und Infinity.
   - Sidekicks: Cuddle Team Jr., Lil' Dill, Miso, The Best Cat (bis 14.12.); BDX Droid, Beebo, Bobomi, Mothman Jr., Teacup Chi-Pup (bis 07.12.); PAC-MAN (nur 06.12.).
2. **DDLC** bis 10.12., 00:59 MEZ; **Miku** bis 15.12., 00:59 MEZ; **Lil Uzi** bis 13.12., 00:59 MEZ (im Shop-Tag 12.12. noch drin).
3. `ISG["bester_tag_15_12"]` von 933.000 auf 945.000 aktualisieren und als "schwankende Prognose" kennzeichnen. Die Spanne für die nächsten 13 Tage beträgt jetzt 415k–918k.
4. Labels für 10x, 2x, 3x und 100 Mio.: PRESSE. Den Ausfall 17:27–17:38: OFFIZIELL (Statusseite).
5. Token-Besitzer nur als grobe SCHÄTZUNG zeigen ("einige 100.000"). Die Beebom-Zahl nicht als Beleg verwenden.
6. Patch-Downtime 17.12. (v44.10) mit "ca. 10:00–12:00 MEZ (Muster 2026)" angeben statt "10–14 Uhr".
