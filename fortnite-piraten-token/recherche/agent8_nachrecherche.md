# Agent 8: Nachrecherche (Rekorde, Shop-Termine 9.–20.12., Token-Regeln)

**Projekt:** Fortnite-Token "Pirate Shop Access" (Piraten-Token)
**Stand:** So 6.12.2026, ca. 01:00 MEZ
**Methode:** 30 WebSearch-Aufrufe (Standard, bei dünnen Treffern Extended). Kein Seitenabruf möglich. Alle Angaben stammen aus Suchtreffern und deren Zusammenfassungen, nicht aus dem Volltext der Originalseiten.
**Rechnungen:** Prozentwerte und Zeitumrechnungen mit Python (inline, zoneinfo). Sie sind als SCHÄTZUNG markiert, wo es eigene Ableitungen sind.
**Fakten-JSON:** `/home/user/Kund/fortnite-piraten-token/recherche/agent8_fakten.json`

**Labels:**
- OFFIZIELL = Angabe von Epic (oder Partner), auch wenn nur über Presse zitiert
- TRACKER = Fortnite.GG, ShiinaBR-Statistik, itemshop.gg und ähnliche
- LEAK = Dataminer oder Leak-Accounts
- PRESSE = Gaming- oder Musikpresse ohne Epic-Primärquelle
- SCHÄTZUNG = eigene Rechnung oder Ableitung

**Nicht als Beleg verwendet:** pirateshoptoken.org, ofzenandcomputing.com, beatcopgame.com, rosenberryrooms.com (tauchten in Treffern auf, wurden ignoriert).

---

## Teil A: Historische Rekorde gleichzeitiger Spieler

### A.1 Zeitleiste (ergänzt die Tabelle von Agent 5, Abschnitt 1.1)

| Datum | Ereignis | Gleichzeitig | Label | Quellen | Anmerkung |
|---|---|---|---|---|---|
| Nov. 2018 | Schmetterlings-Event | 8,3 Mio. | OFFIZIELL (Epic ggü. Variety) | [Variety](https://variety.com/2019/gaming/news/fortnite-in-game-marshmello-concert-draws-nearly-11-million-players-1203144953) | Vorheriger Rekord vor Marshmello. Genaues Tagesdatum nicht recherchiert |
| **2.2.2019** | Marshmello-Konzert | **10,7 Mio.** | OFFIZIELL (Epic ggü. Variety) | [Variety](https://variety.com/2019/gaming/news/fortnite-in-game-marshmello-concert-draws-nearly-11-million-players-1203144953), [PocketGamer.biz](https://pocketgamer.biz/news/70082/fortnites-dj-marshmello-concert-surpasses-games-concurrent-record-with-107-players/), [Wikipedia](https://en.wikipedia.org/wiki/Fortnite_Marshmello_concert) | Laut Epic "rund 2,5 Mio." über dem alten Rekord. Nachgerechnet sind es 2,4 Mio. (10,7 − 8,3). Vor Epics Zahl meldete Geoff Keighley "über 10 Mio." |
| **13.10.2019** | "The End" (Schwarzes Loch) | **keine Spielerzahl veröffentlicht** | – | [Fortnite Insider](https://fortniteinsider.com/?p=32048) | Epic hat keine Zahl gleichzeitiger Spieler im Spiel genannt. Siehe A.2 für Zuschauerzahlen |
| **April 2020** (Berichte vom 24.4.) | "Astronomical" (Travis Scott), erste Show | **12,3 Mio.** | OFFIZIELL | [GameSpot](https://www.gamespot.com/articles/fortnite-travis-scott-event-draws-record-breaking-/1100-6476541/), [Engadget](https://www.engadget.com/fortnite-travis-scott-astronomical-051908825.html), [GamesRadar](https://gamesradar.com/fortnite-travis-scott-event-sees-123-million-players-in-first-show), [NPR](https://www.npr.org/sections/coronavirus-live-updates/2020/04/24/843631981/travis-scotts-fortnite-event-draws-record-audience) | Damals Allzeitrekord. Den genauen Tag der ersten Show konnte ich nicht live belegen; das Datum stammt aus den Berichten |
| April 2020 (Update vom 28.4.) | "Astronomical", alle 5 Shows | **27,7 Mio. verschiedene Spieler**, 45,8 Mio. Teilnahmen | OFFIZIELL | [PocketGamer.biz](https://www.pocketgamer.biz/fortnites-astronomical-travis-scott-concert-player-record) | **Kein Gleichzeitig-Wert.** Im Schnitt 1,65 Teilnahmen pro Spieler (SCHÄTZUNG) |
| **1.12.2020** | "The Devourer of Worlds" (Galactus) | **15,3 Mio.** | OFFIZIELL (Epic-Tweet vom 2.12.2020) + Guinness | [Guinness World Records](https://www.guinnessworldrecords.com/world-records/563750-most-concurrently-played-videogame), [GameSpot](https://gamespot.com/articles/fortnites-marvel-galactus-event-sets-new-concurrent-player-record/1100-6485054/), [Game Informer](https://gameinformer.com/2020/12/02/fortnite-sees-record-number-of-concurrent-players-for-galactus-showdown) | **Bestätigt.** Dazu 3,4 Mio. Zuschauer auf YouTube und Twitch. Den Original-Tweet habe ich nur über Zitate gesehen |
| **4.11.2023** | Start Season OG | **6.172.463** (Spitze gleichzeitig) | TRACKER (Fortnite.GG) | [GamesRadar](https://www.gamesradar.com/fortnite-is-smashing-its-concurrent-player-record-thanks-to-the-return-of-the-original-chapter-1-map), [PC Gamer](https://pcgamer.com/the-return-of-fortnites-original-map-brings-a-record-setting-6m-players-to-the-game), [Dexerto](https://dexerto.com/fortnite/fortnite-shatters-peak-player-record-with-season-og-launch-2368577) | Rekord nur in Tracker-Daten. Epic-Zahlen sind über die API erst seit April 2023 abrufbar. Einzelne Quellen datieren den Wert auf den 5.11. |
| **4.11.2023** | Start Season OG | **44,7 Mio. Spieler an einem Tag**, 102 Mio. Spielstunden | OFFIZIELL ("Yesterday was the biggest day …") | [VGC](https://videogameschronicle.com/news/fortnite-enjoys-its-biggest-day-in-history-following-its-return-to-the-original-map), [Fortune](https://fortune.com/2023/11/06/fortnite-record-players-epic-games-fortniteog/), [GamesRadar](https://www.gamesradar.com/years-after-its-rise-to-global-phenomenon-og-fortnite-just-gave-the-battle-royale-its-biggest-day-ever-with-over-44-million-players) | **Kein Gleichzeitig-Wert.** Eine Quelle nennt den 5.11.; vermutlich ist das das Datum des Epic-Tweets ("yesterday") |
| **2.12.2023** | "The Big Bang" (Eminem) | **11.616.374** | TRACKER (ShiinaBR / Fortnite.GG) | [Sportskeeda](https://sportskeeda.com/fortnite/news-how-many-live-fortnite-the-big-bang-event-concurrent-player-count-surpasses-11-million), [Dexerto](https://dexerto.com/fortnite/fortnite-adds-more-eminem-big-bang-showings-after-server-issues-lock-players-out-2411794) | **Keine Epic-Zahl** gefunden, auch keine Gesamtzahl der Spieler. Es gab Warteschlangen, Epic setzte Zusatzshows an. Twitch-Spitze 3.291.525 ([Streams Charts](https://streamscharts.com/news/eminem-fornite-event-stats)) bzw. ca. 3 Mio. laut Statista |
| **30.11.2024** | "Remix: The Finale" | **14.343.880** | TRACKER (Fortnite.GG) | [Dexerto](https://dexerto.com/fortnite/fortnite-breaks-all-time-concurrent-player-record-during-juice-wrld-event-2995022), [Push Square](https://pushsquare.com/news/2024/11/fortnite-attracts-14-million-concurrent-players-to-hip-hop-concert-event) | **Bestätigt.** Bis 5.12.2026 Allzeitrekord bei Fortnite.GG |
| 30.11.2024 | "Remix: The Finale" | **mehr als 14 Mio.** und über 3 Mio. Stream-Zuschauer | OFFIZIELL (Epic auf X) | [Music Business Worldwide](https://musicbusinessworldwide.com/fortnites-remix-the-finale-concert-draws-over-14m-players-breaking-records), [uDiscover Music](https://www.udiscovermusic.com/news/fortnite-virtual-concert-remix-the-finale-record-audience) | Epic sprach von einem Rekord "für ein In-Game-Konzert", **nicht** von einem Allzeitrekord. Galactus mit 15,3 Mio. lag offiziell höher |
| **29.11.2025** | "Zero Hour" (Finale Kapitel 6) | **10,5 Mio.** und über 3 Mio. Stream-Zuschauer | OFFIZIELL (Epic auf X) | [PC Gamer](https://www.pcgamer.com/games/third-person-shooter/fortnites-latest-live-event-drew-in-10-5-million-players-to-see-godzilla-hatsune-miku-homer-simpson-and-countless-other-characters-fight-a-giant-squid-man), [Push Square](https://www.pushsquare.com/news/2025/12/over-10-5-million-concurrent-players-show-up-for-avengers-endgame-esque-fortnite-event), [KitGuru](https://www.kitguru.net/tech-news/mustafa-mahmoud/fortnite-surpassed-10-million-concurrent-players-during-its-most-recent-chapter-finale) | Kein Rekord. **Keinen Fortnite.GG-Wert gefunden.** Twitch-Kategorie mit 977.600 Zuschauern in der Spitze ([Streams Charts](https://streamscharts.com/news/fortnite-zero-hour-chapter-7-live-event-broke-twitch)). Epics Wortlaut ("joined us in-game") sagt nicht eindeutig "gleichzeitig" |
| 2026 vor dem 5.12. | weitere Rekordversuche | **keinen gefunden** | – | – | Die Suchen liefern für 2026 keinen Event-Rekord vor dem Finale. Die Saisonwerte vom November 2026 stehen bei Agent 5 (z. B. 9,56 Mio. am 14.11., TRACKER) |
| **5.12.2026** | Out of Time (Drake, Finale Kapitel 7) | **mehr als 18 Mio.** | OFFIZIELL (Epic) | [Billboard](https://www.billboard.com/music/rb-hip-hop/drake-fortnite-concert-recap-highlights-1236396269/), [Yahoo Entertainment](https://www.yahoo.com/entertainment/music/concerts/articles/inside-drake-epic-fortnite-concert-213400447.html), [Just Jared](https://www.justjared.com/2026/12/05/drake-fortnite-concert-setlist-full-performance-video-record/) | **Bestätigt.** Laut Epic "largest event ever" und Rekord für digitale Konzerte |
| **5.12.2026**, ca. 20 Min. nach Beginn | Out of Time | **19.436.387** | TRACKER (Fortnite.GG) | [aroundprague.cz (zitiert Polygon)](https://aroundprague.cz/en/news/technology/drake-s-fortnite-concert-sets-player-record-what-happens-after-out-of-time), [TechNewsReel](https://technewsreel.com/gaming/fortnite-sets-digital-concert-record-with-drake-out-of-time-event), [Jake Lucky auf X](https://x.com/JakeSucky/status/2129324385869918249) | **Bestätigt.** Neuer Allzeitrekord. Eine Musikseite nennt abweichend 19,3 Mio. ([inmusicblog](https://inmusicblog.com/rap/drake-fortnite-concert-player-record/)), Grund unklar |

### A.2 "The End" (13.10.2019): nur Zuschauerzahlen

Epic hat **keine** Zahl gleichzeitiger Spieler im Spiel veröffentlicht ([Fortnite Insider](https://fortniteinsider.com/?p=32048)). Belegt sind nur Zuschauerzahlen auf Streaming-Plattformen:

| Plattform | Wert | Label | Quelle |
|---|---|---|---|
| Alle Plattformen zusammen | **über 7 Mio. Zuschauer** | OFFIZIELL (Epic ggü. IGN) | [PocketGamer.biz](https://www.pocketgamer.biz/fortnites-the-end-event-was-viewed-by-seven-million-people-live), [OneEsports](https://www.oneesports.gg/fortnite/fortnite-broke-records-by-having-7-million-viewers-staring-into-nothing-all-at-the-same-time/) |
| Twitch | **1,7 Mio. gleichzeitig** (Rekord für eine einzelne Spielkategorie) | OFFIZIELL (Epic) | [Hypebeast](https://hypebeast.com/2019/10/fortnite-black-hole-twitch-twitter-records) |
| Twitch | über 1,6 Mio. | TRACKER (SullyGnome) | [Hypebeast](https://hypebeast.com/2019/10/fortnite-black-hole-twitch-twitter-records) |
| YouTube | 4,3 Mio. gleichzeitig (kein Rekord) | PRESSE | [PocketGamer.biz](https://www.pocketgamer.biz/fortnites-the-end-event-was-viewed-by-seven-million-people-live) |
| Twitter | Spitze 1,4 Mio.; 42,8 Mio. Aufrufe, 50,7 Mio. angesehene Minuten | OFFIZIELL (Twitter) | [Hypebeast](https://hypebeast.com/2019/10/fortnite-black-hole-twitch-twitter-records) |
| Frühe Schätzung | knapp 6 Mio. (Twitch und YouTube, Rod Breslau) | PRESSE | [GamingBolt](https://gamingbolt.com/fortnite-the-end-event-had-nearly-six-million-concurrent-viewers) |

**Widerspruch:** Eine Quelle spricht von "10,7 Mio. Spielern" bei The End. Das ist der Marshmello-Wert und wurde wohl verwechselt. **Nicht verwenden.**

### A.3 Out of Time: gibt es weitere Epic-Angaben? (Stand 6.12., 01:00 MEZ)

- **Epic:** In den Treffern steht nur "mehr als 18 Mio. gleichzeitig", "largest event ever" und "Rekord für digitale Konzerte".
- **Nicht gefunden:** eine Epic-Zahl zu Teilnehmern insgesamt (verschiedene Spieler über alle Zeitfenster), zu Spielern am Tag, zu Stream-Zuschauern oder zur Twitch-Spitze des Konzerts.
  - Bei früheren Events kamen solche Zusatzzahlen erst Tage später. Bei Astronomical kamen die 27,7 Mio. verschiedenen Spieler zum Beispiel erst nach rund 4 Tagen (PRESSE, Datum des PocketGamer-Updates).
- **"Mehr als 19 Mio."** bei [7mmo](https://7mmo.com/threads/fortnite-breaks-world-record-after-more-than-19-million-players-tune-in-to-drakes-out-of-time-concert.13056/) und bei Jake Lucky geht nach allen Treffern auf den **Fortnite.GG-Wert** zurück, nicht auf Epic. Die Einschätzung von Agent 5 bleibt also bestehen: Billboard mit Epic-Zitat ("mehr als 18 Mio.") ist die belastbare offizielle Zahl.

### A.4 Einordnung (SCHÄTZUNG, Rechnungen mit Python)

| Vergleich | Veränderung |
|---|---|
| Out of Time, Fortnite.GG (19,44 Mio.) gegenüber Remix-Finale, Fortnite.GG (14,34 Mio.) | **+35,5 %** |
| Out of Time, Epic (18 Mio.) gegenüber Galactus, Epic (15,3 Mio.) | **+17,6 %** |
| Out of Time: Fortnite.GG gegenüber Epic | +8,0 % |
| Remix-Finale gegenüber Big Bang (beide Fortnite.GG) | +23,5 % |
| Astronomical gegenüber Marshmello / Galactus gegenüber Astronomical (Epic) | +15,0 % / +24,4 % |
| Zero Hour (Epic, 10,5 Mio.) gegenüber Remix-Finale (Fortnite.GG) | −26,8 % |

**Offizielle Rekordkette (Epic):** 8,3 Mio. (Nov. 2018) → 10,7 Mio. (2.2.2019) → 12,3 Mio. (Apr. 2020) → **15,3 Mio. (1.12.2020)** → **mehr als 18 Mio. (5.12.2026)**.
- Remix-Finale (mehr als 14 Mio.) und Zero Hour (10,5 Mio.) waren nach Epics Zahlen **keine** Allzeitrekorde.

**Tracker-Rekordkette (Fortnite.GG, Daten erst ab April 2023):** 6,17 Mio. (4.11.2023) → 11,62 Mio. (2.12.2023) → 14,34 Mio. (30.11.2024) → 16 Mio. und mehr am Nachmittag des 5.12.2026 (laut Agent 5) → **19,44 Mio. (5.12.2026)**.

**Wichtig:** Ältere Epic-Werte und Tracker-Werte sind nicht direkt vergleichbar.
- Epic zählt Teilnehmer am Event.
- Fortnite.GG summiert alle Inseln und Spielmodi (siehe Agent 5, Abschnitt 1.2).

---

## Teil B: Shop-Leaks und Termine 9.–20.12.2026

### B.1 Datierte und halb datierte Einträge

| Shop-Tag (ab 01:00 MEZ) | Item / Ereignis | Label | Quellen | Vertrauen | Bezug zum Token |
|---|---|---|---|---|---|
| **bis 12.12.** | Lil Uzi Vert (bestätigt Agent 4) | TRACKER | [itemshop.gg News](https://itemshop.gg/news) | hoch | Bis 12.12. holbar |
| **bis 14.12.** | **Cap'n Hatsune Miku**, Bundle (neu gegenüber Agent 4) | TRACKER | [itemshop.gg News](https://itemshop.gg/news) | mittel–hoch | Im Fenster (beide Varianten) |
| 5.12. (ob am 6.12. noch da, ist unklar) | Porsche 911 GT3 RS, Bundle für 2.800 V-Bucks, Felgenvariante Pyro Red | TRACKER | [itemshop.gg/fortnite](https://itemshop.gg/fortnite), [fndb.gg](https://fndb.gg/item-shop/) | mittel | Ob Autos per Token gehen, ist weiter offen (Agent 4) |
| **16.12.** | **Angry Birds: Egg Wars** (UEFN-Insel von Rovio mit Team Unite) | OFFIZIELL (Rovio, über Presse) | [Noisy Pixel](https://noisypixel.net/angry-birds-new-games-fortnite-roblox-nex-playground-mobile/), [Simulation Daily](https://simulationdaily.com/news/angry-birds-announces-expansion/) | mittel–hoch | Die Insel ist gratis spielbar, also für den Token egal |
| **16.12.** | **Angry-Birds-Kosmetik im Shop** (Trailer von HYPEX am 2.12. geteilt) | LEAK | [HappyGamer](https://happygamer.com/angry-birds-fortnite-crossover-december-16-191366/), [Threads @santaitofn](https://www.threads.com/@santaitofn/post/DgdnJZykR4A/video-angry-birds-x-fortnite-trailer-the-official-trailer-for-the-angry-birds-x/) | mittel | **Variante A:** im Fenster (Shop 16.12. ab 01:00 MEZ). **Variante B:** knapp außerhalb (Ende 16.12. 00:59 MEZ) |
| **17.12.** | Winterfest-Start und v44.10 (siehe B.2) | LEAK / OFFIZIELL | siehe B.2 | mittel / hoch | Nur in Variante A im Fenster |
| **18.12. (USA)** | Kinostart "Avengers: Doomsday" | PRESSE / Wikipedia | [Wikipedia](https://en.wikipedia.org/wiki/Avengers:_Doomsday) | hoch | **Jetzt live belegt**; Agent 4 hatte das nur aus Vorwissen |
| ab 5.12. | Doctor Doom im LEGO-Odyssey-Update "DOOMED" (Werkzeuge, Fahrzeuge, Verbündete, Aufträge) | OFFIZIELL (Epic-In-Game-News, über Presse) | [Beebom](https://beebom.com/lego-fortnite-avengers-doomsday-collab-announced/), [VGTimes](https://vgtimes.com/gaming-news/176427-fortnites-doomed-event-brings-doctor-doom-to-lego-odyssey-on-december-5.html) | hoch | Ob Doom, Thor (MCU) und Cyclops als Skins im **BR-Shop** kommen, ist **unbestätigt**. Doomsday Thor steckt laut Agent 4 im Battle Pass |
| **9.–15.12.** | **Keine tagesgenauen Leaks gefunden** | – | 3 gezielte Suchen ohne Treffer | – | – |

### B.2 Dezember-Leaks ohne Tag (Stand FNLK ca. 4./5.12.)

**Einträge mit "December" ohne Tag:**
- Metal Sonic, Ken Karson, League of Legends, Porsche 911 Turbo (RLE-Karosserie)
- Doctor Doom, Thor, Cyclops, Hello Neighbor
- FNLK schreibt dazu: "no release dates yet, coming soon".

**Quellen:** [FNLK 2128965829450690713](https://x.com/FortniteFNLK/status/2128965829450690713), [Docky](https://x.com/iamdocky/status/2128966387368403253), [HappyGamer](https://happygamer.com/fortnite-avengers-doomsday-doctor-doom-skin-leak-191098/)

**Label:** LEAK, Vertrauen niedrig.
- **Vorsicht:** Metal Sonic, League of Legends und der Porsche standen in einer früheren FNLK-Liste noch unter **"November"** und sind nicht erschienen. Die Termine verschieben sich offenbar.

**Shakira als nächste "Music Icon":** gerüchteweise, ohne Datum und ohne Item-Liste ([HappyGamer](https://happygamer.com/shakira-fortnite-collab-leak-192561/)), LEAK, niedrig.
- Laut Agent 4 ist Shakira bereits ein Battle-Pass-Skin (Stufe 60). Zusätzliche Shop-Items (zum Beispiel Jam-Tracks) wären möglich, sind aber nicht belegt.

**Preise:**

| Item | Stand | Label | Quellen |
|---|---|---|---|
| Scout Elf (Sidekick) | Preis **weiter unbestätigt**. Die Community schätzt 1.200–1.500 V-Bucks. Release 5.12. laut Scout-Elf-Kalender | Fan-Seiten | [theclick.gg](https://www.theclick.gg/fortnite-elf-on-the-shelf-sidekick/), [fortniteelfontheshelf.wiki](https://www.fortniteelfontheshelf.wiki/en) (Fan-Wiki, niedrig) |
| Drake-Skin | Preis: **nichts gefunden** | – | – |

### B.3 Winterfest 2026 und v44.10

| Punkt | Stand | Label | Quellen | Vertrauen |
|---|---|---|---|---|
| **v44.10 am Do 17.12.2026** | Epic schreibt im Forumsbeitrag "v44.00 Known Issues" mehrfach "Fix targeted for v44.10 (December 17)" | **OFFIZIELL** (Zielangabe von Epic, keine formelle Ankündigung) | [Unreal-Engine-Forum, v44.00 Known Issues](https://forums.unrealengine.com/t/v44-00-known-issues-and-pre-release-updates/2876693) | hoch (Termin kann sich noch verschieben) |
| **Winterfest 17.12.2026 bis 7.1.2027** | Datum stammt von HYPEX und ShiinaBR (datamined). Das Enddatum ist unsicherer als der Start. Epic hatte Ende November noch nichts angekündigt | LEAK (über VICE und Fortnite Insider) | [VICE](https://www.vice.com/en/article/fortnite-update-schedule-2026-fortnitemares-chapter-8-dates/), [esportnow.gg](https://esportnow.gg/games/news/fortnite-winterfest-2026-start-date-free-presents-leaks), [unplayed.gg](https://unplayed.gg/blog/fortnite-winterfest-2026), [gamsgo](https://www.gamsgo.com/blog/fortnite-winterfest-2026) | mittel |
| Neuere Infos seit 5.12.? | **Keine gefunden.** Keine Epic-Ankündigung und keine Uhrzeit in den Treffern | – | – | – |
| Uhrzeit Winterfest-Start | Nicht veröffentlicht. Vermutlich mit v44.10 nach der Wartung. Typisches Muster laut Agent 4: Wartung ab 10:00 MEZ, Dauer 2–4 Stunden | SCHÄTZUNG | – | niedrig |
| Sonstiges | 2 Gratis-Skins (Namen nicht geleakt). Weihnachts-Skins für den Shop **noch nicht geleakt**. Saisonaler Spind-Filter bis ca. 8.1. (Leak) | LEAK | [esportnow.gg](https://esportnow.gg/games/news/fortnite-winterfest-2026-start-date-free-presents-leaks), [winalia.gg](https://winalia.gg/en/blog/fortnite-winterfest-2026) | mittel |

### B.4 Wird das Token-Fenster am 15.12. gekappt?

**Ergebnis: keine Bestätigung einer Kappung gefunden.** Alle gefundenen Quellen beschreiben den 15.12. als **Aktivierungsfrist** und die 14 Tage als ab Aktivierung laufend. Quellen: [games.gg](https://games.gg/fortnite/guides/fortnite-pirate-shop-explained/), [theclick.gg (Ablaufdaten)](https://www.theclick.gg/fortnite-pirate-shop-token-expiry/), [Beebom](https://beebom.com/how-much-longer-is-the-pirate-token-in-fortnite/), [esports.gg](https://esports.gg/guides/fortnite/fortnite-pirate-shop/).

**Uhrzeit der Frist (Rechnung mit Python):**
- Angegeben werden "15.12., 7 PM ET" (games.gg u. a.) und "6 PM GMT-6" (Ingame-Screenshot laut Agent 1).
- Beides ergibt **16.12.2026, 00:00 UTC = Mi 16.12., 01:00 MEZ**. Die Angaben widersprechen sich also nicht.
- Einige Spieler sollen auf ihrem Token "Dec 16" sehen (Treffer-Zusammenfassung, Quelle unklar). Das passt zur Umrechnung in UTC.

**Rechenbeispiel einer Quelle:** Wer am 14.12. aktiviert, hat Zugriff bis etwa 28./29.12. Das spricht ebenfalls gegen eine globale Kappung. Es ist aber nur die Rechnung einer Quelle und nicht im Spiel geprüft. Label: PRESSE, Vertrauen mittel.

**Epic-Aussage:** **keine gefunden.** Ein offizieller Hilfeartikel zum Pirate Shop tauchte in den Treffern nicht auf.

**Neue Berichte vom 5./6.12. (zum Beispiel Spieler, die nach dem Konzert aktiviert haben): keine gefunden.**
- Yahoo Tech schreibt am 5.12., der Token sei "vaulted" ([Yahoo Tech](https://tech.yahoo.com/gaming/articles/fortnite-breaks-time-player-record-183334939.html)). Gemeint ist nach allen anderen Quellen das **Ende der Drops aus Truhen** mit dem Saisonende, **nicht** das Ende bereits aktivierter Zugänge (Interpretation, PRESSE, Vertrauen mittel).
- Laut Yahoo Tech war die Drop-Rate am letzten Tag zehnfach erhöht.

**Bewertung (SCHÄTZUNG):** Variante A ist weiterhin am wahrscheinlichsten: 14 × 24 Stunden ab Aktivierung am 5.12. um 19:25 MEZ, also bis **Sa 19.12.2026, 19:25 MEZ**. Das deckt sich mit der Einschätzung von Agent 1. Gegenbelege habe ich nicht gefunden.
- Sicherheitsempfehlung: Nach dem Login am 6.12. im Spiel nachsehen, ob der Pirate-Shop-Bildschirm einen **Countdown oder ein Enddatum** zeigt. Das ist der einzige sichere Beleg.

### B.5 Sidekick-Regel

| Lesart | Wortlaut (sinngemäß, kein Ingame-Original gefunden) | Quellen | Label |
|---|---|---|---|
| **A: nur 1 Gratis-Sidekick pro Aktivierung** (Mehrheit) | "only one free Sidekick", "one new Sidekick you don't already own", "only ONE free Sidekick per activation". Laut einer Quelle stehen diese Grenzen im Ingame-Text (keine Echtgeld-Angebote, kein Verschenken, keine Pass-Stufen, nur 1 Gratis-Sidekick). Praxisbeispiel einer Quelle: Chopper verbraucht den einen Gratis-Sidekick | [esportnow.gg](https://esportnow.gg/games/news/fortnite-now-has-a-pirate-token-that-makes-all-shop-items-free), [Gaming Route](https://gamingroute.com/fortnite-pirate-shop-access/), [FRVR](https://frvr.com/blog/news/fortnite/fortnite-pirate-shop-could-make-the-item-shop-free-but-theres-a-catch/), [gamertagmythras](https://gamertagmythras.com/blog/fortnite/fortnite-pirate-shop-token-chest-odds), [AccountShark](https://accountshark.net/blog/fortnite-item-shop-token-pirate-shop-access-guide-how-to-find-whats-free-2027-bonus-token) | PRESSE |
| **B: je 1 Kopie jedes berechtigten Sidekicks** (Minderheit) | VICE: "one copy of each eligible Sidekick". games.gg: "You can claim each eligible Sidekick you do not own once". Fortnite-Wiki laut Treffer-Zusammenfassung: "only purchase one copy of each Sidekick they do not already own" | [VICE](https://www.vice.com/en/article/fortnite-pirate-shop-token-how-to-get/), [games.gg](https://games.gg/fortnite/guides/fortnite-pirate-shop-explained/), [Fortnite-Wiki (Weird Gloop)](https://fortnite.weirdgloop.org/w/Pirate_Shop) | PRESSE / Wiki |

**Bewertung:**
- **Der wörtliche Ingame-Text war per Suche nicht auffindbar.** Auch AccountShark merkt an, dass Epics eigener Treasure-Hunters-Beitrag die Token-Regeln nicht enthielt.
- **Lesart A** ist häufiger und wird von zwei Quellen ausdrücklich dem Ingame-Text zugeschrieben.
- **Lesart B** stammt von zwei seriöseren Quellen (VICE, Fortnite-Wiki). Ihr Wortlaut ("one copy of each … you do not already own") könnte aber auch nur Duplikate ausschließen.
- **Planung: konservativ mit nur 1 Sidekick rechnen** (wie Agent 4).
- **Vor dem ersten Sidekick-Claim den Text im Pirate-Shop bzw. beim Sidekick-Angebot lesen.** Steht dort "1 free Sidekick" oder "one Sidekick per activation", gilt Lesart A.
- Vertrauen: mittel.

---

## Offene Punkte

1. **Tagesgenaue Shop-Leaks für den 9.–15.12. fehlen.** Leaker veröffentlichen sie meist erst 1–3 Tage vorher. Eine Nachrecherche ab ca. 8.12. täglich ist sinnvoll (HYPEX, ShiinaBR, FNLK, itemshop.gg).
2. **Weitere Epic-Zahlen zu Out of Time** (Teilnehmer insgesamt, Stream-Zuschauer) werden erfahrungsgemäß Tage nach dem Event nachgereicht. Ab ca. 8.12. erneut prüfen.
3. **Fortnite.GG-Wert für Zero Hour (2025)** nicht gefunden. Er wäre nur mit direktem Zugriff auf fortnite.gg zu klären (Domain ist gesperrt).
4. **Genauer Tag der ersten Astronomical-Show** (April 2020) nur über die Berichtsdaten eingegrenzt.
5. **Wortlaut des Ingame-Texts** (Sidekick-Regel, Fensterende): nur im Spiel prüfbar.
