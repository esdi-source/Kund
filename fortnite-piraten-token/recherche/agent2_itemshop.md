# Agent 2 – Item-Shop-Daten (Pirate Shop Access / Piraten-Token)

**Stand:** 06.12.2026, ca. 00:40 MEZ (= 05.12.2026, 23:40 UTC)
**Rechnungen:** `/home/user/Kund/fortnite-piraten-token/rechnungen/agent2_shop.py`
**Daten:** `rechnungen/daten/agent2_rohdaten_websearch.json`, `rechnungen/daten/agent2_ergebnisse.json`
**Fakten-JSON:** `recherche/agent2_fakten.json` (30 Fakten, Prognose, 34 Tageszeilen)

Labels: OFFIZIELL (Epic) · TRACKER (fndb.gg, itemshop.gg, pirateshoptoken.org, metabot.gg …) · LEAK · PRESSE · SCHÄTZUNG (eigene Rechnung)

---

## 0. Wichtige Einschränkung der Datenlage

- **Kein Direktabruf möglich:** fortnite-api.com, fortnite.gg und epicgames.com waren in dieser Sitzung gesperrt (WebFetch `ENOTFOUND`; das Netzwerk lässt nur Paket-Registries zu). Deshalb gibt es **keine selbst gezählten API-Rohdaten** (kein `/v2/shop`-JSON, keine eigene Kategoriezählung). Alle Tageswerte stammen aus **WebSearch-Auszügen** der Tracker-Seiten. Sie sind mit Quelle in `rechnungen/daten/agent2_rohdaten_websearch.json` abgelegt.
- **Suchkontingent erschöpft:** Nach etwa 15 Suchen war das gemeinsame Websuche-Kontingent dieser Sitzung (200 Suchen für alle Agenten) aufgebraucht. Es fehlen deshalb: die Shop-Tage 3. und 4.12., die Tageswerte für August bis Oktober 2026, die Kategorien-Aufschlüsselung (Spitzhacken, Gleiter, Emotes …) sowie die Zahl neu rotierter Items pro Tag. Für diese Größe gibt es nur einen einzigen Datenpunkt (1.12.).
- **Für eine echte Zählung** müssen `fortnite-api.com` (und ggf. `fortnite.gg`) in den Netzwerkeinstellungen der Umgebung erlaubt werden. Danach kann `agent2_shop.py` um einen Abruf von `/v2/shop` erweitert werden.

---

## 1. Shop-Reset-Zeit (deutsche Zeit)

| Aussage | Wert | Label | Quelle |
|---|---|---|---|
| Item Shop und Webshop aktualisieren sich „around 0:00 AM GMT“; die lokale Zeit steht im Shop unter „About Shop“ | 00:00 GMT/UTC | OFFIZIELL | [Epic Help: When does Fortnite's Item Shop refresh?](https://www.epicgames.com/help/en-US/c-202300000001636/c-202300000001721/a202300000017505?lang=en-US) (nur Suchauszug, Seite gesperrt) |
| Tracker: Rotation 00:00 UTC; Angebote laufen „23:59 UTC“ aus | 00:00 UTC | TRACKER/PRESSE | [fndb.gg History](https://fndb.gg/item-shop/history/), [Gaming Route Boundless](https://gamingroute.com/fortnite-boundless-skins), [Gaming Route Kicks](https://gamingroute.com/fortnite-get-your-kicks-shoes) |
| Umrechnung (Python, zoneinfo) | **Winter: 01:00 MEZ**, **Sommer: 02:00 MESZ** (z. B. 6.12.2026 01:00 MEZ; 1.7.2027 02:00 MESZ; ab 29.3.2027 02:00 MESZ) | SCHÄTZUNG | eigene Rechnung |
| Zusätzliche Updates im Tagesverlauf | **nicht belegt**: keine Quelle gefunden, weder dafür noch dagegen | – | Datenlücke |

Widerspruch: Ein älterer Shacknews-Artikel nennt 5 pm PT / 8 pm ET. Das entspricht 00:00 UTC nur während der US-Sommerzeit, ist also kein echter Widerspruch. Laut Suchzusammenfassung verwechselt der Artikel den Shop-Reset außerdem teilweise mit dem Reset der täglichen Aufträge. Glaubwürdiger sind die Epic-Hilfeseite und die übereinstimmenden Tracker.

**Folge für den Nutzer:** Ein Shop-Tag läuft im Winter von **01:00 MEZ bis 00:59 MEZ** des Folgetags. Was ein Tracker mit „leaves Dec 7, 23:59 UTC“ angibt, ist bis **8.12., 00:59 MEZ** verfügbar.

---

## 2. Echte Shop-Daten (November/Dezember 2026)

### 2.1 Angebote pro Tag (fndb.gg, TRACKER)

Quelle: [fndb.gg Item Shop History](https://fndb.gg/item-shop/history/) (November), Einzelseiten [1.12.](https://fndb.gg/item-shop/2026-12-01/), [2.12.](https://fndb.gg/item-shop/2026-12-02/), [5.12.](https://fndb.gg/item-shop/)

| Tag | Offers | Tag | Offers | Tag | Offers |
|---|---|---|---|---|---|
| 1.11. | 277 | 11.11. | 338 | 21.11. | 367 |
| 2.11. | 312 | 12.11. | 309 | 22.11. | 400 |
| 3.11. | 326 | 13.11. | 323 | 23.11. | 467 |
| 4.11. | 350 | 14.11. | 318 | 24.11. | 490 |
| 5.11. | 348 | 15.11. | 313 | 25.11. | 496 |
| 6.11. | 360 | 16.11. | 328 | 26.11. | 550 |
| 7.11. | 348 | 17.11. | 374 | 27.11. | 541 |
| 8.11. | 334 | 18.11. | 411 | 28.11. | **559** |
| 9.11. | 326 | 19.11. | 425 | 29.11. | 539 |
| 10.11. | 336 | 20.11. | 468 | 30.11. | 497 |
| **1.12.** | **468** | **2.12.** | **474** | 3./4.12. | *fehlt* |
| **5.12.** | **414** | | | | |

Auswertung (SCHÄTZUNG, berechnet in `agent2_shop.py`):
- November: **Mittel 394 Offers/Tag**, Median 355, Spanne 277–559, Summe 11.830.
- 1.–16.11.: Ø 328 Offers/Tag. 17.–30.11. (Black-Friday-Phase): Ø 470 Offers/Tag.
- Die letzten 12 erfassten Tage (22.11.–5.12., ohne 3./4.12.) liegen bei Ø 491. Seit der Spitze am 28.11. sinkt der Wert, am 5.12. lag er bei 414.
- Netto-Änderung zum Vortag: im Mittel ±24 Offers.
- Laut fndb.gg-Kalender lag die Spanne seit Beginn der Tagesarchivierung (5.8.2026) bei etwa **254–559 Offers/Tag** (TRACKER, [Kalender](https://fndb.gg/item-shop/calendar/)).

### 2.2 Offers vs. Einzel-Cosmetics, Rotation, Neuheiten

| Aussage | Wert | Label | Quelle |
|---|---|---|---|
| 1.12.: 468 Offers, aber 509 Cosmetics, weil Bundles mehrere Cosmetics enthalten | 1,09 Cosmetics je Offer | TRACKER | [fndb.gg 1.12.](https://fndb.gg/item-shop/2026-12-01/) |
| 1.12.: neue Items gegenüber dem Vortag | **166 von 473 = 35 %** | TRACKER | [itemshop.gg Tracker](https://itemshop.gg/fortnite/tracker) |
| 1.12.: Items erstmals im Shop („first-ever“) | **0** | TRACKER | [fndb.gg 1.12.](https://fndb.gg/item-shop/2026-12-01/) |
| 1.12.: Rückkehrer nach 30+ Tagen | **0** (alles, was zurückkam, war im letzten Monat schon da) | TRACKER | ebd. |
| 1.12.: Preisspanne | 200 bis 4.500 V-Bucks | TRACKER | ebd. |
| 5.12.: Rückkehrer nach langer Pause | z. B. Crazy Feet, Snow Sniper; neu: Olivia-Rodrigo-Jam-Track | TRACKER | [fndb.gg heute](https://fndb.gg/item-shop/) |

Für einen Großteil der Tage war die Zahl neuer Items gegenüber dem Vortag nicht abrufbar (Datenlücke). Aus dem 14-Tage-Wert und dem Tageswert zweier unabhängiger Bewertungs-Tracker ergibt sich jedoch eine fast identische **wertgewichtete Netto-Neu-Quote**: Der 14-Tage-Wert ist bei itemshop.gg 3,26-mal so hoch wie der Tageswert, bei fortnitenews 3,25-mal. Das entspricht einer Netto-Neu-Quote von **≈ 0,17 pro Tag** (≈ 0,23 ohne die weitgehend statischen Jam Tracks; SCHÄTZUNG).

### 2.3 Kategorien (Skins vs. Rest)

| Datum | Befund | Label | Quelle |
|---|---|---|---|
| 5.12. | **77 Skins** im Shop (u. a. Monika, Natsuki, Sayori, Yuri, Ramona Flowers) | TRACKER | [metabot.gg](https://metabot.gg/en/fortnite/skins) |
| 5.12. | 385 zählbare Offers, davon Jam Tracks für 65.000 V-Bucks, also ca. **130 Jam Tracks** bei 500 V-Bucks je Track | TRACKER + SCHÄTZUNG | [pirateshoptoken.org](https://pirateshoptoken.org/pirate-token-worth/) |
| 5.12. (Näherung) | Jam Tracks ≈ 34 % · Skins ≈ 20 % · Rest ≈ 46 % (≈ 178 Offers: Spitzhacken, Rücken-Accessoires, Gleiter, Emotes, Wraps, Schuhe, Autoteile, LEGO-Kits, Sidekicks, Bundles) | SCHÄTZUNG | eigene Rechnung |
| 26.7. | 336 Items, davon 41 Outfits (12 %; 19 % ohne Musik), 26 Bundles, 123 Musik-Tracks (37 %), 6 Auto-Karosserien, 140 sonstige | PRESSE | [allthings.how](https://allthings.how/fortnite-item-shop-today/) (Datum laut Suchauszug, unsicher) |

Eine feinere Aufschlüsselung nach Spitzhacken, Gleitern, Emotes usw. war nicht abrufbar. pirateshoptoken.org speichert eine solche Aufschlüsselung pro Tag, der Suchauszug enthielt sie aber nicht.

### 2.4 Tageswerte und Durchschnittspreise

| Datum | Tageswert Shop | Label | Quelle |
|---|---|---|---|
| ~7.11. | 205.800 V-Bucks (fortnitenews-Zählung) | PRESSE | [fortnitenews.com](https://fortnitenews.com/how-much-is-fortnites-pirate-shop-token-worth-every-two-weeks-since-2017-priced/) |
| 7.11. | 248.900 | TRACKER | [HonestGamers](https://www.honestgamers.com/pirateshoptoken/searching-pirate-shop-token-should-not-lead-you-generator-trap), zitiert pirateshoptoken.org |
| 9.11. | 239.800 | TRACKER | ebd. |
| 21.11. | 249.600 (184.600 ohne Jam Tracks) | TRACKER | [pirateshoptoken.org Item Shop](https://pirateshoptoken.org/item-shop/) |
| 26.11. | **408.000** (Spitzentag) | TRACKER | [pirateshoptoken.org Worth](https://pirateshoptoken.org/pirate-token-worth/) |
| 5.12. | **297.900** (232.900 ohne Jam Tracks) | TRACKER | [pirateshoptoken.org](https://pirateshoptoken.org/) |
| 5.12. | **255.000** | TRACKER | [itemshop.gg Pirate Token](https://itemshop.gg/fortnite/pirate-token) |

**Widerspruch 5.12.:** 297.900 (pirateshoptoken.org) gegenüber 255.000 (itemshop.gg). Beide Tracker zählen anders, etwa bei Bundles, Duplikaten und Jam Tracks. pirateshoptoken.org legt seine Quelle offen (fortnite-api.com, Deduplizierung), die Methodik von itemshop.gg ist nicht einsehbar. Beide sind gleich glaubwürdig, deshalb wird die Spanne angegeben.

**Durchschnittspreise (SCHÄTZUNG):**
- pro zählbarem Offer am 5.12.: **774 V-Bucks** (297.900 / 385). **Ohne Jam Tracks: 913 V-Bucks** (232.900 / 255).
- Variante mit dem itemshop.gg-Wert geteilt durch die fndb-Offers: 616 V-Bucks (andere Zählweise).
- pro Skin (Einzelpreis, Stichprobe 4./5.12.: 9× Boundless à 1.800, Cap'n Hatsune Miku 1.500, Scorpius Operative 800): **≈ 1.370 V-Bucks** (Preisstufen ungewichtet) bzw. 1.680 (gewichtet). Die Stichprobe ist sehr klein, das Vertrauen niedrig.
- Bundles separat: z. B. Winter-Legends-Bundle (Alpine Lexa/Chilly) 2.200 statt 4.500 V-Bucks ([fortnite.com](https://www.fortnite.com/item-shop) / [itemshop.gg](https://itemshop.gg/fortnite)); teuerstes Offer am 1.12.: 4.500 V-Bucks.

### 2.5 Veröffentlichte 14-Tage-Bewertungen

| Aussage | Wert | Label | Quelle |
|---|---|---|---|
| Token am 5.12. aktiviert, 14 Tage | **≈ 831.000 V-Bucks (≈ 9.338 USD)** | TRACKER | [itemshop.gg](https://itemshop.gg/fortnite/pirate-token) |
| Projektion bei Aktivierung am 15.12. | ≈ 939.000 | TRACKER | ebd. |
| Bester 14-Tage-Zeitraum bisher | **970.700** (20.11.–3.12.2026) | TRACKER | ebd. |
| Aktivierung zum Artikelzeitpunkt (~Anfang Nov.) | ≈ 668.000 (≈ 7.500 USD) | PRESSE | [fortnitenews.com](https://fortnitenews.com/how-much-is-fortnites-pirate-shop-token-worth-every-two-weeks-since-2017-priced/), [X/@FortniteBR](https://x.com/FortniteBR/status/2119023537008574714) |
| Bester Zeitraum laut fortnitenews | 785.000 (23.4.–6.5.2026); Backtest März–Okt. 2026 Ø ±8 % | PRESSE | ebd. |
| Aktivierung am 15.12. in 3 von 5 Jahren besser als jedes frühere Datum (Ausnahmen 2023, 2025: Ende November besser) | – | PRESSE | ebd. |

Die Rekorde 785.000 und 970.700 widersprechen sich nicht. fortnitenews stammt aus der Zeit vor der Black-Friday-Phase, itemshop.gg schließt diese Phase ein, und beide zählen nach eigener Methodik.

---

## 3. Fenster des Nutzers – Shop-Tage genau gezählt

Annahme Szenario A: 14 × 24 h ab 5.12.2026, 19:25 MEZ, also bis **19.12.2026, 19:25 MEZ** (Prüfung durch einen anderen Agenten).

| Shop-Tag (UTC-Datum) | verfügbar (MEZ) | Stunden |
|---|---|---|
| 5.12. (angebrochen) | 5.12. 19:25 – 6.12. 01:00 | 5,6 |
| 6.12. … 18.12. | jeweils 01:00 – 01:00 | 13 × 24 |
| 19.12. (angebrochen) | 19.12. 01:00 – 19:25 | 18,4 |

**Ergebnis (SCHÄTZUNG):** **14 Resets** im Fenster (6.–19.12., jeweils 01:00 MEZ), **15 verschiedene Shop-Tage** (13 volle und 2 angebrochene). Weil der Inhalt eines Shop-Tags während des ganzen Tages gleich bleibt, zählen auch die angebrochenen Tage voll, sofern der Nutzer in diesen Stunden online geht.

Varianten bei globaler Kappung:
- **B:** Ende 15.12. 23:59 UTC (= 16.12. 01:00 MEZ): 11 Shop-Tage (5.–15.12.), 10 Resets.
- **C:** Ende 15.12. 00:00 MEZ: 10 Shop-Tage (5.–14.12.; der 14.12. nur 23 h), 9 Resets.

---

## 4. Prognose (SCHÄTZUNG)

**Modell** (`agent2_shop.py`, Abschnitt 5):
- verschiedene Items = J + j·(D−1) + (N−J)·(1+(D−1)·r)
- Skins = S·(1+(D−1)·r)
- Wert = 65.000 + j·(D−1)·500 + W·(1+(D−1)·r_wert)
- D ist die Zahl der Shop-Tage im Fenster. Jam Tracks werden als weitgehend statischer Pool behandelt.

| Parameter | niedrig | mittel | hoch | Herkunft |
|---|---|---|---|---|
| N Offers/Tag | 385 | 414 | 491 | pirateshoptoken 5.12. / fndb 5.12. / fndb Ø 22.11.–5.12. |
| J Jam Tracks | 130 | 130 | 130 | 65.000 / 500 (5.12.) |
| j neue Jam Tracks/Tag | 1 | 2 | 3 | Annahme (keine Daten) |
| r Netto-Neu-Quote (Items) | 0,18 | 0,23 | 0,28 | Obergrenze 0,35 (itemshop.gg 1.12.); ≈ 0,23 aus den Tracker-Werten |
| r_wert (Wert) | 0,18 | 0,23 | 0,25 | hoch begrenzt, damit der Rekord von 970.700 nicht unplausibel übertroffen wird |
| S Skins/Tag | 55 | 70 | 80 | 77 am 5.12. (metabot), 41 am 26.7. (allthings) |
| Ø Einzelpreis Skin | 1.200 | 1.400 | 1.600 | Stichprobe 4./5.12. |
| W Tageswert ohne Jam Tracks | 170.000 | 190.000 | 215.000 | itemshop.gg 255.000 − 65.000; pirateshoptoken 232.900 |

**Kalibrierung:** Das Mittel-Szenario ergibt mit D = 14 einen Wert von 836.000 V-Bucks. itemshop.gg nennt 831.000 für 14 Tage ab 5.12., die Abweichung liegt bei 0,6 %.

### Szenario A – 14 × 24 h (15 Shop-Tage, bis 19.12. 19:25 MEZ)

| | niedrig | **mittel** | hoch |
|---|---|---|---|
| verschiedene Items (Offers) | 1.040 | **1.360** | 1.950 |
| davon ohne Jam Tracks | 900 | **1.200** | 1.780 |
| verschiedene Skins | 190 | **295** | 390 |
| Wert der Skins (Einzelpreis) | 232.000 | **414.000** | 630.000 V-Bucks |
| **Gesamtwert** | **670.000** | **881.000** | **1.054.000 V-Bucks** |
| Gesamtwert ohne Jam Tracks | 598.000 | 802.000 | 968.000 |
| USD-Orientierung (11,24 USD je 1.000 V-Bucks; untere Grenze 7,20) | 7.530 (4.820) | **9.900** (6.340) | 11.840 (7.590) |

Gegenprobe über den Tracker: 831.000 (itemshop.gg, 14 Shop-Tage) plus geschätzte Neuzugänge am 19.12. von etwa 44.700 ergeben **≈ 876.000 V-Bucks**. Das passt zum Mittel-Szenario.

### Szenario B – Kappung Ende 15.12. UTC (11 Shop-Tage)

Items 850 / **1.090** / 1.530 · Skins 155 / **230** / 305 · Wert **546.000 / 702.000 / 832.000 V-Bucks** (≈ 6.140 / 7.890 / 9.350 USD)

### Szenario C – Kappung 15.12. 00:00 MEZ (10 Shop-Tage)

Items 810 / **1.020** / 1.430 · Skins 145 / **215** / 280 · Wert **515.000 / 657.000 / 777.000 V-Bucks**

**Wichtige Annahmen:**
1. Gezählt wird jedes Item einmal, auch wenn es mehrere Tage im Shop ist.
2. Bundle-Werte werden über die Tageswerte der Tracker eingerechnet; die Tracker deduplizieren unterschiedlich.
3. Das Shop-Niveau bleibt etwa beim Stand vom 5.12. Mitte bis Ende Dezember könnten Feiertags- oder Winter-Inhalte den Shop wieder vergrößern; darauf deutet die itemshop.gg-Projektion für eine Aktivierung am 15.12. von 939.000 hin.
4. Echtgeld-Angebote, Geschenke, Battle Pass und ähnliches sind ausgeschlossen (siehe Token-Regeln; Prüfung durch einen anderen Agenten).
5. Alle Werte gelten nur, wenn der Nutzer an jedem Shop-Tag mindestens einmal einlöst.

---

## 5. Shop-Inhalt seit Aktivierung

### Shop 5.12.2026 (live von 5.12. 01:00 bis 6.12. 01:00 MEZ, für den Nutzer 5,6 h nutzbar)

- **Umfang:** 414 Offers (fndb.gg) bzw. 385 zählbare Offers (pirateshoptoken.org) · 77 Skins (metabot.gg) · ca. 130 Jam Tracks (SCHÄTZUNG).
- **Wert:** 297.900 V-Bucks (pirateshoptoken.org; 232.900 ohne Jam Tracks) bzw. 255.000 V-Bucks (itemshop.gg). Beide Werte sind TRACKER-Angaben.
- **Auffällige Skins und Kollaborationen** (TRACKER/PRESSE):
  - **Lionel Messi**-Outfit und GOATed Glaive, letzter Tag ([fndb.gg](https://fndb.gg/item-shop/)).
  - **Boundless:** 9 Legendary-Outfits à 1.800 V-Bucks plus Wrap für 500; verfügbar bis 7.12. 23:59 UTC = 8.12. 00:59 MEZ ([Gaming Route](https://gamingroute.com/fortnite-boundless-skins)).
  - **Winter Legends:** Alpine Lexa, Chilly, Sleetskull; Bundle 2.200 statt 4.500 V-Bucks ([fnbr.co](https://fnbr.co/shop/december-5-2026), [itemshop.gg](https://itemshop.gg/fortnite)).
  - **One Piece**, u. a. Tony Tony Chopper ([fnbr.co](https://fnbr.co/shop/december-5-2026)).
  - **Hatsune Miku:** Cap'n Hatsune Miku für 1.500 V-Bucks ([fnbr.co](https://fnbr.co/shop/december-5-2026)).
  - **Doki Doki Literature Club** (Monika, Natsuki, Sayori, Yuri) und **Ramona Flowers** (Scott Pilgrim) ([metabot.gg](https://metabot.gg/en/fortnite/skins)).
  - **Get Your Kicks:** 12 Schuhe zu 600–1.200 V-Bucks; 8 davon bis 6.12. 23:59 UTC, 4 bis 8.12. ([Gaming Route](https://gamingroute.com/fortnite-get-your-kicks-shoes)).
  - **Comebacks:** Crazy Feet, Snow Sniper. **Neu:** Olivia-Rodrigo-Jam-Track ([fndb.gg](https://fndb.gg/item-shop/)).
- **LEAK** (nicht bestätigt, ob tatsächlich im Shop): Drake-Skin und -Emote sowie Elf-on-the-Shelf-Sidekick für den 5.12. ([FNLK](https://x.com/FortniteFNLK/status/2128965829450690713)).

### Shop 6.12.2026

Zum Recherchezeitpunkt (00:40 MEZ) **noch nicht live**; der Reset folgt um 01:00 MEZ. Deshalb gibt es keine Tracker-Daten.
- **LEAK:** Shirakami Fubuki und Usada Pekora (hololive) für den 6.12., ein Game-of-Thrones-Skin für den 8.12. ([FNLK](https://x.com/FortniteFNLK/status/2128567672677769620)). Das Vertrauen ist niedrig, weil sich die Termine zwischen den Leak-Posts teils unterscheiden.
- **Sicher** (laut Ablaufzeiten der Tracker) bleiben am 6.12.: Boundless (9 Outfits) und mindestens 8 + 4 Get-Your-Kicks-Schuhe.

**Gesamtwert seit Aktivierung:** Bisher ist nur der Shop vom 5.12. bekannt: **255.000–297.900 V-Bucks** (TRACKER).

---

## 6. Datenlücken und Empfehlungen

1. Keine API-Rohdaten (fortnite-api.com, fortnite.gg und epicgames.com gesperrt). Mit Freigabe von `fortnite-api.com` kann täglich `/v2/shop` gezogen und exakt gezählt werden: neue Items, Kategorien, Einzelpreise, Bundles.
2. Für 3./4.12. und August bis Oktober 2026 fehlen Tageswerte. Die Netto-Neu-Quote pro Tag beruht nur auf einem Datenpunkt (1.12.) und der Ableitung aus den Tracker-Bewertungen.
3. Eine Kategorien-Aufschlüsselung liegt nur für den 26.7. (allthings.how) und als Näherung für den 5.12. vor.
4. Ob es Shop-Updates im Tagesverlauf gibt, ist nicht belegt.
5. Der Skin-Durchschnittspreis beruht auf einer Stichprobe von 11 Outfits.
