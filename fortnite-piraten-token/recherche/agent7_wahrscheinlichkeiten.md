# Agent 7 – Wahrscheinlichkeiten: Piraten-Token („Pirate Shop Access“)

**Stand:** 6.12.2026, ca. 00:35 Uhr MEZ · **Mini-Season:** „Treasure Hunters“ (1.11.–5.12.2026)
**Rechnungen:** `fortnite-piraten-token/rechnungen/agent7_wahrscheinlichkeiten.py` → `rechnungen/agent7_ergebnisse.json`
**Fakten/Tabellen/Kurven:** `fortnite-piraten-token/recherche/agent7_fakten.json`

**Labels:** OFFIZIELL (Epic) · TRACKER · LEAK · PRESSE · SCHÄTZUNG (eigene Rechnung)

> **Hinweis zur Quellenlage:** Webseiten ließen sich in dieser Umgebung nicht direkt abrufen (WebFetch: DNS-Sperre für alle Hosts, auch epicgames.com, esports.gg, gamerant.com, lotto.de). Alle Quellen wurden über Suchmaschinen-Auszüge (WebSearch) ausgewertet. Danach war das gemeinsame Suchkontingent aller Agenten aufgebraucht. Einige Detailfragen (Faktor am 14.11., weitere Streamer) ließen sich deshalb nicht mehr nachprüfen. Sie sind unten als offen markiert.

---

## 0. Kurzfazit

| Punkt | Ergebnis |
|---|---|
| Offizielle Basisquote | **1:137.500 pro Kiste** (OFFIZIELL, Epic-Help-Artikel + @FortniteStatus, 7.11.2026) |
| 1:700.000 | **Community-Zahl ohne Beleg** (LEAK). Sie stammt aus der Zeit vor Epics Veröffentlichung und ist durch Epics Angabe überholt. |
| Boost-Werte | Die Werte 1,5x → 1:91.667, 2x → 1:68.750 und 10x → 1:13.750 sind **korrekt**. Zusätzlich gab es einen **3x-Bonus** (1:45.833) am 4.12., 18–21 Uhr ET (= **5.12., 00:00–03:00 MEZ**). |
| Quote des Nutzers 1:13.750 | Das ist **genau der 10x-Wert** der finalen Treasure Hours: 5.12., 11:20–13:20 Uhr ET = **17:20–19:20 MEZ** (OFFIZIELL). |
| Typical Gamer | 196.880 Kisten (Presse) bzw. 197.180 (sein On-Screen-Tracker). Fund am **2.12.** durch Teamkollege **LEGIQN** im 4er-Squad, an einem Tag ohne Boost. Bei 1:137.500 hätten **76,2 %** aller Jäger bis dahin schon gefunden. Er hatte also **leichtes Pech**: Nur 23,8 % brauchen so lange oder länger. |
| Seltenheit des Nutzers | Bezogen auf 100 Mio. Season-Spieler (Epic): **1 von 2.000** (bei 50.000 Besitzern) bis **1 von 100** (bei 1 Mio. Besitzern). Ex ante im 10x-Fenster mit 100 eigenen Kisten: solo **1 von 138**, im 4er-Squad **1 von 35**. |

---

## 1. Welche Quote galt wann? (Quellenprüfung)

### 1.1 Zeitleiste der Drop-Chancen

| Zeitraum (ET → MEZ) | Faktor | Quote pro Kiste | Label | Vertrauen | Quellen |
|---|---|---|---|---|---|
| Ganze Season außerhalb der Treasure Hours (1.11.–5.12.) | 1x | **1:137.500** (0,000727 %) | OFFIZIELL | hoch | [Epic Help](https://www.epicgames.com/help/c-34254770/c-33726977/what-are-the-drop-rates-of-treasure-in-chests-in-fortnite-battle-royale-s-pirate-treasure-event-a14361627), [@FortniteStatus](https://x.com/FortniteStatus/status/2119202610322227327), [Forbes 8.11.](https://www.forbes.com/sites/paultassi/2026/11/08/fortnite-reveals-pirate-shop-token-drop-rates-and-they-are-bad/), [VGC](https://www.videogameschronicle.com/news/fortnite-officially-confirms-pirate-shop-access-token-drop-rate-as-players-hunt-for-item-which-makes-entire-shop-free/), [play3.de](https://www.play3.de/2026/11/08/fortnite-piraten-token-kaum-zu-bekommen-jetzt-ist-die-genaue-chance-bekannt/) |
| Standard-Treasure-Hours (laut Epic-Help-Artikel) | 1,5x | **1:91.667** | OFFIZIELL | hoch | [Epic Help](https://www.epicgames.com/help/c-34254770/c-33726977/what-are-the-drop-rates-of-treasure-in-chests-in-fortnite-battle-royale-s-pirate-treasure-event-a14361627), [Destructoid](https://www.destructoid.com/what-are-the-odds-of-getting-the-pirate-shop-access-token-in-fortnite-treasure-hunters/), [Beebom-Tracker](https://beebom.com/fortnite-treasure-hour-event-guide/) |
| Sa 7.11., 21–23 Uhr ET (= So 8.11., 03–05 MEZ) | 2x | **1:68.750** | OFFIZIELL | hoch | [@FortniteStatus](https://x.com/FortniteStatus/status/2119202610322227327) („…Pirate Shop Access will be boosted to 2.0x“), [Destructoid](https://www.destructoid.com/what-are-the-odds-of-getting-the-pirate-shop-access-token-in-fortnite-treasure-hunters/) |
| Sa 14.11. | vermutl. 1,5x | 1:91.667 | – | **nicht verifiziert** | – |
| Sa 21.11., 2. Session (18–20 Uhr PT) | 2x | 1:68.750 | PRESSE | mittel | [VICE](https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-treasure-hours-november-21/) |
| Sa 28.11., beide Sessions (Start der Golden Week) | 1,5x | 1:91.667 | PRESSE | mittel | [limapagi.id](https://www.limapagi.id/en/fortnite-treasure-hours-november-28), [VICE Golden Week](https://www.vice.com/en/article/fortnite-golden-week-gold-skins-pirate-token-drop-rates/) |
| **Fr 4.12., 18–21 Uhr ET (= Sa 5.12., 00:00–03:00 MEZ)**, Bonus zur Feier von 100 Mio. Spielern | **3x** | **1:45.833** | OFFIZIELL (über Fan-Account/Presse) | mittel | [@FNBRunderground](https://x.com/FNBRunderground/status/2128916169432134045), [VICE](https://www.vice.com/en/article/fortnite-treasure-hours-december-4-pirate-token/), [esports.gg](https://esports.gg/guides/fortnite/fortnite-surprise-treasure-hours-today/) |
| **Sa 5.12., 11:20–13:20 Uhr ET (16:20–18:20 UTC = 17:20–19:20 MEZ)**, finale Treasure Hours | **10x** | **1:13.750** (0,00727 %) | OFFIZIELL | hoch | [VICE](https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-final-treasure-hours/), [VICE Startzeit](https://www.vice.com/en/article/fortnite-final-treasure-hours-start-time-december-5/), [@FN_Assist](https://x.com/FN_Assist/status/2129249862826782803), [Sportskeeda](https://www.sportskeeda.com/fortnite/fortnite-final-treasure-hours-start-time-schedule-10x-drop-rates), [games.gg](https://games.gg/fortnite/guides/when-is-the-treasure-hour-in-fortnite-schedule-and-bonuses/), [timesaver.gg](https://timesaver.gg/blog/fortnite-pirate-shop), [games.gg DE](https://games.gg/de/news/fortnite-zehnfache-dropchance-f%C3%BCr-pirate-shop-token-am-5-dezember) |
| Community-Zahl (nie gültig) | – | 1:700.000 | LEAK | niedrig | [two-minute-drill Wiki](https://two-minute-drill.com/wiki/fortnite/token-chance), [TweakTown](https://www.tweaktown.com/news/114514/fortnites-pirate-shop-token-is-so-rare-that-accounts-with-one-are-reportedly-selling-on-ebay-for-10-000/index.html), [@yoxics](https://x.com/yoxics/status/2117687191862423749); Gegendarstellung: [FRVR](https://frvr.com/blog/news/fortnite/fortnite-pirate-shop-token-drop-rate/) |

**Weitere Befunde**
- **Primärquelle zur Basisquote:** Den Epic-Help-Artikel „What are the drop rates of treasure in chests…“ zitieren mehrere Medien. Laut den Auszügen nennt er 1:137.500 für eine Kiste im normalen Match und „Pirate Shop Access: 1.5x during Treasure Hours“, mit dem Zusatz, dass künftige Treasure Hours höhere Werte haben können. Das Statuskonto @FortniteStatus schrieb am 7.11.2026: „Treasure drop rates from chests are constant since season launch and don't vary throughout the day, except during Treasure Hours.“ (OFFIZIELL)
- **Sprite Checklist und GameBoost** ([1](https://spritechecklist.org/pirate-shop-token/), [2](https://gameboost.com/blog/fortnite-pirate-token)) bezeichnen 1:137.500 zu Recht als Epic-Angabe.
- **Herkunft von 1:700.000:** Die Zahl kursierte vor dem 7.11. als angebliche Datamine- bzw. Community-Schätzung, unter anderem in einem viralen „Clix hat den Token“-Post, den eine Community Note als Fake-Clip markiert hat. FRVR schreibt, solche Quoten seien aus den Spieldateien gar nicht ableitbar. TweakTown nennt dazu eine Dataminer-Schätzung von ~1:2.000, die ebenfalls widerlegt ist. Gegenüber Epics Angabe wäre der Token bei 1:700.000 **5,09-mal seltener**. Reddit-Threads dazu tauchten in der Suche nicht auf.
- **Golden Week** (28.11.–5.12.): Sie verdoppelte nur die Chance auf Gold-Outfits. Einen eigenen Token-Boost über die ganze Woche nennt Epic nicht (PRESSE, [VICE](https://www.vice.com/en/article/fortnite-golden-week-gold-skins-pirate-token-drop-rates/)).
- **Störung am 5.12.:** Kurz nach Beginn der finalen Treasure Hours fielen Login und Matchmaking etwa 11 Minuten aus (PRESSE, [Beinsure](https://beinsure.com/news/fortnite-server-outage-raises-concerns-over-gaming-infrastructure-capacity)). Effektiv blieben vom 10x-Fenster also rund 109 Minuten.

### 1.2 Was bedeutet das für den Fund des Nutzers?
- 1:13.750 ist **genau 1:137.500 ÷ 10**, also der Wert der finalen Treasure Hours. Die Annahme ist damit bestätigt (OFFIZIELL).
- **Achtung beim Datum:** „Am 5.12. gefunden“ deckt in MEZ **drei verschiedene Quoten** ab:
  - **00:00–03:00 MEZ:** 3x-Bonusfenster, 1:45.833
  - **17:20–19:20 MEZ:** 10x-Finale, 1:13.750
  - **übrige Zeit:** Basisquote 1:137.500
  Eine genaue Uhrzeit (Screenshot oder Clip mit Zeitstempel) würde die Frage klären.

---

## 2. Kernwerte je Quote (SCHÄTZUNG, exakte Rechnung)

Modell: Jede Kiste ist ein unabhängiger Versuch mit Trefferchance p. Für mindestens einen Fund in N Kisten gilt P = 1 − (1 − p)^N. Ein Boost-Faktor k multipliziert die Chance: p = k / 137.500.

### 2.1 Erwartung, Median und benötigte Kisten

| Quote | p pro Kiste | Ø Kisten bis Fund (1/p) | Median (exakt; ≈ ln2/p) | N für 10 % | N für 50 % | N für 90 % | N für 99 % |
|---|---|---|---|---|---|---|---|
| 1:700.000 (LEAK) | 0,000143 % | 700.000 | 485.203 | 73.753 | 485.203 | 1.611.809 | 3.223.617 |
| **1:137.500 (Basis)** | 0,000727 % | 137.500 | **95.308** | 14.488 | 95.308 | 316.605 | 633.209 |
| 1:91.667 (1,5x) | 0,001091 % | 91.667 | 63.539 | 9.658 | 63.539 | 211.070 | 422.139 |
| 1:68.750 (2x) | 0,001455 % | 68.750 | 47.654 | 7.244 | 47.654 | 158.302 | 316.604 |
| 1:45.833 (3x, 4./5.12.) | 0,002182 % | 45.833 | 31.769 | 4.829 | 31.769 | 105.534 | 211.068 |
| **1:13.750 (10x, Finale)** | 0,007273 % | 13.750 | **9.531** | 1.449 | 9.531 | 31.660 | 63.319 |

Merksatz: Wer genau „1/p“ Kisten öffnet, hat erst eine Fundchance von **63,2 %**. Für 99 % braucht man etwa die 4,6-fache Menge.

### 2.2 P(mindestens ein Token) nach N Kisten

| N | 1:700.000 | **1:137.500** | 1:91.667 (1,5x) | 1:68.750 (2x) | 1:45.833 (3x) | **1:13.750 (10x)** |
|---|---|---|---|---|---|---|
| 100 | 0,014 % | 0,073 % | 0,11 % | 0,15 % | 0,22 % | 0,72 % |
| 500 | 0,071 % | 0,36 % | 0,54 % | 0,72 % | 1,08 % | 3,57 % |
| 1.000 | 0,14 % | 0,72 % | 1,08 % | 1,44 % | 2,16 % | 7,01 % |
| 5.000 | 0,71 % | 3,57 % | 5,31 % | 7,01 % | 10,34 % | 30,49 % |
| 10.000 | 1,42 % | 7,01 % | 10,34 % | 13,54 % | 19,60 % | 51,68 % |
| 50.000 | 6,89 % | 30,49 % | 42,04 % | 51,68 % | 66,41 % | 97,37 % |
| 100.000 | 13,31 % | 51,68 % | 66,41 % | 76,65 % | 88,72 % | 99,93 % |
| 197.000 | 24,53 % | 76,13 % | 88,34 % | 94,30 % | 98,64 % | >99,99 % |
| 500.000 | 51,05 % | 97,37 % | 99,57 % | 99,93 % | ≈100 % | ≈100 % |

### 2.3 Kurvendaten für ein Diagramm
- In `agent7_fakten.json` → `kurven` (identisch in `agent7_ergebnisse.json` → `kurven`).
- 60 logarithmisch verteilte N-Werte von 10 bis 5.000.000 und je eine Serie pro Quote. Pro Serie gibt es `p` (Liste) und `punkte` ([N, P]).
- Empfohlene Markierungen: N = 137.500 (1/p Basis) und N = 197.180 (Typical Gamer).
- Achsen: x logarithmisch („Geöffnete Kisten“), y linear von 0 bis 1.

---

## 3. Squad-Effekt (SCHÄTZUNG auf Basis einer PRESSE-Regel)

**Regel (PRESSE, Vertrauen mittel):** Zieht ein Squad-Mitglied den Token, erhalten ihn alle Mitglieder, die im selben Match sind.
- Belegt am Fall Typical Gamer: LEGIQN zog den Token, TG bekam ihn mit ([esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/), [Beebom](https://beebom.com/typical-gamer-gets-fortnite-pirate-token-after-200k-chests/)).
- Gegenbeispiel 8.11.: Er hatte das Match verlassen und ging deshalb leer aus ([Dexerto](https://www.dexerto.com/fortnite/youtuber-typical-gamer-misses-ultra-rare-fortnite-reward-by-quitting-match-as-a-joke-in-80-hour-grind-3426257/)).
- Eine Epic-Primärquelle zur Squad-Regel wurde nicht gefunden.

**Folge:** Jede Kiste, die ein Mitglied öffnet, ist für alle Mitglieder ein Los.

- **(a) Der Squad öffnet zusammen N Kisten.** Jeder Spieler hat dann die Chance P(N). Solo mit demselben eigenen Aufwand (N/k Kisten) wäre es nur P(N/k). Bei kleinen Wahrscheinlichkeiten bedeutet das fast den Faktor k.

  | Squad gesamt N (Basis 1:137.500) | Chance pro Spieler im Squad | Solo mit N/2 | Solo mit N/3 | Solo mit N/4 | Vorteil im 4er-Squad |
  |---|---|---|---|---|---|
  | 1.000 | 0,72 % | 0,36 % | 0,24 % | 0,18 % | ×3,99 |
  | 10.000 | 7,01 % | 3,57 % | 2,40 % | 1,80 % | ×3,89 |
  | 50.000 | 30,49 % | 16,62 % | 11,42 % | 8,69 % | ×3,51 |
  | 100.000 | 51,68 % | 30,49 % | 21,53 % | 16,62 % | ×3,11 |
  | 197.000 | 76,13 % | 51,15 % | 37,97 % | 30,11 % | ×2,53 |

- **(b) Jedes Mitglied öffnet n Kisten** (Squad gesamt k·n):

  | n pro Kopf | Basis solo | Basis 2er | Basis 3er | Basis 4er | **10x solo** | **10x 2er** | **10x 3er** | **10x 4er** |
  |---|---|---|---|---|---|---|---|---|
  | 50 | 0,036 % | 0,073 % | 0,11 % | 0,15 % | 0,36 % | 0,72 % | 1,08 % | 1,44 % |
  | 100 | 0,073 % | 0,15 % | 0,22 % | 0,29 % | 0,72 % | 1,44 % | 2,16 % | 2,87 % |
  | 200 | 0,15 % | 0,29 % | 0,44 % | 0,58 % | 1,44 % | 2,87 % | 4,27 % | 5,65 % |
  | 500 | 0,36 % | 0,72 % | 1,08 % | 1,44 % | 3,57 % | 7,01 % | 10,34 % | 13,54 % |
  | 1.000 | 0,72 % | 1,44 % | 2,16 % | 2,87 % | 7,01 % | 13,54 % | 19,60 % | 25,24 % |
  | 5.000 | 3,57 % | 7,01 % | 10,34 % | 13,54 % | 30,49 % | 51,68 % | 66,41 % | 76,65 % |
  | 10.000 | 7,01 % | 13,54 % | 19,60 % | 25,24 % | 51,68 % | 76,65 % | 88,72 % | 94,55 % |

Weitere Kombinationen (alle Quoten, n bis 50.000) stehen in `tabellen.squad_jeder_n` und `tabellen.squad_gemeinsam_N`.

---

## 4. Typical Gamer

### 4.1 Fakten

| Fakt | Wert | Label | Vertrauen | Quellen |
|---|---|---|---|---|
| Geöffnete Kisten bis zum Fund | **196.880** (die meisten Medien) bzw. **197.180** (laut esports.gg auf seinem On-Screen-Tracker) | PRESSE | mittel | [Beebom](https://beebom.com/typical-gamer-gets-fortnite-pirate-token-after-200k-chests/), [esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/), [Wisevoter](https://wisevoter.com/world/2026/12/03/fortnite-pirate-token-found-after-196880-chests), [X-Trend](https://x.com/i/trending/2128249294750892124) |
| Funddatum | **Mi, 2.12.2026**, kein Treasure-Hours-Tag, also Basisquote 1:137.500 für die Fund-Kiste | PRESSE | hoch | [Primetimer](https://www.primetimer.com/features/did-typical-gamer-get-fortnite-s-ultra-rare-pirate-shop-token-the-odds-behind-the-8-700-in-game-prize-explained), [esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/) |
| Wer hat gezogen? | Teamkollege **LEGIQN** (mit Sprite „Sir Oscar the Second“). Laut esports.gg feierten **alle vier** im Squad. TG erhielt den Token über die Squad-Teilung. | PRESSE | hoch | [esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/), [YouTube Short](https://www.youtube.com/shorts/RfntxWpib2A) |
| Grind-Zeitraum | ca. 1.11.–2.12.: ~65.000 Kisten nach ~80 h (8.11.), >97.000 ohne Fund (Mitte Nov.), Fund bei ~197.000 | PRESSE | mittel | [Dexerto](https://www.dexerto.com/fortnite/youtuber-typical-gamer-misses-ultra-rare-fortnite-reward-by-quitting-match-as-a-joke-in-80-hour-grind-3426257/), [VICE](https://www.vice.com/en/article/fortnite-pirate-token-drop-rates/) |
| Verpasste Squad-Funde | 8.11. (Match verlassen, das Team fand den Token), außerdem 19.11. und 29.11. („@Xen Quinn found the Pirate Token without me“) | PRESSE | mittel | [esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/), [TikTok](https://www.tiktok.com/@typicalgamer/video/7709763441891740946) |
| Boosts während des Grinds | nur die Samstags-Treasure-Hours (7./14./21./28.11., 1,5–2x); die 3x- und 10x-Fenster lagen **nach** seinem Fund | OFFIZIELL/PRESSE | hoch | siehe Abschnitt 1 |
| Versprechen | 1 Mio. V-Bucks für einen Zuschauer | PRESSE | mittel | [esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/) |

**Offener Punkt:** Ob der Zähler nur **seine eigenen** Kisten oder die **des Squads** zählt, ist nicht belegt.
- ~65.000 Kisten in ~80 h ergeben rund **800 Kisten pro Stunde**. Für eine Einzelperson in normalen BR-Matches ist das sehr viel.
- Das spricht eher für einen Squad-Zähler oder für extremes Quick-Loot-and-Requeue.

### 4.2 Wahrscheinlichkeiten bei 197.180 Kisten (SCHÄTZUNG)

„Perzentil“ heißt hier: Welcher Anteil aller Jäger mit derselben Quote hätte nach 197.180 Kisten schon gefunden? Das entspricht P(so früh oder früher).

| Quote | P(≥1 Fund) = Perzentil | P(kein Fund) | Erwartete Funde λ | Bewertung |
|---|---|---|---|---|
| 1:700.000 (LEAK) | 24,5 % | 75,5 % | 0,28 | Glück (nur jeder Vierte wäre so früh) |
| **1:137.500 (Epic)** | **76,2 %** | **23,8 %** | **1,43** | **leichtes Pech** (im unglücklicheren Viertel, aber nicht extrem) |
| 1:91.667 (falls alles 1,5x) | 88,4 % | 11,6 % | 2,15 | Pech |
| 1:68.750 (falls alles 2x) | 94,3 % | 5,7 % | 2,87 | deutliches Pech |
| 1:13.750 (falls alles 10x) | ≈100 % | 0,00006 % | 14,3 | praktisch unmöglich spät |

Mit 196.880 Kisten liegt die Chance bei 76,1 % (Basis), also praktisch gleich.

**Realistischer Boost-Mix** (Annahme: 5–30 % seiner Kisten in Treasure Hours mit 1,5–2x):
- Effektive Quote: 1:134.000 bis 1:106.000
- P(≥1 Fund in 197.180) = **77–85 %**

Er bleibt damit im Bereich „leichtes Pech“.

**Poisson-Verteilung der Trefferzahl bei λ = 1,434 (Basis):**

| Funde | 0 | 1 | 2 | 3 | 4 | 5 | ≥6 |
|---|---|---|---|---|---|---|---|
| Wahrscheinlichkeit | 23,8 % | 34,2 % | 24,5 % | 11,7 % | 4,2 % | 1,2 % | 0,4 % |

Die Verteilungen für alle Quoten stehen in `tabellen.typical_gamer.pro_quote`.

**Zwischenstände unter der Basisquote:**
- P(kein Fund in 65.000 Kisten) = 62,3 %
- P(kein Fund in 97.000 Kisten) = 49,4 %

Beides ist völlig unauffällig.

**Falls der Zähler persönlich war und der Squad insgesamt mehr geöffnet hat:**

| Squad gesamt | P(≥1) Basis | P(kein Fund) |
|---|---|---|
| 1 × 197.180 | 76,2 % | 23,8 % |
| 2 × 197.180 | 94,3 % | 5,7 % |
| 3 × 197.180 | 98,6 % | 1,4 % |
| 4 × 197.180 | 99,7 % | 0,3 % |

In diesem Fall wäre er deutlich unglücklicher gewesen. Allerdings fand seine Gruppe mehrere Token, während er nicht im Match war (8.11., 29.11.). Das passt zu einer hohen Gesamtzahl an Gruppen-Kisten und zu einer Quote in der Größenordnung von 1:137.500.

### 4.3 Was sagt sein Ergebnis über die wahre Quote? (SCHÄTZUNG)
- **Likelihood-Verhältnis** für „erster Fund bei Kiste 197.180“: 1:137.500 gegenüber 1:700.000 = **1,61**. Das ist ein schwacher Beleg für Epics Zahl.
- **ML-Schätzer** aus dieser einen Beobachtung: 1:197.180. Das exakte 95-%-Konfidenzintervall reicht von **1:53.453 bis 1:7.788.194**.
- Ein einzelner Streamer-Fund kann die Quote also **nicht** sicher bestimmen. Epics veröffentlichte Zahl bleibt maßgeblich.

### 4.4 Weitere Streamer-Grinds

| Streamer/Fall | Kisten | Ergebnis | P(≥1) bei Basis | Label/Vertrauen | Quelle |
|---|---|---|---|---|---|
| JCM | ~57.000 (145 h) | Fund | 33,9 % → Glück | PRESSE / niedrig | [X-Trend „Streamers Claim…“](https://x.com/i/trending/2128399639296503960) |
| diverse Streamer (laut PC Games) | 35.000–90.000 | kein Fund | 22–48 % | PRESSE / mittel | [PC Games](https://www.pcgames.de/Fortnite-Spiel-16272/News/Piraten-Tokens-Frust-1561724/) |
| Squad-Zähler (Wiki) | 122.950 | unbestätigt | 59,1 % | PRESSE / niedrig | [fortnitetokencup.wiki](https://fortnitetokencup.wiki/token-hunt/fortnite-how-many-chests-for-pirate-token) |
| Clix | – | **Fake-Clip** laut Community Note | – | LEAK / niedrig | [@yoxics](https://x.com/yoxics/status/2117687191862423749) |
| SypherPK | – | nur Kampagne für bessere Chancen, kein belegter Fund | – | PRESSE | (Suchauszug) |
| Ninja, Lachlan, Bugha, Willy, Rewinside | – | **keine belegten Kistenzahlen oder Funde gefunden** | – | – | Suche durch das Kontingent begrenzt |

Allgemein berichtet [Player.One](https://www.player.one/fortnite-streamers-spend-70-hours-hunting-pirate-token-164425) über Streamer mit mehr als 70 Stunden Grind.

---

## 5. Seltenheit des Nutzers

### 5.1 Spielerbasis

| Kennzahl | Wert | Label | Vertrauen | Quelle |
|---|---|---|---|---|
| Treasure-Hunters-Spieler gesamt (Stand 4.12.) | **100 Mio. „unique players“** | OFFIZIELL (über Fan-Account/Presse) | mittel | [@FNBRunderground](https://x.com/FNBRunderground/status/2128916169432134045), [mezha.net](https://mezha.net/eng/news/mezha-0acecd3bad412d51b87925d0_fortnite_adds_treasure), [VICE](https://www.vice.com/en/article/fortnite-treasure-hours-december-4-pirate-token/) |
| Peak gleichzeitig am 5.12. | **19.436.387** (Fortnite.GG); Epic: „mehr als 18 Mio.“ beim Drake-Konzert | TRACKER / OFFIZIELL | mittel | [Nacionale](https://www.nacionale.com/en/articles/how-many-people-played-fortnite-out-of-time-event-player-record), [World Insiders](https://entertainment.theworldinsiders.com/news/drakes-fortnite-concert-draws-more-than-18-million-concurrent-players/n4302) |
| Peaks im November | 9,56 Mio. online (14.11., FN360); 7,28 Mio. in Matches (14.11., FortCharts); 8,25 Mio. (7.11., Endgame Tools) | TRACKER | mittel | [FN360](https://fn360.gg/stats), [FortCharts](https://fortcharts.com/player-count), [Endgame Tools](https://endgametools.com/en/fortnite/player-count) |
| DAU/MAU offiziell | **nicht veröffentlicht** | – | – | [turbosmurfs](https://turbosmurfs.gg/article/fortnite-player-count) |
| Spieler am 5.12. (DAU) | **40–60 Mio.** (Peak × 2–3); Agent 5: 33–104 Mio., zentral ~57 Mio. | SCHÄTZUNG | niedrig | eigene Rechnung |
| Token-Besitzer | Epic: keine Zahl. Modellschätzung ~13.000–28.500 zum 26.11. (vor den 3x/10x-Boosts) | PRESSE | niedrig | [piratetokentracker](https://piratetokentracker.com/how-many-found-pirate-token/), [Beebom](https://beebom.com/fortnite-pirate-shop-token-drop-rate/) |

### 5.2 Anteil der Token-Besitzer („1 von X“), parametrisiert (SCHÄTZUNG)

| Besitzer → | 50.000 | 200.000 | 500.000 | 1.000.000 |
|---|---|---|---|---|
| **100 Mio. Season-Spieler (Epic)** | 0,05 % = **1 von 2.000** | 0,2 % = **1 von 500** | 0,5 % = 1 von 200 | 1 % = **1 von 100** |
| 110 Mio. (inkl. Final-Wochenende) | 1 von 2.200 | 1 von 550 | 1 von 220 | 1 von 110 |
| 60 Mio. Spieler am 5.12. | 1 von 1.200 | 1 von 300 | 1 von 120 | 1 von 60 |
| 40 Mio. Spieler am 5.12. | 1 von 800 | 1 von 200 | 1 von 80 | 1 von 40 |
| 19,44 Mio. Peak gleichzeitig (nur zur Anschauung) | 1 von 389 | 1 von 97 | 1 von 39 | 1 von 19 |

**Plausibilitätscheck zur Besitzerzahl (SCHÄTZUNG, niedriges Vertrauen; maßgeblich ist Agent 6):**
- Annahmen für das finale 10x-Fenster: 8–14 Mio. BR-Spieler in Matches, 5–40 Kisten pro Spielerstunde, 109 Minuten effektiv.
- Ergebnis: **~5.000–74.000 Funde**. Mit Squad-Faktor 1,5–2,5 sind das **~8.000–185.000 neue Besitzer** allein in diesem Fenster.
- Das Ergebnis hängt fast linear an der unbekannten Kistenrate.
- Die Gesamtspanne von „einige 10.000“ bis „~1 Mio.“ wird von den Szenarien oben abgedeckt.

### 5.3 Persönliche Chance vor dem Fund (ex ante, SCHÄTZUNG)

Wie wahrscheinlich war ein Fund für jemanden, der in einem Fenster n eigene Kisten öffnet?

| eigene Kisten n | **10x solo** | 10x 2er | 10x 3er | **10x 4er** | 3x solo | 3x 4er | Basis solo | Basis 4er |
|---|---|---|---|---|---|---|---|---|
| 25 | 1 von 550 | 1 von 276 | 1 von 184 | 1 von 138 | 1 von 1.834 | 1 von 459 | 1 von 5.500 | 1 von 1.376 |
| 50 | 1 von 276 | 1 von 138 | 1 von 92 | 1 von 69 | 1 von 917 | 1 von 230 | 1 von 2.750 | 1 von 688 |
| **100** | **1 von 138** | 1 von 69 | 1 von 46 | **1 von 35** | 1 von 459 | 1 von 115 | 1 von 1.376 | 1 von 344 |
| 200 | 1 von 69 | 1 von 35 | 1 von 23 | 1 von 18 | 1 von 230 | 1 von 58 | 1 von 688 | 1 von 172 |
| 300 | 1 von 46 | 1 von 23 | 1 von 16 | 1 von 12 | 1 von 153 | 1 von 39 | 1 von 459 | 1 von 115 |
| 500 | 1 von 28 | 1 von 14 | 1 von 10 | 1 von 7 | 1 von 92 | 1 von 23 | 1 von 276 | 1 von 69 |

**Lesart:** Im 10x-Fenster war der Token für aktive Kisten-Jäger kein „Eins-zu-einer-Million“-Ereignis. Typisch waren Chancen von 1 zu einigen Dutzend bis einigen Hundert. Über alle Spieler der Season betrachtet bleibt er trotzdem selten: Nur ein kleiner Bruchteil hat gezielt Kisten gejagt.

### 5.4 Anschauliche Vergleiche (SCHÄTZUNG, mathematisch exakt)

**Lotto 6aus49:** C(49,6) = 13.983.816, die Superzahl trifft mit 1/10. Eigene Rechnung; die Werte stimmen mit den amtlichen Angaben überein. Ein Live-Abgleich mit [lotto.de](https://www.lotto.de/lotto-6aus49/info/gewinnwahrscheinlichkeit) war nicht möglich, weil der Abruf blockiert war.

| Gewinnklasse | Chance |
|---|---|
| GK1: 6 Richtige + Superzahl | **1:139.838.160** |
| GK2: 6 Richtige ohne Superzahl | **1:15.537.573** |
| 6 Richtige (egal ob Superzahl) | 1:13.983.816 |
| GK3: 5 + SZ | 1:542.008 |
| GK4: 5 Richtige | 1:60.223 |
| GK5: 4 + SZ | 1:10.324 |
| GK6: 4 Richtige | 1:1.147 |
| GK7: 3 + SZ | 1:567 |
| GK8: 3 Richtige | 1:63 |
| GK9: 2 + SZ | 1:76 |

**Vergleiche pro Kiste:**
- **Basis 1:137.500** ≈ **17-mal hintereinander Kopf** beim Münzwurf (2¹⁷ = 131.072). Liegt zwischen „5 Richtige“ (1:60.223) und „5 Richtige + Superzahl“ (1:542.008).
- **10x 1:13.750** ≈ **13,7-mal Kopf in Folge**, ähnlich wie **„4 Richtige + Superzahl“ (1:10.324)**. Eine Token-Kiste im 10x-Fenster war nur 1,33-mal seltener als ein Lotto-Tipp mit 4 Richtigen und Superzahl.
- **1:700.000** (LEAK) wäre etwas seltener als „5 Richtige + Superzahl“.

**Vergleiche für den Besitzer-Anteil** (Basis 100 Mio. Spieler):

| Besitzer | Anteil | Vergleich |
|---|---|---|
| 50.000 | 1 von 2.000 | zwischen „4 Richtige“ (1:1.147) und „4 + SZ“ (1:10.324); ~11-mal Kopf in Folge |
| 200.000 | 1 von 500 | etwa „3 Richtige + Superzahl“ (1:567); ~9-mal Kopf |
| 1 Mio. | 1 von 100 | zwischen „2 + SZ“ (1:76) und „3 + SZ“; ~6,6-mal Kopf |

Ein Vergleich mit dem Jackpot (1:139,8 Mio.) wäre **nicht** sauber. Der Token ist um Größenordnungen häufiger.

---

## 6. Unsicherheiten und offene Punkte
1. Die Primärquellen (Epic-Help-Artikel, X-Posts) wurden nur über Such-Auszüge gelesen. Die Wortlaute sind konsistent über viele Medien, ein Direktabruf war aber nicht möglich.
2. Der Faktor der Treasure Hours am **14.11.** ist nicht verifiziert. Für die 21.11.-Session gibt es nur PRESSE-Belege.
3. **Typical Gamer:** Es ist unklar, ob der Zähler persönlich oder für den Squad zählt. Die exakte Zahl (196.880 oder 197.180) weicht je nach Quelle ab. Auch die Verteilung seiner Kisten über die Treasure Hours ist unbekannt.
4. Für die **Squad-Teilung** gibt es nur Presse- und Fallbelege, keine Epic-Primärquelle.
5. **DAU und Besitzerzahl** sind nicht offiziell bekannt; beide sind hier parametrisiert. Das Besitzer-Modell liefert Agent 6.
6. Die **Recherche zu weiteren Streamern** (Ninja, Lachlan, Bugha, Willy, Rewinside) musste nach Erschöpfung des Suchkontingents abgebrochen werden. Für sie wurden keine belegten Funde oder Kistenzahlen gefunden.
7. Das Modell nimmt unabhängige, identische Versuche pro Kiste an. Ein Pity-System oder Unterschiede zwischen Kistentypen sind nicht bekannt. Die Kisten-Sorte („normale Kiste im normalen Match“) folgt der Epic-Formulierung.
