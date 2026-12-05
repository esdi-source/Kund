# Agent 5: Spielerzahlen und Rekorde

**Projekt:** Fortnite-Token "Pirate Shop Access" (Piraten-Token), Mini-Season "Treasure Hunters" (1.11. bis 5.12.2026)
**Stand:** 6.12.2026, ca. 00:35 MEZ. Recherche nur per WebSearch.
**Rechnungen:** `/home/user/Kund/fortnite-piraten-token/rechnungen/agent5_spieler.py` (Zeitumrechnungen, Season-Statistik, Modell)
**Fakten-JSON:** `/home/user/Kund/fortnite-piraten-token/recherche/agent5_fakten.json`

## 0. Einschränkungen bei der Recherche (bitte zuerst lesen)

- **WebFetch war blockiert:** fortnite.gg, tech.yahoo.com und nacionale.com sind in dieser Sitzung nicht erreichbar ("getaddrinfo ENOTFOUND", Netzwerk-Allowlist). Ich konnte deshalb keine Seite direkt öffnen, auch nicht den Stundenverlauf auf Fortnite.GG. Alle Zahlen stammen aus Suchergebnissen: Snippets und Zusammenfassungen von Artikeln und Tracker-Seiten. Damit fortnite.gg direkt geprüft werden kann, muss die Domain in den Netzwerkeinstellungen der Sitzung freigegeben werden.
- **Suchbudget erschöpft:** Nach rund 30 eigenen Suchen war das gemeinsame Limit aller Agenten (200 WebSearch-Aufrufe pro Turn) aufgebraucht. Folgende Werte konnte ich deshalb **nicht live belegen**:
  - Spielerzahlen von "The End" (Okt. 2019), "Astronomical" (Travis Scott, Apr. 2020), "The Big Bang" (Eminem, Dez. 2023) und dem Chapter-6-Finale 2025
  - der Gleichzeitig-Peak am 4.11.2023
  - Zero-Build-Zahlen

  Diese Werte lasse ich bewusst leer und fülle sie **nicht aus dem Gedächtnis**. Für Nachrecherchen kann der Nutzer eine Folgenachricht senden oder das Limit `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` erhöhen.
- **Quellenqualität:** Die Berichterstattung vom 5.12.2026 besteht zu großen Teilen aus Aggregator-Seiten (nacionale.com, suaralandak, archyde, egamersworld, techtroduce). Belastbarer sind Billboard (Epic-Zitat), Beebom, Vice, TheGamer und GameSpot. Den Polygon-Artikel kenne ich nur aus Zitaten anderer Seiten.

**Labels:** OFFIZIELL = Angabe von Epic · TRACKER = Fortnite.GG, FN360, FortCharts und ähnliche · LEAK = Insider oder Leaker · PRESSE = Gaming- oder Musikpresse · SCHÄTZUNG = eigene Rechnung

---

## 1. Rekorde gleichzeitiger Spieler, 2017 bis 2026

### 1.1 Zeitleiste

| Datum | Ereignis | Gleichzeitig | Label | Quelle | Anmerkung |
|---|---|---|---|---|---|
| 2019 (lt. Wikipedia-Artikel 2.2.2019*) | Marshmello-Konzert | **knapp 11 Mio.** | PRESSE (gibt Epic wieder) | [Variety](https://variety.com/2019/gaming/news/fortnite-in-game-marshmello-concert-draws-nearly-11-million-players-1203144953/), [Wikipedia](https://en.wikipedia.org/wiki/Fortnite_Marshmello_concert) | Wert stammt aus dem Variety-Titel. Exakte Zahl und Tagesdatum nicht live geprüft (*) |
| 13.10.2019 | "The End" / Schwarzes Loch | nicht belegt | – | – | Nicht recherchierbar (Suchbudget) |
| April 2020 | "Astronomical" (Travis Scott) | nicht belegt | – | [Wikipedia](https://en.wikipedia.org/wiki/Astronomical_(Fortnite_event)) | Artikel gefunden, Zahl nicht abrufbar |
| 1.12.2020 | "The Devourer of Worlds" (Galactus-Event) | **15,3 Mio.** | OFFIZIELL (Epic, nur über Sekundärquellen belegt) | [turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count), [businesstats.com](https://businesstats.com/fortnite-player-count/) | Höchster **Epic-Wert** vor dem 5.12.2026 |
| 4.11.2023 | Start von Kapitel 4 Season OG | gleichzeitig nicht belegt; **44,7 Mio. Spieler an einem Tag** | OFFIZIELL (Epic, via Sekundärquellen) | [turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count), [shanethegamer.com](https://www.shanethegamer.com/research/fortnite-player-count/) | Verschiedene Spieler pro Tag, **kein** Gleichzeitig-Wert |
| 2.12.2023 | "The Big Bang" (Eminem) | nicht belegt | – | – | Nicht recherchierbar (Suchbudget) |
| 30.11.2024 (teils 1.12.2024) | "Remix: The Finale" | **14.343.880** | TRACKER (Fortnite.GG, Spieler in Matches) | [fortnite.gg/player-count](https://fortnite.gg/player-count) (Cache-Snippets), [egamersworld](https://egamersworld.com/fortnite/news/38972/fortnite-sets-new-player-count-record-with-nearly--Yd-Kik2BT) | Bis zum 5.12.2026 der Allzeitrekord auf Fortnite.GG. Das Datum 1.12. erklärt sich vermutlich über die Zeitzone in Asien/Australien |
| 30.11.2024 | "Remix: The Finale" | **mehr als 14 Mio.** | OFFIZIELL (Epic-Formulierung, via Sekundärquellen) | [Wikipedia: Chapter 2 Remix](https://en.wikipedia.org/wiki/Chapter_2_Remix), [turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count) | |
| 2025 | Finale von Kapitel 6 | nicht belegt | – | – | Nicht recherchierbar |
| 7.11.2026 | Treasure Hunters, erster Samstag | 8.254.546 (davon BR 4,47 Mio.) | TRACKER (FN360) | [fn360.gg/stats](https://fn360.gg/stats), [turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count) | Season-Hoch zu diesem Zeitpunkt, **kein** Allzeitrekord |
| 14.11.2026 | Treasure Hour | 9.564.240 (in Matches 7.284.780) | TRACKER (FN360, livecounts, FortCharts) | [fn360.gg](https://fn360.gg/stats), [fortcharts.com](https://fortcharts.com/player-count) | Höchster Season-Wert vor dem Finale |
| **5.12.2026, ca. 18:00 MEZ** | Finale Treasure Hours | **16 Mio.+** ("all-time record") | TRACKER (über HYPEX) | [HYPEX auf X](https://x.com/HYPEX/status/2129256392506937658), [The Circuitry](https://thecircuitry.to/brief/29da2413-9a06-498e-bff9-2801805a5078) | Erstes Überschreiten des alten Tracker-Rekords von 14,3 Mio. |
| **5.12.2026** | Out of Time (Drake-Konzert, Finale Kapitel 7) | **mehr als 18 Mio.** | OFFIZIELL (Epic) | [Billboard](https://www.billboard.com/music/rb-hip-hop/drake-fortnite-concert-recap-highlights-1236396269/), [Yahoo Entertainment](https://www.yahoo.com/entertainment/music/concerts/articles/inside-drake-epic-fortnite-concert-213400447.html), [Just Jared](https://www.justjared.com/2026/12/05/drake-fortnite-concert-setlist-full-performance-video-record/) | Laut Epic "largest event ever" und Rekord für digitale Konzerte |
| **5.12.2026, ca. 20:20 MEZ** | Out of Time, 20 Minuten nach Beginn | **19.436.387** | TRACKER (Fortnite.GG) | [fortnite.gg/player-count](https://fortnite.gg/player-count), [Yahoo Tech](https://tech.yahoo.com/gaming/articles/fortnite-breaks-time-player-record-183334939.html), Polygon zitiert über [aroundprague.cz](https://aroundprague.cz/en/news/technology/drake-s-fortnite-concert-sets-player-record-what-happens-after-out-of-time) | **Neuer Allzeitrekord** (Tracker) |

### 1.2 Warum sich Epic und Fortnite.GG unterscheiden

- **Epic (OFFIZIELL)** nennt bei Live-Events, wie viele Spieler gleichzeitig **das Event** erlebt haben: Marshmello knapp 11 Mio., Galactus 15,3 Mio., Remix-Finale "mehr als 14 Mio.", Out of Time "mehr als 18 Mio.". Epic veröffentlicht keinen laufenden Live-Zähler.
- **Fortnite.GG (TRACKER)** addiert die Spielerzahlen aller Inseln und Playlists, die Epic in 10-Minuten-Werten über Discover ausgibt. Der Allzeit-Peak dort ist laut Seiten-Snippet zugleich der 24-Stunden-Peak "in Matches". Er umfasst also alle Spieler auf irgendeiner Insel, nicht nur die Konzertbesucher. Das erklärt, warum am 5.12. Fortnite.GG mit 19,44 Mio. **über** Epics 18 Mio. für das Konzert liegt (+8 %): Wer gerade eine andere Insel spielte, wird mitgezählt.
- Seit 2026 trennen Fortnite.GG und FN360 zwischen **online** (verbunden, auch in der Lobby) und **in Matches**. In allen Datenpaaren dieser Recherche liegt der Anteil "in Matches" bei **74 bis 79 %**. Beispiele: Fortnite.GG am 5.12. 12.274.043 von 15.631.527 = 78,5 %; FN360 am 28.11. 5.240.024 von 6.827.862 = 76,7 % (SCHÄTZUNG, eigene Rechnung).
- **Was als "alter Rekord" gilt, hängt von der Metrik ab.** Die Presse verwendet fast immer den Tracker-Wert von 14,3 Mio. (2024). Nach Epics eigenen Zahlen lag der höchste Wert vor dem 5.12.2026 aber bei **15,3 Mio. (Galactus, 2020)**. Der 5.12.2026 ist **in beiden Metriken ein neuer Allzeitrekord**:
  - Epic: mehr als 18 Mio. gegenüber 15,3 Mio., **+17,6 %**
  - Fortnite.GG: 19,44 Mio. gegenüber 14,34 Mio., **+35,5 %**

  Beide Prozentwerte sind SCHÄTZUNG (eigene Rechnung).
- **Widersprüchliche Epic-Angabe:** Eine Forenseite ([7mmo](https://7mmo.com/threads/fortnite-breaks-world-record-after-more-than-19-million-players-tune-in-to-drakes-out-of-time-concert.13056/)) schreibt Epic die Aussage "mehr als 19 Mio. haben teilgenommen" zu. Billboard und Yahoo zitieren Epic dagegen mit "mehr als 18 Mio. gleichzeitig". Billboard halte ich für **deutlich glaubwürdiger**. Falls die 19-Mio.-Angabe überhaupt von Epic stammt, meint sie vermutlich Teilnehmer insgesamt und nicht gleichzeitig.

---

## 2. Der 5.12.2026 im Verlauf

### 2.1 Zeitplan (Umrechnung in Python; Dezember: ET = UTC−5, CT = UTC−6, MEZ = UTC+1)

| Zeit (MEZ) | ET | Ereignis | Quelle |
|---|---|---|---|
| 17:20 | 11:20 | Start der finalen Treasure Hours (2 Stunden). **Piraten-Token-Droprate 10x** (PRESSE). Gold-Outfit-Chance je nach Quelle 20x oder 30x | [Vice](https://www.vice.com/en/article/fortnite-final-treasure-hours-two-hours-pirate-token/), [timesaver.gg](https://timesaver.gg/blog/fortnite-treasure-hours), [TheGamer](https://www.thegamer.com/fortnite-final-treasure-hours-live-now/) |
| **17:27** | 11:27 | **Ausfall von Login und Matchmaking** beginnt (16:27 UTC, laut Epic-Statusseite) | [nacionale (Ursache)](https://www.nacionale.com/en/articles/why-did-fortnite-go-down-today-treasure-hours-out-of-time-servers), [SSBCrack](https://news.ssbcrack.com/fortnite-restores-login-and-matchmaking-after-11-minute-outage-during-final-treasure-hours/) |
| **17:38** | 11:38 | Ausfall laut Statusseite behoben. **Dauer 11 Minuten** | [nacionale (back up)](https://www.nacionale.com/en/articles/is-fortnite-back-up-login-outage-fixed-out-of-time-event-december-5) |
| ca. 18:00 | ca. 12:00 | "16.000.000+ players online", Allzeitrekord ("2 hours before the event") | [HYPEX](https://x.com/HYPEX/status/2129256392506937658) |
| 19:20 | 13:20 | Treasure Hours enden. Out-of-Time-Playlist öffnet | [Vice](https://www.vice.com/en/article/fortnite-final-treasure-hours-two-hours-pirate-token/) |
| 20:00 | 14:00 | Out of Time beginnt (19:00 UTC) | [egamersworld](https://egamersworld.com/fortnite/news/38972/fortnite-sets-new-player-count-record-with-nearly--Yd-Kik2BT), [archyde](https://www.archyde.com/fortnite-servers-crash-under-10-million-players-ahead-of-out-of-time-live-event/) |
| **ca. 20:20** | 14:20 (= 13:20 CT) | **Peak 19.436.387** (Fortnite.GG), "20 minutes into the show" | [Yahoo Tech](https://tech.yahoo.com/gaming/articles/fortnite-breaks-time-player-record-183334939.html), Polygon via [aroundprague.cz](https://aroundprague.cz/en/news/technology/drake-s-fortnite-concert-sets-player-record-what-happens-after-out-of-time) |
| **21:37** | 15:37 | Geplante Downtime für v44.00 (Fortnite Infinite Season 1) beginnt (20:37 UTC). Alle Dienste außer der Website offline | [nacionale (Verlängerung)](https://www.nacionale.com/en/articles/fortnite-downtime-extended-when-will-servers-be-back-v44-00-7-07-pm-et), [status.epicgames.com](https://status.epicgames.com/) |
| 00:37 (6.12.) | 18:37 | Ursprünglich geplantes Ende der Downtime (23:37 UTC). Frühere Meldungen nannten 18:30 ET | [nacionale (Serverstatus)](https://www.nacionale.com/en/articles/fortnite-server-status-when-are-servers-back-up-v44-00-infinite-downtime), [Beebom](https://beebom.com/fortnite-infinite-downtime-details-v44-00/) |
| **01:07 (6.12.)** | 19:07 | **Verlängertes Ende** (00:07 UTC), insgesamt 3,5 Stunden. Login-Warteschlange möglich, aber nicht bestätigt | [nacionale (Verlängerung)](https://www.nacionale.com/en/articles/fortnite-downtime-extended-when-will-servers-be-back-v44-00-7-07-pm-et) |

### 2.2 Spielerzahlen über den Tag

Ein stündlicher Verlauf war nicht abrufbar. Die folgenden Snapshots sind die verfügbaren Werte. Wo die Uhrzeit fehlt, habe ich die Reihenfolge aus dem Kontext erschlossen.

| Zeit (MEZ) | Online gesamt | In Matches | Battle Royale | Label | Quelle |
|---|---|---|---|---|---|
| ca. 01:00 (00:00 UTC, Zuordnung unsicher) | ca. 6,1 Mio. (24-Stunden-Hoch 6.113.600) | – | – | TRACKER (livecounts) | [livecounts.nl](https://livecounts.nl/fortnite-player-count/) |
| 17:27 bis 17:38 (Ausfall) | – | – | **mehr als 10 Mio.** | PRESSE (Beebom, Herkunft der Zahl unklar) | [Beebom (Ausfall)](https://beebom.com/fortnite-servers-face-massive-outage-ahead-of-chapter-ending-live-event/), [archyde](https://www.archyde.com/fortnite-servers-crash-under-10-million-players-ahead-of-out-of-time-live-event/) |
| vor dem Event, vermutlich gegen 17:30 bis 18:00 | 15.631.527 | 12.274.043 | – | TRACKER (Fortnite.GG) | [Techtroduce](https://www.techtroduce.com/fortnite-15-million-players-out-of-time-event) |
| ca. 18:00 | mehr als 16.000.000 | – | – | TRACKER (über HYPEX) | [HYPEX](https://x.com/HYPEX/status/2129256392506937658) |
| vor dem Event (nach 18:00) | 16.932.659 | mehr als 13,3 Mio. (Tageshoch bis dahin) | – | TRACKER (Fortnite.GG) | [egamersworld](https://egamersworld.com/fortnite/news/38972/fortnite-sets-new-player-count-record-with-nearly--Yd-Kik2BT) |
| während der Treasure Hours (17:20 bis 19:20) | ca. 18 Mio. | – | – | TRACKER (via PRESSE) | [Beebom (AMP-Fassung)](https://beebom.com/fortnite-breaks-all-time-player-count-during-treasure-hours/amp/). außerdem Polygon (nur in Sekundärquellen zitiert): "Treasure Hours had already drawn about 18 million" |
| Treasure Hours oder Eventbeginn (unklar) | ca. 19,3 Mio. | – | – | TRACKER (via PRESSE) | [Beebom](https://beebom.com/fortnite-breaks-all-time-player-count-during-treasure-hours/), [nacionale (Rekord)](https://www.nacionale.com/en/articles/how-many-people-played-fortnite-out-of-time-event-player-record), [suaralandak](https://www.suaralandak.co.id/en/fortnite-player-count-record) |
| **ca. 20:20** | **19.436.387 (Allzeit-Peak, laut Seite = Peak in Matches)** | ≈ derselbe Wert | – | TRACKER (Fortnite.GG) | [fortnite.gg](https://fortnite.gg/player-count), [Yahoo Tech](https://tech.yahoo.com/gaming/articles/fortnite-breaks-time-player-record-183334939.html) |
| 20:00 bis ca. 20:40 (Konzert) | **mehr als 18 Mio. gleichzeitig im Konzert** | – | – | **OFFIZIELL** | [Billboard](https://www.billboard.com/music/rb-hip-hop/drake-fortnite-concert-recap-highlights-1236396269/) |
| 21:37 bis 01:07 | 0 (Server wegen v44.00 offline) | 0 | 0 | OFFIZIELL (Statusseite via PRESSE) | [nacionale (Verlängerung)](https://www.nacionale.com/en/articles/fortnite-downtime-extended-when-will-servers-be-back-v44-00-7-07-pm-et) |
| unbekannt | 24-Stunden-Peak 12.374.103 "online" | – | – | TRACKER (FortniteTracker, Datum der Aufnahme unklar) | [fortnitetracker.com](https://fortnitetracker.com/fortnite/population) |

**Battle Royale am 5.12.:** Belegt ist nur "mehr als 10 Mio. gleichzeitig in BR" zum Zeitpunkt des Ausfalls (Beebom, ohne Quellenangabe). Eine SCHÄTZUNG: Der Token-Boost galt nur in BR-Runden. Nimmt man an, dass 75 bis 85 % der 12,3 bis 13,3 Mio. Spieler in Matches im BR waren, ergeben sich **10 bis 11,5 Mio. BR-Spieler während der Treasure Hours**. Zahlen zu Zero Build getrennt habe ich **nicht gefunden**.

**War es ein neuer Allzeitrekord?** Ja, in beiden Metriken (siehe 1.2): Epic offiziell mehr als 18 Mio. gegenüber zuvor 15,3 Mio., Fortnite.GG 19,44 Mio. gegenüber zuvor 14,34 Mio. Die Treasure Hours allein (ca. 16 bis 18 Mio.) übertrafen den Tracker-Rekord schon vor dem Konzert.

### 2.3 Ausfall und Warteschlange im Detail

- **Ungeplanter Ausfall:** 17:27 bis 17:38 MEZ, **11 Minuten**, betroffen waren Login und Matchmaking. Das entspricht 9 % der zweistündigen Treasure-Hours-Phase (SCHÄTZUNG).
  - Epic schrieb, man sei "aware players are having trouble logging into and matchmaking" ([nacionale (Ausfall)](https://www.nacionale.com/en/articles/is-fortnite-down-login-matchmaking-issues-december-5), [TalkEsport](https://www.talkesport.com/news/fortnite/fortnite-down-login-matchmaking-out-of-time/)).
  - Eine Ursache hat Epic nicht genannt. Dass die Last schuld war, ist naheliegend, aber unbestätigt.
  - **Widerspruch:** Eine Quelle nennt 38 Minuten. Diese Zahl gehört aber offenbar zu einem anderen Vorfall am 18.11.2026. Die 11 Minuten (Statusseite: 16:27 bis 11:38 ET = 16:38 UTC) passen in sich zusammen und sind glaubwürdiger.
  - Spieler forderten wegen des Ausfalls eine Verlängerung der Mini-Season. Eine Verlängerung ist nicht belegt.
- **Warteschlange am 5.12.:** Nicht belegt. Für die Zeit nach der v44.00-Downtime hat Epic eine Login-Queue nur als möglich angekündigt.
- **Geplante Downtime v44.00:** 21:37 MEZ (5.12.) bis 01:07 MEZ (6.12.), 3,5 Stunden. Sie wurde um 30 Minuten verlängert (OFFIZIELL laut Statusseite, über PRESSE).
- **Warteschlange zum Season-Start am 1.11.:** Spitze von **12 Minuten** bei ca. 4,5 Mio. gleichzeitigen Spielern (LEAK, Daten eines Fortnite-Bots) ([TheGamer](https://www.thegamer.com/fortnite-treasure-hunters-one-piece-season-queue-pirate-ship-tokens/), [CDKeyPrices](https://cdkeyprices.com/news/fortnite-treasure-hunters-pirate-shop-token-crashes-servers-with-4-5m-players)).

---

## 3. Spielerzahlen während der Mini-Season (1.11. bis 4.12.2026)

### 3.1 Tagespeaks

**Hinweis zur Metrik:** FN360 und livecounts.nl speichern nach eigener Angabe Epics 10-Minuten-Werte der **verbundenen** Spieler, gespeichert seit 14.10.2026. FortCharts zeigt Spieler **in Matches**. Die Werte stammen aus Cache-Snippets mit unterschiedlichem Stand. Die Tabelle ist deshalb lückenhaft, und ein vollständiger Datensatz für den 1. bis 30.11. war nicht abrufbar.

| Datum | Wochentag | Peak gesamt (online) | Peak in Matches | Peak BR | Label | Quelle |
|---|---|---|---|---|---|---|
| 1.11. | So | ca. 4,5 bis 5 Mio. | – | BR-Durchschnitt das Vierfache des Vormonats | LEAK / PRESSE | [TheGamer](https://www.thegamer.com/fortnite-treasure-hunters-one-piece-season-queue-pirate-ship-tokens/), [Shane the Gamer](https://www.shanethegamer.com/news/fortnites-pirate-shop-makes-the-item-shop-free-for-14-days-as-players-near-5-million/), [TechBriefly](https://techbriefly.com/2026/11/03/fortnite-player-counts-quadruple-after-one-piece-season/) |
| 7.11. | Sa | 8.254.546 | – | 4,47 Mio. | TRACKER | [fn360.gg](https://fn360.gg/stats), [turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count) |
| 11.11. | Mi | – | 3.132.744 | – | TRACKER (FortCharts) | [fortcharts.com](https://fortcharts.com/player-count) |
| 13.11. | Fr | – | 3.203.597 | – | TRACKER (FortCharts) | [fortcharts.com](https://fortcharts.com/player-count) |
| 14.11. (Treasure Hour) | Sa | 9.564.240 (Leaker: ca. 10 Mio.) | 7.284.780 | ca. 7 Mio. ("queuing into BR", LEAK) | TRACKER / LEAK | [fn360.gg](https://fn360.gg/stats), [fortcharts.com](https://fortcharts.com/player-count), [turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count), [esports.gg](https://esports.gg/guides/fortnite/fortnite-pirate-hour-explained/) |
| 15.11. | So | 6.009.925 | 4.437.357 | – | TRACKER | [fn360.gg](https://fn360.gg/stats), [fortcharts.com](https://fortcharts.com/player-count) |
| 16.11. | Mo | – | mind. 2.390.849 (Tag nicht vollständig erfasst) | – | TRACKER | [fortcharts.com](https://fortcharts.com/player-count) |
| 21.11. | Sa | 6.446.456 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 22.11. | So | 4.335.487 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 24.11. | Di | 2.864.233 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats), [livecounts.nl](https://livecounts.nl/fortnite-player-count/) |
| 25.11. | Mi | 3.154.951 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 26.11. | Do | 2.933.340 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 27.11. | Fr | 3.490.114 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 28.11. | Sa | 6.827.862 | 5.240.024 | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 29.11. | So | 4.995.142 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 30.11. | Mo | 2.762.303 | – | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| 4.12. | Fr | 6.107.278 | ca. 4,58 Mio. | – | TRACKER | [fn360.gg](https://fn360.gg/stats) |
| **5.12.** | **Sa** | **19.436.387** (Fortnite.GG) | 12,3 bis 13,3 Mio. vor dem Event | **mehr als 10 Mio.** | TRACKER / PRESSE | siehe Abschnitt 2 |

### 3.2 Kennzahlen (SCHÄTZUNG, Python)

- **Tagespeak gesamt**, 13 Tage mit Daten ohne den Launchtag: Median **5,0 Mio.**, Mittel 5,2 Mio., Spanne 2,8 bis 9,6 Mio.
- **Wochenmuster:**
  - Samstage (7., 14., 21., 28.11.): im Mittel **7,8 Mio.**
  - Montag bis Donnerstag: im Mittel **2,9 Mio.**
  - Die Samstagsspitzen hängen vermutlich mit Treasure Hours oder Token-Boosts zusammen. Für den 14.11. ist das belegt, für die anderen Samstage ist es eine Hypothese.
- **Anteil in Matches** am Gesamtpeak: 74 bis 79 %, recht stabil über beide Tracker.
- **BR-Anteil** am Gesamtpeak: 54 % am 7.11. (4,47 von 8,25 Mio.) und rund 70 % am 14.11. (Leaker: ca. 7 von ca. 10 Mio.).
- **Daraus geschätzte BR-Tagespeaks (SCHÄTZUNG):**
  - normaler Werktag: **ca. 1,5 bis 2 Mio.** (2,9 Mio. × 0,5 bis 0,7)
  - Median-Tag: **ca. 2,5 bis 3,5 Mio.**
  - Samstag oder Treasure Hour: **ca. 4 bis 7 Mio.**
  - 5.12.: **mehr als 10 Mio.**
- Der Peak am 5.12. war etwa **3,9-mal** so hoch wie der Median-Tagespeak der Season und **3,2-mal** so hoch wie am Vortag (4.12.).

**Achtung beim Vergleich mit dem 5.12.:** Die Season-Werte stammen von FN360 und livecounts. Der Wert vom 5.12. stammt von Fortnite.GG, und an einem gemeinsamen Tag konnte ich die Tracker nicht abgleichen. Das stabile Verhältnis "in Matches"/"online" (ca. 0,75 bis 0,79) spricht dafür, dass beide Tracker dieselbe Skala verwenden (Epic-API). Belegt ist das nicht.

---

## 4. Gleichzeitige Spieler und verschiedene Spieler (pro Tag bzw. in 2 Stunden)

### 4.1 Bekannte Verhältnisse

- Als offizieller Tageswert ist nur der **Epic-Rekord von 44,7 Mio. Spielern an einem Tag (4.11.2023)** belegt ([turbosmurfs.gg](https://turbosmurfs.gg/article/fortnite-player-count), [shanethegamer.com](https://www.shanethegamer.com/research/fortnite-player-count/)). Den Gleichzeitig-Peak desselben Tages konnte ich wegen des Suchbudgets nicht belegen. Ein direkt gemessenes Verhältnis DAU/Peak-CCU liegt deshalb **nicht** vor.
- Laut Turbosmurfs gibt es für 2026 bis zum 21.11. **keine** Epic-Angabe zu DAU oder MAU.
- **Rückrechnung zur Einordnung (SCHÄTZUNG):** 44,7 Mio. Spieler an einem Tag entsprächen bei r = 3 einem Peak von ca. 15 Mio. gleichzeitig, bei r = 4 ca. 11 Mio., bei r = 5 ca. 9 Mio.
- Die Tageskurve eines normalen Season-Tags (livecounts) reicht von 1,94 Mio. (Tief, 13:40 UTC) bis 6,11 Mio. (Hoch, 00:00 UTC). Das Tief liegt also bei etwa einem Drittel des Hochs. Daraus folgt ein Verhältnis Durchschnitt zu Peak von ca. 0,5 bis 0,65 (SCHÄTZUNG).

### 4.2 Modell (Python, siehe Skript Abschnitt 5)

**A) Verschiedene Spieler in einem Zeitfenster T**

Formel: N(T) ≈ CCU_avg × (1 + T/S)

- CCU_avg: durchschnittliche Zahl gleichzeitiger Spieler im Fenster
- S: mittlere Sessiondauer

Herleitung über Little's Law: Im Gleichgewicht kommen pro Minute CCU/S neue Spieler hinzu. Zu den CCU Spielern am Anfang kommen in T Minuten also CCU × T/S dazu.

| S \ T | 60 min | 120 min | 240 min | 24 h |
|---|---|---|---|---|
| 45 min | 2,33 | 3,67 | 6,33 | 33 |
| 60 min | 2,00 | 3,00 | 5,00 | 25 |
| 90 min | 1,67 | 2,33 | 3,67 | 17 |
| 120 min | 1,50 | 2,00 | 3,00 | 13 |
| 180 min | 1,33 | 1,67 | 2,33 | 9 |

Für ganze Tage überschätzt die Formel stark, weil Spieler mehrere Sessions pro Tag spielen und die Kurve nicht stationär ist. Für Tage gilt deshalb Ansatz B.

**Anwendung auf die finalen Treasure Hours** (T = 120 min, 17:20 bis 19:20 MEZ):

- **Alle Modi:** Mit CCU_avg von 16 bis 18 Mio. und S von 120 bis 180 min ergeben sich **ca. 27 bis 36 Mio.** verschiedene Spieler. Mit S = 60 min wären es bis zu 54 Mio. Das halte ich für unwahrscheinlich: Am letzten Boost-Tag blieben die meisten Spieler bis zum Konzert online, die Sessions waren also lang.
- **Nur Battle Royale** (für die Token-Schätzung): Bei einer BR-CCU von 10 bis 12 Mio. ergeben sich **ca. 17 Mio.** (niedrig: 10 Mio., S = 180), **ca. 22 Mio.** (mittel: 11 Mio., S = 120) bzw. **ca. 36 Mio.** (hoch: 12 Mio., S = 60). **Mein zentraler Wert ist ca. 20 bis 25 Mio.** verschiedene BR-Spieler in den zwei Stunden.

**B) Verschiedene Spieler pro Tag (DAU) aus dem Integral der Tageskurve**

Formel: DAU ≈ CCU_avg(Tag) × 24 h / Spielzeit pro Spieler und Tag

- **Normaler Season-Tag** (Peak 5 Mio., Durchschnitt/Peak 0,5 bis 0,6, Spielzeit 2 bis 3 h): DAU ≈ **20 bis 36 Mio.** Das entspricht **r = DAU/Peak-CCU ≈ 4 bis 7**.
- **5.12.2026**, stückweise nach UTC gerechnet:
  - 00:00 bis 16:00 UTC: im Mittel 4 bis 8 Mio. (ANNAHME)
  - 16:00 bis 20:37 UTC: im Mittel 15 bis 17,5 Mio. (gestützt auf die Snapshots)
  - 20:37 bis 24:00 UTC: 0 (Downtime)
  - Ergebnis: 133 bis 208 Mio. Spielerstunden, Durchschnitt/Peak 0,29 bis 0,45
  - Bei 2 bis 4 h Spielzeit pro Spieler: **DAU ca. 33 bis 104 Mio.**, zentral **ca. 55 bis 60 Mio.** (bei 3 h), **r ≈ 2,3 bis 3,6**
  - Das wäre **möglicherweise auch ein neuer Tagesrekord** gegenüber 44,7 Mio. (2023). Das ist eine reine SCHÄTZUNG mit großer Unsicherheit und von Epic nicht bestätigt.

**C) Faustregel (SCHÄTZUNG)**

- Normaler Tag: verschiedene Spieler pro Tag ≈ **4 bis 7 × Peak-CCU**
- Event-Tag mit spitzem Peak und Downtime: ≈ **2,5 bis 4 × Peak-CCU**
- 2-Stunden-Fenster: ≈ **1,7 bis 3 × mittlere CCU**, zentral ca. 2×

Annahmen, die ich **nicht** belegen konnte: Sessiondauer S, Spielzeit pro Spieler und Tag, Verhältnis Durchschnitt/Peak am 5.12. Die Spannen oben bilden diese Unsicherheit ab.

---

## 5. Kontext zum Token (nur am Rande, aus denselben Suchen)

- Laut [Wikipedia: Pirate Shop Token](https://en.wikipedia.org/wiki/Pirate_Shop_Token) liegt die Dropchance normal bei 1 zu 137.500 je Truhe, in den finalen zwei Stunden bei 1 zu 13.750 (10x). Laut [gameboost](https://gameboost.com/blog/fortnite-pirate-token) hat Epic **nie offizielle Dropchancen veröffentlicht**. Die Community schätzt teils 1 zu 700.000. Alle diese Werte sind LEAK bzw. Community-Schätzungen.
- Lobbys auf der Karte "Crossbones Isle" fassen 80 statt 100 Spieler (PRESSE; im Suchergebnis zum Season-Start genannt, die genaue Quelle ist nicht eindeutig: [esports.gg (Karte)](https://esports.gg/news/fortnite/fortnite-treasure-hunters-map/) oder [timesaver.gg (Karte)](https://timesaver.gg/blog/fortnite-treasure-hunters-map)). Das ist relevant, um aus der Spielerzahl die Zahl der Matches und Truhen zu schätzen.
