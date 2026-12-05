# Agent 4 – Roadmap bis Fensterende (Piraten-Token, Dezember 2026)

Stand: So, 06.12.2026, ca. 00:40 MEZ. Zeitrechnungen: `rechnungen/agent4_zeiten.py` (Python, zoneinfo).

## 0. Methodik und Grenzen (bitte zuerst lesen)

- **Nur WebSearch, nur Zusammenfassungen.** WebFetch kam an keine Quelle heran (DNS-Sperre für x.com, fortnite.gg, fortnite.com, vice.com, fortnitetracker.com). Alle Angaben stammen daher aus den Zusammenfassungen der Suchtreffer, nicht aus den Originalseiten selbst.
- **Suchbudget erschöpft.** Nach ca. 35 eigenen Suchen war das gemeinsame Websuch-Budget aller Agents in diesem Durchlauf aufgebraucht (Limit 200). **Nicht mehr recherchiert** werden konnten:
  - Shop-Leaks für 9.–20.12. mit genauen Tagen
  - Leaks zu 2027
  - Aibo-, Cardamom- und SpongeBob-Sidekick im Detail
  - Mein-MMO und GameStar
  - Ob die LEGO-, Festival- und Auto-Items mit dem Token geholt werden können

  Diese Lücken sind unten als solche markiert. Für eine Nachrecherche den Agent in einer neuen Runde erneut starten.
- **Labels:**
  - OFFIZIELL = Epic-Primärquelle oder Partner-Ankündigung
  - TRACKER = Shop- oder Datentracker
  - LEAK = Dataminer oder Leak-Account
  - PRESSE = Gaming-News ohne Epic-Primärquelle
  - SCHÄTZUNG = eigene Ableitung
- **Datumsangaben in Leak-Listen** (FNLK, ShiinaBR & Co.) beziehen sich auf den **UTC-Shop-Tag**. „Dec 6“ heißt also: Shop ab **So 06.12. 01:00 MEZ** (= 05.12. 19:00 ET).

---

## 1. Grundtakt: Shop-Reset, Downtime v44.00, Fenster

| Punkt | Wert (MEZ) | Label | Quelle (Datum) |
|---|---|---|---|
| Täglicher Shop-Reset | **01:00 MEZ** (00:00 UTC; im Sommer 02:00 MESZ) | PRESSE (mehrere übereinstimmend) | [allthings.how](https://allthings.how/fortnite-item-shop-reset-time-daily-refresh-in-your-time-zone/), [beebom](https://beebom.com/what-time-does-the-fortnite-item-shop-change), [esports.net](https://www.esports.net/news/fortnite/fortnite-item-shop-change-time/) (2026) |
| Out of Time (Chapter-7-Finale) | Sa 05.12. **20:00**, Pre-Show 19:20 | OFFIZIELL (Epic-News, nur per Suchtreffer gesehen) | [fortnite.com/news/out-of-time…](https://www.fortnite.com/news/out-of-time-chapter-finale-event-or-december-5) (Ende Nov./Anfang Dez. 2026) |
| v44.00-Wartung (Fortnite Infinite) | Sa 05.12. **21:37** bis So 06.12. **01:07** (20:37–00:07 UTC) | OFFIZIELL (Epic-Statusseite, zitiert) | [status.epicgames.com](https://status.epicgames.com/); zitiert bei [sureno.ai](https://sureno.ai/news/2026-12-05/fortnite-downtime-when-servers-will-be-back-up-for-new-season) und [nacionale.com](https://www.nacionale.com/en/articles/fortnite-downtime-extended-when-will-servers-be-back-v44-00-7-07-pm-et) (05.12.2026) |
| Widerspruch Wartungsende | Frühere Angabe: Ende 00:37 MEZ (6:37 PM ET), später auf 01:07 MEZ verlängert | PRESSE | [nacionale.com](https://www.nacionale.com/en/articles/fortnite-server-status-when-are-servers-back-up-v44-00-infinite-downtime) (05.12.) – die Epic-Statusseite hat Vorrang |
| v44.00-Patch-Notes | Fortnite Infinite S1, Karte Barrier Bay, First-Person-Modus, Sprite-Filter, Wunschliste | OFFIZIELL | [communities.epicgames.com v44.00](https://communities.epicgames.com/thread/v44-00-fortnite-infinite-update-notes/iN80), [dev.epicgames.com 44.00](https://dev.epicgames.com/documentation/fortnite/44-00-fortnite-ecosystem-updates-and-release-notes) (05.12.2026) |
| Token aktiviert | Sa 05.12. 19:25 MEZ | Nutzerangabe | – |
| **Fensterende, Variante A** (14 × 24 h) | **Sa 19.12.2026, 19:25 MEZ** | SCHÄTZUNG (Rechnung) | agent4_zeiten.py |
| **Fensterende, Variante B** (globale Kappung, wird von einem anderen Agenten geprüft) | 16.12. 00:59 MEZ (bei „15.12. 23:59 UTC“) bis 17.12. 05:59 MEZ (bei „16.12. 23:59 ET“) | SCHÄTZUNG | Konfliktquellen: 15.12. laut [claimcodes.gg](https://claimcodes.gg/blog/fortnite-pirate-shop/), 16.12. laut [gamesradar](https://www.gamesradar.com/games/fortnite/fortnite-pirate-shop-token/) (Nov. 2026) |

**Abgleich mit Agent 1** (`recherche/agent1_regeln_fristen.md`, nur gelesen):
- „15.12.“ ist laut Ingame-Screenshot die **Aktivierungsfrist**: „Dec 15, 6 PM GMT-6“ = Mi 16.12. 01:00 MEZ. Ein Fensterende ist das nicht.
- Eine Kappung (Variante B) hält Agent 1 für **unwahrscheinlich**. Variante A ist am wahrscheinlichsten.
- Als **konservative Planung** empfiehlt Agent 1 trotzdem, die wichtigsten Claims bis **Sa 19.12. 01:00 MEZ** erledigt zu haben (Szenario C: 14 Shop-Tage).
- Dieser Bericht behält Variante B als Sicherheitsnetz bei, gewichtet sie aber niedriger.

**Wichtig zum Start des Fensters:** Zwischen Aktivierung (19:25) und Wartungsbeginn (21:37) lagen nur rund 2 Stunden mit dem Shop vom 05.12. Die Server sollen um **01:07 MEZ** zurück sein, also ungefähr zeitgleich mit dem Shop-Reset für den 06.12. (01:00).

**Rechnung Variante A:**
- Das Fenster berührt **15 Shop-Rotationen**:
  - 05.12.: nur 5 h 35 min (davon gut 3 h Downtime)
  - 06.–18.12.: 13 volle Tage
  - 19.12.: 18 h 25 min (01:00–19:25 MEZ)
- Der Shop vom 20.12. (ab 01:00 MEZ) liegt **außerhalb**.
- Bei Variante B fallen **2,5 bis 3,8 Tage** weg. Damit **fällt Winterfest (Leak: 17.12.) komplett aus dem Fenster**.

---

## 2. Shop-Termine 06.12.–20.12.2026 (plus Ausblick)

### 2a. Datierte Einträge

| Shop-Tag (ab 01:00 MEZ) | Item | Details | Label | Quelle (Datum) | Vertrauen |
|---|---|---|---|---|---|
| seit 13.11., **bis 12.12.** | **Lil Uzi Vert** (Icon) | 2 Outfits je 1.500 V-Bucks, Bundle 3.200, **3 Jam-Tracks** | TRACKER/PRESSE | [itemshop.gg](https://itemshop.gg/news/lil-uzi-vert-reaches-the-fortnite-item-shop-for-the-first-time-two-outfits-a-3-200-v-bucks-bundle-and-three-jam-tracks-until-december-12) (Nov. 2026), [beebom](https://beebom.com/how-to-get-lil-uzi-vert-skin-fortnite/) | hoch |
| seit 27./28.11.; Ende 04.12. **oder 09.12.?** | **Doki Doki Literature Club** (Monika, Sayori, Yuri, Natsuki) | je 1.200 V-Bucks, Dreier-Bundle 1.800 | PRESSE; Verlängerung bis 9.12. nur LEAK | [gamersheroes](https://www.gamersheroes.com/gaming-news/doki-doki-literature-club-x-fortnite-outfits-live/), [noisypixel](https://noisypixel.net/doki-doki-literature-club-fortnite-crossover/) (27.11.2026); „4. → 9.“ laut einer Leak-Notiz, nicht bestätigt | mittel/niedrig |
| 02.12. (evtl. noch im Shop) | Hoshimachi Suisei (hololive), Bak Locker Bundle | – | LEAK | [FNLK 2128261710041567396](https://x.com/FortniteFNLK/status/2128261710041567396) (ca. 03.12.) | mittel |
| **05.12. nach Downtime / 06.12.** | **Drake (= „Captain X“)** | 2 Bundles, 3 Outfits (Stile Iceman / For All The Dogs / Views), Mikrofon-Instrument, Jam-Track, Emote, Spitzhacke; Preise unbekannt | LEAK (ShiinaBR) + PRESSE | [FN_Assist via ShiinaBR](https://x.com/FN_Assist/status/2129306595494383926) (05.12.), [theclick.gg](https://www.theclick.gg/fortnite-drake-skins/), [fortnitetools](https://www.fortnitetools.com/leaks/fortnite-drake-captain-x), [beebom](https://beebom.com/fortnite-captain-x-unmasked-as-drake-during-concert-live-event/) (05.12.) | mittel–hoch |
| **05.12./06.12.** | **The Elf on the Shelf – Scout Elf (Sidekick)** | anpassbar (Geschlecht, Hautton), dazu Spitzhacke und Emote; Preis unbestätigt (Schätzung 1.200–1.500) | OFFIZIELL (Partner Lumistella) / PRESSE | [GameSpot](https://www.gamespot.com/articles/elf-on-a-shelf-is-about-to-make-fortnite-a-little-jollier/), [Bleeding Cool](https://bleedingcool.com/games/elf-on-the-shelf-is-coming-to-fortnite-as-a-sidekick/), [playday.one](https://playday.one/2026/12/03/the-elf-on-the-shelf-arrives-in-fortnite-this-week/) (03.12.) | hoch (Datum), niedrig (Preis) |
| **06.12.** | **hololive: Shirakami Fubuki & Usada Pekora** | Outfits plus **4 Jam-Tracks** (u. a. „Say! Fanfare!“, „Peko Random Brain!“); Teaser der VTuberinnen am 02.12. | LEAK (Shop-Plan) + Teaser | [FNLK 2128965829450690713](https://x.com/FortniteFNLK/status/2128965829450690713) (ca. 05.12.), [fortnitetools](https://www.fortnitetools.com/leaks/hololive-fubuki-pekora-fortnite-collab), [theclick.gg](https://www.theclick.gg/fortnite-hololive-bundle/) | mittel–hoch |
| 05.–07.12. (Twitch) | **Gilded Buccaneer Jones** – gratis per Twitch-Drops | Drops 05.12. 15:00 bis **07.12. 15:00 MEZ**; nicht über den Token, aber kostenlos | LEAK (Skin-Name) + PRESSE (Zeitraum) | [FNLK](https://x.com/FortniteFNLK/status/2128965829450690713), [fixgamingchannel](https://www.fixgamingchannel.com/fortnite-live-event-time-out-of-time/) (Dez. 2026) | mittel |
| **07.12.** | **Chill Vibez Pack** (Rückkehr nach rund 1.000 Tagen) | **Starterpaket mit Echtgeld-Preis (inkl. 600 V-Bucks)**, daher **voraussichtlich nicht über den Token** | LEAK | [Threads rinoa_snow](https://www.threads.com/@rinoa_snow/post/Dgd7jTSkZRx/upcoming-fortnite-shops-dec-elf-on-the-shelf-dec-fubuki-pekora-dec-chill-vibez/), [FNLK](https://x.com/FortniteFNLK/status/2128567672677769620) (ca. 04.12.) | mittel |
| **08.12.** | **Game of Thrones** (Skin ohne Namen) + **Direwolf Pup (Sidekick)** | Direwolf Pup: 1.500 V-Bucks, 6 Stile (Ghost, Summer, Shaggydog, Lady, Nymeria, Grey Wind), bisher nur 22.–29.08.2026 im Shop. Das GoT-Set „Ice and Fire“ (Jon Snow, Daenerys, Night King, Gleiter Drogon 1.200, Bundle 4.000) gibt es seit März 2026 | LEAK | [FNLK](https://x.com/FortniteFNLK/status/2128965829450690713), [Threads](https://www.threads.com/@rinoa_snow/post/Dgd7jTSkZRx/upcoming-fortnite-shops-dec-elf-on-the-shelf-dec-fubuki-pekora-dec-chill-vibez/); Hintergrund: [Fortnite-Wiki Direwolf Pup](https://fortnite.weirdgloop.org/w/Direwolf_Pup), [beebom](https://beebom.com/how-to-get-direwolf-pup-sidekick-in-fortnite/), [GameRant GoT](https://gamerant.com/fortnite-game-of-thrones-skins-vbucks-prices-how-to-get/) | mittel |
| 09.12.–16.12. | **Keine datierten Leaks gefunden** (Suchbudget erschöpft) | – | – | – | – |
| **17.12.** | **Winterfest 2026 + v44.10** (Shop mit Weihnachts-Items) | siehe Abschnitt 3 | LEAK + PRESSE (Epic-Forumspost) | siehe Abschnitt 3 | mittel |
| um den 17./18.12. | **Avengers: Doomsday** – weitere Shop-Skins? | Cyclops (James-Marsden-Optik) bestätigt, aber Bezugsweg offen; Doctor Doom und Gambit-Karten nur geleakt. Kinostart laut Disney-Planung **18.12.2026** (Vorwissen, nicht live geprüft) | PRESSE (Cyclops) / LEAK (Doom) / SCHÄTZUNG (Termin) | [GameSpot](https://www.gamespot.com/articles/everything-new-in-fortnite-infinite-chapter-8/), [happygamer](https://happygamer.com/fortnite-avengers-doomsday-doctor-doom-skin-leak-191098/), [Docky](https://x.com/iamdocky/status/2128966387368403253) (05.12.) | niedrig–mittel |

### 2b. Undatierte Dezember-Leaks (können an jedem Tag kommen, auch nach dem Fenster)

FNLK nennt nur „December“:
- Hello Neighbor
- Metal Sonic (zuvor für November geleakt und nicht erschienen)
- Ken Karson
- League of Legends
- Night Lotus
- **Porsche 911 Turbo (Rocket-League-Karosserie)**

Label: LEAK, Vertrauen niedrig. Ein Kommentator unter dem Post merkt an, dass nur rund 10 von 97 Einträgen ein konkretes Datum haben.

Quelle: [FNLK 2128261710041567396](https://x.com/FortniteFNLK/status/2128261710041567396) (ca. 03.12.).

Docky erwartet zu v44.00 außerdem einen neuen Peely-Skin und einen Brite-Bomber-Skin. Diese stecken wahrscheinlich im Battle Pass (Peely Warden / Brite Warden): [Docky](https://x.com/iamdocky/status/2128966387368403253).

### 2c. Nach Kategorie

- **Sidekicks:**
  - Scout Elf (seit 05./06.12.)
  - Direwolf Pup (08.12., Leak)
  - Details in Abschnitt 4
- **Autos / Rocket League:**
  - Porsche 911 Turbo (Dezember, undatiert, LEAK).
  - Ob Karosserien mit dem Token gehen, ist **unklar**. [claimcodes.gg](https://claimcodes.gg/blog/fortnite-pirate-shop/) zählt Shop-Karosserien dazu, andere Quellen nennen sie gar nicht.
  - Empfehlung: eine vorhandene Karosserie testweise „kaufen“ und schauen, ob 0 V-Bucks angezeigt werden.
- **LEGO:**
  - Neuer LEGO-Pass ab 05./06.12. (LEAK, [FNLK](https://x.com/FortniteFNLK/status/2128965829450690713), [Docky](https://x.com/iamdocky/status/2128966387368403253)).
  - Pässe sind vermutlich wie der Battle Pass ausgeschlossen (SCHÄTZUNG).
  - LEGO-Stile hängen an den Outfits (Hintergrundwissen).
- **Musik / Jam-Tracks:**
  - Drake (Jam-Track und Mikrofon)
  - hololive (4 Jam-Tracks)
  - Lil Uzi Vert (3 Jam-Tracks, bis 12.12.)
  - Am 04.12. lagen insgesamt **131 Jam-Tracks** im Shop: [FireMonkey](https://x.com/FireMonkey/status/2128640679287152724) (TRACKER, 04.12.).
  - Jam-Tracks rotieren meist langsam. Trotzdem früh holen, falls Variante B gilt.
- **Rückkehrer:**
  - Chill Vibez: Echtgeld, vermutlich nicht über den Token
  - Game of Thrones / Direwolf Pup (08.12.)
  - DDLC: evtl. noch bis 09.12.
  - Winterfest-Klassiker: SCHÄTZUNG, keine Namen geleakt
  - SpongeBob-Sidekick (1.800 V-Bucks) war laut [ofzenandcomputing](https://www.ofzenandcomputing.com/all-fortnite-sidekicks-list/) zu Winterfest 2025 im Shop (20.12.2025). Eine Rückkehr zu Winterfest 2026 ist möglich (SCHÄTZUNG, niedrig).
- **Shop-Größe als Orientierung (TRACKER):**
  - 04.12.: 288 Angebote (61 neu, 57 „verlassen bald“), Gesamtwert 350.800 V-Bucks ([FireMonkey](https://x.com/FireMonkey/status/2128640679287152724))
  - 02.12.: 344 Angebote ([FireMonkey](https://x.com/FireMonkey/status/2127916062876565942))

---

## 3. Updates, Season und Events

| Thema | Stand | Label | Quelle |
|---|---|---|---|
| Neue Season nach Treasure Hunters | **Fortnite Infinite (= Chapter 8) Season 1**, gestartet mit v44.00 am 05./06.12.2026: Karte Barrier Bay, „Infinite“-Runs, First-Person-Modus (Zero Build) | OFFIZIELL (Patch-Notes) + PRESSE | [Epic v44.00](https://communities.epicgames.com/thread/v44-00-fortnite-infinite-update-notes/iN80), [GameSpot](https://www.gamespot.com/articles/everything-new-in-fortnite-infinite-chapter-8/) |
| Battle Pass Infinite S1 (**nicht** per Token) | Rosie (Stufe 1), Aria und Asher (10), Brite Warden und Peely Warden (35), **Shakira** und Vexx (60), **Doomsday Thor** (85) | PRESSE (beruft sich auf Epic) | [VICE](https://www.vice.com/en/article/fortnite-infinite-season-1-battle-pass-skins-and-styles/), [Destructoid](https://www.destructoid.com/all-fortnite-infinite-chapter-8-battle-pass-skins/) (05.12.) |
| **v44.10** | **Do 17.12.2026** (Ziel laut Epic-Staff-Forumspost) | PRESSE mit Verweis auf Epic | [unplayed.gg](https://unplayed.gg/blog/fortnite-winterfest-2026), [swikblog](https://swikblog.com/fortnite-winterfest-2026-release-date/) (Nov. 2026) |
| Widerspruch v44.10 | Ältere Roadmap (Trello, Anfang 2026) nennt **10.12.** als letztes Update des Jahres | PRESSE (alt) | [t-minuscountdown](https://www.t-minuscountdown.com/fortnite-roadmap/), [beebom](https://beebom.com/fortnite-roadmap-2026/amp/) |
| Bewertung | Der 17.12. ist glaubwürdiger: Die alte Roadmap stammt aus der Zeit vor der Chapter-Verschiebung (28.11. → 05.12.). Der 17.12. passt zum Wochenrhythmus nach dem 05.12. und wird von Forumspost und HYPEX gestützt. | SCHÄTZUNG | – |
| Downtime v44.10 | **Nicht veröffentlicht.** Typisches Epic-Muster: Beginn 4 AM ET = **10:00 MEZ**, Dauer 2–4 h | SCHÄTZUNG | agent4_zeiten.py |
| **Winterfest 2026** | **17.12.2026 bis 07.01.2027**. HYPEX meldete am 05.11. „in Playtesting“. Lobby-Leak: verschneite Hütte | LEAK (HYPEX, ShiinaBR) | [esportnow.gg](https://esportnow.gg/games/news/fortnite-winterfest-2026-start-date-free-presents-leaks), [gamsgo](https://www.gamsgo.com/blog/fortnite-winterfest-2026), [theclick.gg Lobby](https://www.theclick.gg/fortnite-winterfest-2026-lobby/) (Nov. 2026) |
| Winterfest-Geschenke | **2 Gratis-Skins** (Namen nicht geleakt), 2 Spitzhacken (Kollab), 2 Rücken-Accessoires, 1 Kondensstreifen, 1 Emoji. Zum Vergleich 2025: Glacial Dummy und Cheeks | LEAK (Belohnungen können sich ändern) | [esportnow.gg](https://esportnow.gg/games/news/fortnite-winterfest-2026-start-date-free-presents-leaks), [unplayed.gg](https://unplayed.gg/blog/fortnite-winterfest-2026) |
| Live-Events | Out of Time am 05.12. 20:00 MEZ (vorbei; Enthüllung Drake = Captain X). Silvester-Countdown-Event in der Vergangenheit jährlich | OFFIZIELL (Out of Time) / SCHÄTZUNG (Silvester) | [fortnite.com](https://www.fortnite.com/news/out-of-time-chapter-finale-event-or-december-5) |
| Hotfixes v44.0x | Keine Daten gefunden. Meist ohne Downtime | SCHÄTZUNG | – |

---

## 4. Sidekicks

### Token-Regel

- **Überwiegend berichtet: nur 1 Gratis-Sidekick** pro Token-Aktivierung, und zwar einer, den man noch nicht besitzt.
  - Quellen: [fortnitetools](https://www.fortnitetools.com/guides/how-to/how-to-get-pirate-shop-access-fortnite), [gamingroute](https://gamingroute.com/fortnite-pirate-shop-access/)
  - [islanddispatch](https://islanddispatch.co.uk/articles/fortnite-pirate-shop-token-how-to-get/) hat die eigene Angabe „1 Kopie jedes Sidekicks“ später auf den Ingame-Text korrigiert.
- **Gegenposition:** [VICE](https://www.vice.com/en/article/fortnite-pirate-shop-token-how-to-get/) schreibt „one copy of each eligible Sidekick“.
- **Bewertung:** Die 1-Sidekick-Regel ist besser belegt (mehrere Quellen, Korrektur anhand des Ingame-Texts). Label: PRESSE, Vertrauen mittel–hoch.
- **Vor der Entscheidung den Ingame-Text auf dem Piraten-Shop-Bildschirm prüfen.**

### Kandidaten im Fenster

| Sidekick | Verfügbar | Preis (V-Bucks) | Seltenheit / Rückkehr | Label |
|---|---|---|---|---|
| **Scout Elf** (Elf on the Shelf) | ab 05./06.12. | unbestätigt (Schätzung 1.200–1.500) | Neu, saisonale Lizenz. Rückkehr realistisch nur zur Weihnachtszeit, also eher selten. Anpassbar | PRESSE ([GameSpot](https://www.gamespot.com/articles/elf-on-a-shelf-is-about-to-make-fortnite-a-little-jollier/)) |
| **Direwolf Pup** (Game of Thrones) | **08.12.** (Leak) | 1.500 (laut Mehrheit der Quellen; 2 nennen 1.200) | Bisher nur 1 Woche im August. Kehrt laut Leak zurück, also ist eine weitere Rückkehr später wahrscheinlich. 6 Stile | LEAK + PRESSE ([Fortnite-Wiki](https://fortnite.weirdgloop.org/w/Direwolf_Pup)) |
| SpongeBob SquarePants | **nicht bestätigt**; Winterfest-Rückkehr möglich | 1.800 (teuerster) | In einer Tierlist auf S-Rang; 2025 im Winterfest-Shop | SCHÄTZUNG ([ofzenandcomputing](https://www.ofzenandcomputing.com/all-fortnite-sidekicks-list/), [esports.net Tierlist JP](https://www.esports.net/jp/wiki/guides/fortnite-sidekicks-tier-list/)) |
| Wulfric, Aibo (09.11.), Cardamom (22.11.), Kitsune, Doggo Jr., Spike … | nur, wenn sie zufällig rotieren | 1.200–1.500 | Wulfric 1.200 ([fortnite.com](https://www.fortnite.com/item-shop/sidekicks/wulfric-216cfc63), OFFIZIELL), zuletzt am 27.10. gesehen | TRACKER/PRESSE |
| Peels, Ice Prince | nur über den Battle Pass, **nicht per Token** | – | – | PRESSE ([esports.net Tierlist](https://www.esports.net/wiki/guides/fortnite-sidekicks-tier-list)) |

Sidekicks kosten im Shop meist 1.000–1.800 V-Bucks. Den Sidekick „Dane“ besitzt jeder gratis ([esports.gg-Liste](https://esports.gg/news/fortnite/all-fortnite-sidekicks-list/)). Absatz- oder Popularitätszahlen veröffentlicht niemand. Rankings sind subjektiv.

### Empfehlung (SCHÄTZUNG)

1. **Wichtigste Regel: der Sidekick, den der Nutzer selbst am liebsten hat.**
2. Bei Gleichstand: höchster Preis und geringste Rückkehrchance.
3. **Nicht sofort am 06.12. festlegen**, außer der Scout Elf ist klarer Favorit. **Bis zum 08.12. 01:00 MEZ warten** und sehen, ob Direwolf Pup tatsächlich erscheint.
4. **Direwolf Pup** ist die bessere Wahl, wenn er kommt und gefällt:
   - mit 1.500 V-Bucks höchster bestätigter Preis
   - 6 Stile
   - starke, langlebige Marke
   - nur kurze Shop-Fenster
5. **Scout Elf** ist der „Seltenheits-Tipp“: saisonal, Rückkehr nur einmal im Jahr. Aber der Preis ist unbekannt, und er ist sehr weihnachtlich.
6. Auf eine **SpongeBob-Rückkehr** (1.800 V-Bucks) **nur in Variante A spekulieren**, also wenn Winterfest am 17.12. noch im Fenster liegt. Und nur, wenn bis dahin nichts Besseres kam. Das ist riskant, weil diese Rückkehr nicht geleakt ist.
7. **Spätester Entscheidungstermin:**
   - Variante A: Sa **19.12., ca. 19:00 MEZ**
   - Variante B: **15.12. abends** (vor 00:59 MEZ am 16.12.)
8. **Achtung:** Jeder Sidekick ist nur an den Tagen holbar, an denen er im Shop liegt.

---

## 5. Tagesplan

Grundregel:
- Der Token schaltet **nur frei, was gerade im Shop liegt**. Was rotiert, ist weg, bis es irgendwann zurückkommt.
- Deshalb **jeden Tag nach 01:00 MEZ einloggen** (oder bis zum nächsten Reset um 00:59 MEZ) und **alles Gewünschte sofort holen**. Besonders Items mit dem Hinweis „Verlässt den Shop bald“.
- Holen kostet nichts, und geholte Items bleiben dauerhaft im Account. Lieber großzügig holen.

| Datum | Tag | Erwartet (Shop ab 01:00 MEZ) | Prio | Label | Hinweis |
|---|---|---|---|---|---|
| 06.12. | So | Drake-Bundles, hololive Fubuki/Pekora + 4 Jam-Tracks, Scout Elf (Sidekick), **Lil Uzi Vert (letzte Gelegenheit vor dem 12.12.)**, evtl. DDLC/Suisei, neue Infinite-Shop-Tabs; Twitch-Drop Gilded Buccaneer Jones bis Mo 15:00 | ★★★ | LEAK/PRESSE | **Unbedingt einloggen** (ab ca. 01:07 MEZ wieder online). Lil Uzi und Jam-Tracks sofort holen |
| 07.12. | Mo | Chill Vibez Pack (Echtgeld, vermutlich nicht per Token), normale Rotation | ★★ | LEAK | Einloggen, Rotation prüfen |
| 08.12. | Di | **Game of Thrones + Direwolf Pup (Sidekick)** | ★★★ | LEAK | **Unbedingt einloggen**, Sidekick-Entscheidung |
| 09.12. | Mi | evtl. letzter DDLC-Tag (unbestätigt) | ★★ | LEAK (niedrig) | Einloggen |
| 10.12. | Do | keine Leaks (alte Roadmap nannte ein Update am 10.12., gilt als überholt) | ★★ | SCHÄTZUNG | Einloggen |
| 11.12. | Fr | keine Leaks; Lil Uzi spätestens jetzt holen | ★★ | TRACKER | Einloggen |
| 12.12. | Sa | Lil Uzi verlässt den Shop; Wochenend-Rotation | ★★ | TRACKER | Einloggen |
| 13.12. | So | keine Leaks | ★★ | – | Einloggen |
| 14.12. | Mo | keine Leaks | ★★ | – | Einloggen |
| 15.12. | Di | **Variante B: möglicherweise letzter Tag** | ★★★ (B) / ★★ (A) | SCHÄTZUNG | **Unbedingt einloggen**; bei Variante B alles holen, Sidekick wählen |
| 16.12. | Mi | Tag vor v44.10; bei Variante B evtl. schon ab 00:59–05:59 MEZ zu | ★★ | SCHÄTZUNG | Einloggen |
| 17.12. | Do | **Winterfest-Shop + v44.10** (Downtime vermutlich ca. 10:00–14:00 MEZ, Schätzung); Gratis-Geschenke | ★★★ | LEAK/PRESSE | **Unbedingt einloggen**, am besten vor 10:00 oder nach der Downtime |
| 18.12. | Fr | Kinostart Avengers: Doomsday (Vorwissen); mögliche Marvel-Shop-Items | ★★★ | SCHÄTZUNG | **Unbedingt einloggen** |
| 19.12. | Sa | **Letzter Tag (Variante A)**: Shop 01:00–**19:25 MEZ** | ★★★ | SCHÄTZUNG (Rechnung) | **Bis ca. 19:00 MEZ alles holen**; der Ingame-Timer gilt |
| 20.12. | So | außerhalb des Fensters | – | – | – |

**Letzter Tag, genau:**
- Variante A: Ende **Sa 19.12.2026, 19:25 MEZ**. Der Shop vom 20.12. (ab 01:00 MEZ) ist nicht mehr erreichbar.
- Variante B: je nach Auslegung **Mi 16.12. 00:59/01:00 MEZ** bis **Do 17.12. 05:59 MEZ**.
- **Puffer einplanen:** Server-Störungen, Login-Warteschlangen, Patch-Downtimes.
- **Der Countdown im Spiel ist maßgeblich.**

---

## 6. Nach dem Fenster / Tipp für die 2027-Aktivierung (1.1.–15.12.2027 laut Nutzer)

| Thema | Erwartung | Label |
|---|---|---|
| Winterfest-Rest | 20.12.2026 bis 07.01.2027: Weihnachts- und Silvester-Shops liegen **außerhalb** von Variante A | LEAK (Zeitraum) |
| Undatierte Dez.-Leaks | Hello Neighbor, Metal Sonic, Ken Karson, League of Legends, Night Lotus, Porsche 911: können nach dem 19.12. kommen | LEAK (niedrig) |
| Infinite Season 2 | Kein Leak gefunden (Suchbudget). Historisch dauert Season 1 eines Kapitels etwa 2,5–3,5 Monate, also **Start ca. Ende Feb./März 2027** | SCHÄTZUNG (niedrig) |
| Weitere Saisonstarts 2027 | Historisches Muster: etwa Juni, August, Mini-Season ca. 1.11., neues Kapitel ca. Anfang Dez. 2027 | SCHÄTZUNG (niedrig) |
| Kollab-Kandidaten 2027 (Kinokalender laut Vorwissen bis Mitte 2026, **nicht live geprüft**, keine Fortnite-Ankündigung) | Star Wars: Starfighter (28.05.2027), Shrek 5 (30.06.2027), Spider-Man: Beyond the Spider-Verse (Juni 2027), The Batman Part II (01.10.2027), **Avengers: Secret Wars (17.12.2027)** | SCHÄTZUNG (niedrig) |
| Wiederkehrende Großevents | Star-Wars-Event um den 4. Mai, Sommer-Event, **Fortnitemares (Oktober, viele Kollabs)**, Winterfest Mitte Dezember | SCHÄTZUNG (mittel; Muster der Vorjahre) |

### Tipp 2027 (SCHÄTZUNG)

1. **Nicht am 01.01. aktivieren.** Nach Neujahr ist der Shop eher ruhig, man bekäme nur das Winterfest-Ende bis 07.01.
2. **Die Aktivierung auf eine Woche mit gebündelten Kollab-Leaks legen.** Kandidaten:
   - Start einer neuen Season
   - Fortnitemares (Oktober)
   - Winterfest 2027
3. **Winterfest 2027 nur nach Prüfung der Variante B:**
   - Wenn **keine** globale Kappung gilt, deckt eine Aktivierung am 13.–15.12.2027 Winterfest-Start und Weihnachts-Shops bis ca. 29.12. ab.
   - Wenn **doch eine Kappung** gilt (analog „bis 15.12.“), **spätestens am 01.12.2027 aktivieren**, damit die vollen 14 Tage nutzbar sind.
4. **Vor der Aktivierung** 1–2 Wochen lang Leaks verfolgen: HYPEX, ShiinaBR, iFireMonkey, Fortnite.GG-Roadmap.

---

## 7. Offene Punkte / Glaubwürdigkeit

- **Shop-Leaks ab dem 09.12.** und **Leaks zu 2027** sind wegen des erschöpften Suchbudgets nicht recherchiert.
- **Echtgeld-Angebote** (Starterpakete wie Chill Vibez, Crew, V-Bucks-Pakete) und **Pässe** (Battle Pass, LEGO-Pass, Festival-Pass) sind laut mehreren Guides ausgeschlossen oder vermutlich ausgeschlossen:
  - [gamingroute](https://gamingroute.com/fortnite-pirate-shop-access/)
  - [dotesports](https://dotesports.com/fortnite/guides/fortnite-pirate-shop-access-free-skins)
- **FNLK** ist ein Fan-Account. Die genau datierten Einträge (05.–08.12.) wurden durch Threads-Posts und Presseberichte gestützt. Undatierte Einträge sind schwach belegt.
- **Epic-Primärquellen** (fortnite.com, Statusseite, Patch-Notes) waren nur über Suchtreffer sichtbar, nicht im Volltext.
