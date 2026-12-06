# Agent 6: Wie viele Accounts haben den Piraten-Token?

**Projekt:** Fortnite "Pirate Shop Access" (Piraten-Token), Mini-Season "Treasure Hunters" (1.11. bis 5.12.2026)
**Stand:** 6.12.2026, ca. 00:35 MEZ
**Rechnungen:** `/home/user/Kund/fortnite-piraten-token/rechnungen/agent6_modell.py`, parametrisiert, mit `modell(params)` und Monte Carlo
**Ergebnisse:** `/home/user/Kund/fortnite-piraten-token/rechnungen/agent6_ergebnisse.json`
**Fakten-JSON:** `/home/user/Kund/fortnite-piraten-token/recherche/agent6_fakten.json`

**Labels:** OFFIZIELL = Epic · TRACKER = Fortnite.GG, FN360, Chest-Tracker · LEAK = Insider (HYPEX) · PRESSE = Medien und Guides · SCHÄTZUNG = eigene Annahme oder Rechnung

---

## 0. Kurzfazit

- **Gesamt (1.11. bis 5.12.2026):** Rund **0,7 Mio. Accounts** haben den Token bekommen (Monte Carlo P50 **673.000**). Die Spanne P10 bis P90 reicht von **376.000 bis 1,2 Mio.** (SCHÄTZUNG)
- **Nur die finalen 10x-Stunden** (5.12., 17:20 bis 19:20 MEZ): rund **170.000 bis 180.000** (P50 173.000), Spanne P10 bis P90 **97.000 bis 308.000**. Das ist etwa ein Viertel aller Token-Besitzer (SCHÄTZUNG).
- **Den größten Anteil liefern die ~800 normalen Stunden** (P50 ca. 420.000 Empfänger). Pro Minute brachte die Finalphase 10x Quote × ~8x Spieler × 2x Kistenrate, also ungefähr **160-mal so viele Token** wie eine normale Minute. Das Finale dauerte aber nur 2 Stunden (SCHÄTZUNG).
- **Nutzer-Rechnung (1,2 Mio. allein im Finale):** Die Arithmetik stimmt fast. Exakt sind es 1,15 Mio., weil 1−(1−p)^n gilt und nicht n·p. Die Annahmen sind aber zu hoch, vor allem **35 Kisten pro 10 Min. pro Spieler** und **alle in vollen 4er-Squads**. Korrigiert ergeben sich **ca. 180.000** (Spanne ca. 100.000 bis 310.000), also etwa **ein Sechstel**.
- **Größte Unsicherheit:** die durchschnittliche Kistenrate pro Spieler. Weder Epic noch Tracker veröffentlichen sie für die Gesamtbevölkerung. Die Spielerzahlen sind dank Agent 5 deutlich besser abgesichert.

---

## 1. Einschränkungen der Recherche

- **WebFetch war blockiert** für vice.com, thegamer.com, esports.gg, epicgames.com und en.wikipedia.org ("ENOTFOUND", Netzwerk-Allowlist der Sitzung). Alle Angaben stammen deshalb aus WebSearch-Ergebnissen, also aus Snippets und Zusammenfassungen. Für eine direkte Prüfung müssten diese Domains in den Netzwerkeinstellungen freigegeben werden.
- **Suchbudget erschöpft:** Das gemeinsame Limit von 200 WebSearch-Aufrufen pro Turn wurde während meiner Recherche erreicht. Nicht mehr prüfbar waren:
  - Herkunft und Methode von Beeboms 1:700.000-Angabe
  - weitere Streamer-Kistenraten
  - die Gesamtzahl der Kisten pro Match auf Crossbones Isle
  - eventuelle Presseschätzungen nach dem Finale

  Eine Folgenachricht oder ein höheres `CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION` würde weitere Suchen erlauben.
- **Spielerzahlen** habe ich aus dem Bericht von Agent 5 übernommen (`agent5_spieler.md`): Tagespeaks der Season, BR-Anteile, Verlauf am 5.12. und Ausfall von 11 Minuten. **Drop-Regeln** habe ich mit Agent 1 abgeglichen (`agent1_fakten.json`, D01 bis D18).

---

## 2. Modell

### 2.1 Formel

Für jede Phase *i* (normal, 8 Samstags-Sessions, 4.12., Finale):

```
Kisten_i      = N_i × (c_i / 10) × T_i × s_i
Funde_i       = Kisten_i × p_basis × mult_i
Empfänger_i   = Funde_i × m_squad
m_squad       = Σ_Modus Anteil_Modus × (1 + (k_Modus − 1) × f_bleib)
Halter        = U × (1 − (1 + λ/κ)^(−κ)),   λ = Σ Empfänger / U      (Sättigung, Gamma-Poisson)
Gesamt        = Halter_vor_Finale + Halter_Finale × (1 − Überlapp)
```

| Symbol | Bedeutung |
|---|---|
| N_i | Ø **gleichzeitige** Spieler in token-fähigen BR-Modi (Build und Zero Build, inkl. Lobby- und Queue-Zeit) |
| c_i | Kisten **pro Spieler** pro 10 Minuten Gesamtzeit (inkl. Lobby, Bus, Queue) |
| T_i | Dauer in Minuten |
| s_i | Serverfaktor |
| p_basis | 1/137.500 |
| mult_i | Treasure-Hours-Multiplikator |
| m_squad | Ø Zahl der Empfänger pro Fund: Finder plus Teammitglieder, die noch im Match sind |
| U | Zahl verschiedener Accounts |
| κ | Ungleichverteilung (klein = wenige Vielspieler öffnen viele Kisten) |

### 2.2 Kisten pro Spieler und Kisten pro Team, sauber getrennt

- **Kisten werden pro Spieler gezählt.** Jede geöffnete Kiste ist genau ein Zufallswurf mit p. Teammitglieder plündern dieselben Orte und teilen sich also das Kistenangebot. Das steckt im Durchschnittswert c und wird **nicht** mit der Teamgröße multipliziert.
- **Die Team-Teilung wirkt nur auf die Empfänger.** Ein Fund geht an alle Teammitglieder im selben Match (PRESSE: games.gg, GamingBible, The Click, Game Rant). Deshalb gilt Empfänger = Funde × m_squad.
- **Gleichwertige Sicht pro Spieler:** Die Chance eines Spielers ist P = 1 − exp(−k × c × t × p), weil sein Team k × c × t Kisten öffnet. Pro Spieler gerechnet ergibt sich dieselbe Erwartung wie mit Funde × m_squad.
- **Häufiger Fehler:** Wer "35 Kisten pro 10 Min." von einem **Team-Zähler** abliest (wie vermutlich bei Typical Gamer, siehe 3.2) und dann noch × 4 rechnet, zählt doppelt.

### 2.3 Zeitfenster (Zeiten in MEZ, umgerechnet mit zoneinfo)

| Phase | Zeit (MEZ) | Dauer | Token-Multiplikator | Label |
|---|---|---|---|---|
| Normal | 1.11. (Start 09:00 ET angenommen) bis 5.12. 19:20, ohne Boost-Fenster | 47.960 min (799 h) | 1,0 | OFFIZIELL (1:137.500), Startzeit SCHÄTZUNG |
| Sa-Treasure-Hours, Nachmittag | 7., 14., 21., 28.11., je 20:00 bis 22:00 | 4 × 120 min | 1,5 | OFFIZIELL (1,5x Standard) |
| Sa-Treasure-Hours, Abend | 8., 15., 22., 29.11., je 03:00 bis 05:00 | 4 × 120 min | 1,5 oder 2,0 (7.11. und 14.11. je 50 %, 21.11. 70 % für 2x; 28.11. 1,5) | PRESSE, widersprüchlich |
| Überraschungs-Boost | Sa 5.12., 00:00 bis 03:00 (Fr 18 bis 21 Uhr ET) | 180 min | 3,0 | PRESSE / LEAK |
| **Finale** | **Sa 5.12., 17:20 bis 19:20** | **120 min** | **10,0 (1:13.750)** | PRESSE (zitiert Epic) |

Ende der Drops: Mit der Pre-Show von Out of Time schlossen um 19:20 MEZ die BR-Playlists (OFFIZIELL laut fortnite.com, über Agent 1 D11).

---

## 3. Eingangswerte mit Labels und Quellen

### 3.1 Drop-Raten und Boosts

| Wert | Zahl | Label | Quelle |
|---|---|---|---|
| Basisquote pro Kiste | 1:137.500 | OFFIZIELL | [Fortnite Status (X)](https://x.com/FortniteStatus/status/2119202610322227327), [Epic-Hilfe](https://www.epicgames.com/help/c-34254770/c-33726977/what-are-the-drop-rates-of-treasure-in-chests-in-fortnite-battle-royale-s-pirate-treasure-event-a14361627), [TheGamer](https://www.thegamer.com/fortnite-officially-reveals-pirate-shop-access-drop-rates/) |
| Treasure-Hours-Standard | 1,5x (1:91.667) | OFFIZIELL | wie oben. Epic: "may be higher in future Treasure Hours" |
| 2x-Sessions | 7.11. und 21.11. abends (2x) | PRESSE | [Vice (21.11.)](https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-treasure-hours-november-21/), [Pocket Tactics](https://www.pockettactics.com/fortnite/treasure-tracker). Agent 1 D04 hält für den 7.11. 1,5x für wahrscheinlicher |
| 4.12. Überraschung | 3x, 3 h | PRESSE / LEAK | [Vice](https://www.vice.com/en/article/fortnite-treasure-hours-december-4-pirate-token/), [HYPEX](https://x.com/HYPEX/status/2128915981011685686) |
| Finale 5.12. | 10x = 1:13.750, 2 h | PRESSE | [Vice](https://www.vice.com/en/article/fortnite-pirate-token-drop-rate-final-treasure-hours/), [Vice (2 h)](https://www.vice.com/en/article/fortnite-final-treasure-hours-two-hours-pirate-token/), [esports.gg](https://esports.gg/news/fortnite/fortnite-special-treasure-hour-odds/), [HYPEX](https://x.com/HYPEX/status/2127949226533679352) |
| Community-Quote | 1:700.000 (unbelegt, überholt) | SCHÄTZUNG (Community) | [Two Minute Drill](https://two-minute-drill.com/wiki/fortnite/token-chance) |

**Zur Nutzerquote 1:13.750:** Sie ist exakt 1:137.500 × 10, also die Rate der finalen 10x-Stunden. Sie ist **nicht** die normale Quote.

### 3.2 Kisten pro Match und pro Minute

| Datenpunkt | Wert | Label | Quelle | Bewertung |
|---|---|---|---|---|
| FCHQ-Tracker, Ø | 21,2 Kisten pro Match. Token 6x unter FCHQ-Nutzern gefunden | TRACKER | [fchq.io](https://fchq.io/chest-tracker) | selbstselektierte Farmer |
| Chest-Tracker-Community | Ø 25 pro Match (3.330 Replays, 192 Spieler). Später Headline 33,5 | TRACKER | [themathbehindeverything](https://themathbehindeverything.com/fortnite-pirate-token/), [chesttracker.xyz](https://chesttracker.xyz/community) | Farmer. Laut Quelle öffnet ein typischer Spieler weniger |
| weitere Replay-Auswertung | Ø 31,9 (549 Spieler, 13.532 Matches) | TRACKER | Zuordnung unsicher ([chesttally](https://chesttally.com/how-many-chests-in-fortnite/) bzw. Chest Tracker) | Farmer |
| Guides | 10 bis 15 pro Match (Community), 20 bis 40 beim Farmen, "über 100" mit besten Routen | PRESSE | [Insider Gaming](https://insider-gaming.com/easy-methods-pirate-shop-token-fortnite/), [games.gg](https://games.gg/fortnite/guides/fortnite-treasure-hunters-pirate-shop-token-drop-rates-explained/) | Spannbreite |
| Rechner-Annahme | "4er-Squad, jeder 35 Kisten **pro Match**" | PRESSE | Suchergebnis zu Token-Rechnern ([Sprite Checklist](https://spritechecklist.org/pirate-shop-token/) u. a.) | **Mögliche Herkunft der "35" in der Nutzerrechnung**, dort aber pro Match und nicht pro 10 Min. |
| Treasure-Hunt-Kisten | 8 bis 47 pro benanntem Ort auf Crossbones Isle. Lobbys mit 80 Spielern | PRESSE | [chestcounterfortnite.com](https://chestcounterfortnite.com/), Agent 5 | Gesamtzahl Kisten pro Match **nicht belegt** |

**Typical Gamer (PRESSE und SCHÄTZUNG):**

- **Fund:** am 2./3.12.2026 bei **197.180 Kisten** laut On-Screen-Zähler ([esports.gg](https://esports.gg/news/fortnite/typical-gamer-pirate-token/); [Beebom](https://beebom.com/typical-gamer-gets-fortnite-pirate-token-after-200k-chests/) nennt 196.880). Gefunden hat ihn sein Teammitglied LEGIQN; über die Squad-Teilung erhielt Typical Gamer ihn ebenfalls ([Primetimer](https://www.primetimer.com/features/did-typical-gamer-get-fortnite-s-ultra-rare-pirate-shop-token-the-odds-behind-the-8-700-in-game-prize-explained)).
- **Zwischenstand:** am 13.11. mehr als 97.000 Kisten ([Vice](https://www.vice.com/en/article/fortnite-pirate-token-drop-rates/)). Angeblich spielte er rund 12 h am Tag (nur aus einer Suchzusammenfassung, nicht verifiziert).
- **Rate (SCHÄTZUNG):** 1. bis 13.11. ca. 7.800 Kisten am Tag, 13.11. bis 2.12. ca. 5.300 am Tag. Bei 12 h am Tag sind das **440 bis 650 Kisten pro Stunde, also 73 bis 108 pro 10 Min. auf dem Zähler**.
  - Für einen einzelnen Spieler ist das kaum möglich. Der Zähler summiert also sehr wahrscheinlich **das ganze Squad**.
  - Pro Spieler ergeben sich dann **18 bis 27 Kisten pro 10 Min.** (bei 8 h am Tag 27 bis 40). Das ist das Niveau eines **professionellen Farm-Squads**.
- **Plausibilität (SCHÄTZUNG):**
  - Bei 1:137.500 lag die Chance, in 197.180 Kisten **keinen** Token zu finden, bei 24 %. Typical Gamer hatte also Pech, der Verlauf ist aber plausibel.
  - Hätte der Zähler nur seine eigenen Kisten gezählt, hätte sein Squad etwa 4-mal so viele geöffnet. Die Chance ohne Fund läge dann bei nur 0,3 %. Auch das spricht für einen Team-Zähler.
  - Mit 1:700.000 hätte er nur zu 25 % schon gefunden. Der Datenpunkt kann die beiden Quoten nicht unterscheiden.

**Angebotsgrenze (SCHÄTZUNG):**

- Hätten **alle** Spieler 35 Kisten pro 10 Min. geöffnet, müssten in einem Match mit 100 Spielern und etwa 14 Minuten Zyklus (Match plus Lobby) rund **4.900 Kisten** geöffnet werden. Bei 80er-Lobbys wären es ca. 3.900.
- Mit dem Basiswert von 8,2 Kisten pro 10 Min. sind es ca. **1.150**.
- Eine belastbare Zahl der Kisten pro Match habe ich nicht gefunden. 35 als **Durchschnitt** ist damit aber praktisch ausgeschlossen. Schon 8 bis 10 dürfte an der Angebotsgrenze liegen, wenn das ganze Match farmt.

### 3.3 Spielerzahlen (aus Agent 5, mit eigener Umrechnung auf Ø-BR)

| Phase | Belege | Label | Modell (P10 / Median / P90) |
|---|---|---|---|
| Normal (Tagesdurchschnitt) | Tagespeak gesamt Median 5,0 Mio. (Werktag 2,9, Samstag 7,8). Ø/Peak 0,5 bis 0,65. BR-Anteil 54 bis 70 % | TRACKER (FN360, FortCharts) über Agent 5 | 0,9 / **1,41** / 2,2 Mio. |
| Sa 20 bis 22 MEZ | Sa-Peaks 6,4 bis 9,6 Mio. gesamt. BR 4,47 Mio. (7.11.) bzw. ca. 7 Mio. (14.11., LEAK) | TRACKER / LEAK | 3,2 / **4,56** / 6,5 Mio. |
| Sa 03 bis 05 MEZ | nur Amerika und Asien zur Primetime | SCHÄTZUNG | 1,9 / **2,89** / 4,4 Mio. |
| 4.12. (3x) | Peak 6,1 Mio. gesamt, ca. 4,6 Mio. in Matches | TRACKER | 2,8 / **3,82** / 5,2 Mio. |
| **Finale 5.12.** | Start ca. 10 Mio. online ([HYPEX](https://x.com/HYPEX/status/2129248655324443097), LEAK). 15,6 bis 18 Mio. online, 12,3 bis 13,3 Mio. in Matches, mehr als 10 Mio. BR (TRACKER/PRESSE). Allzeit-Peak 19,44 Mio. erst während des Konzerts ([Fortnite.GG](https://fortnite.gg/player-count), [Yahoo Tech](https://tech.yahoo.com/gaming/articles/fortnite-breaks-time-player-record-183334939.html)) | TRACKER | 9,5 / **11,5** / 14,0 Mio. |
| Ausfall Finale | Login und Matchmaking 17:27 bis 17:38 MEZ, **11 Min.** ([SSBCrack](https://news.ssbcrack.com/fortnite-restores-login-and-matchmaking-after-11-minute-outage-during-final-treasure-hours/), [Nacionale](https://www.nacionale.com/en/articles/why-did-fortnite-go-down-today-treasure-hours-out-of-time-servers)) | PRESSE (Epic-Statusseite) | s_finale: 0,80 / **0,90** / 0,97 |

### 3.4 Squad-Parameter (alle SCHÄTZUNG, keine Playlist-Daten auffindbar)

| Parameter | Normal | Boost-Phasen | Begründung |
|---|---|---|---|
| Spieleranteil Solo / Duo / Trio / Squad | 20 / 25 / 15 / 40 % | 12 / 22 / 16 / 50 % | Squads sind am beliebtesten. Alle Guides empfahlen für den Token Squads (Teilung) |
| Ø Teamgröße je Modus k | 1 / 1,95 / 2,8 / 3,5 | wie normal | Squads sind nicht immer voll (Fill aus, Abbrüche). MC: Duo 1,85 bis 2,0, Trio 2,55 bis 3,0, Squad 3,1 bis 3,85 |
| f_bleib (Mitspieler beim Fund noch im Match) | 0,85 | 0,85 | Game Rant rät "nicht früh verlassen". MC: Dreieck 0,55 / 0,85 / 1,0 |
| **m_squad** | **2,28** | **2,49** (MC P10 bis P90: 2,10 bis 2,66) | nicht 4,0 wie in der Nutzerrechnung |

### 3.5 Kistenrate der Bevölkerung (SCHÄTZUNG, wichtigster Parameter)

| Phase | P10 / Median / P90 (Kisten pro 10 Min. pro Spieler) | Begründung |
|---|---|---|
| Normal | 2,3 / **4,0** / 7,0 | Durchschnittsspieler: ca. 4 bis 7 Kisten pro Match bei ca. 14 bis 16 Min. Zyklus. Farmer (Tracker) 21 bis 34 pro Match, aber eine Minderheit |
| Treasure Hours (Sa, 4.12.) | 3,5 / **6,0** / 10,3 | mehr gezieltes Kistenfarmen |
| Finale 10x | 4,8 / **8,2** / 14,0 | fast alle farmen. Gedeckelt durch das Kistenangebot pro Match (3.2). Elite-Squads 20 bis 40 |

Im Monte Carlo sind die Kistenraten der Phasen korreliert (ρ = 0,6), ebenso die Spielerzahlen (ρ = 0,5).

---

## 4. Ergebnisse je Phase (Basislauf, Mediane der Parameter)

| Phase | N_BR Ø | c/10 min | Mult. | Kisten | erwartete Funde | Empfänger (linear) |
|---|---|---|---|---|---|---|
| Normal (799 h) | 1,41 Mio. | 4,0 | 1,0 | 26,5 Mrd. | 193.000 | **440.000** |
| Sa-TH Nachmittag (4 × 2 h) | 4,56 Mio. | 6,0 | 1,5 | 1,31 Mrd. | 13.900 | 34.600 |
| Sa-TH Abend (4 × 2 h) | 2,89 Mio. | 6,0 | 1,5 bis 1,85 | 0,83 Mrd. | 10.100 | 25.000 |
| 4.12. 3x (3 h) | 3,82 Mio. | 6,0 | 3,0 | 0,40 Mrd. | 8.700 | 21.700 |
| **Finale 10x (2 h)** | **11,5 Mio.** | **8,2** | **10** | **1,02 Mrd.** | **74.300** | **184.500** |
| **Summe** | | | | **30,0 Mrd.** | **300.000** | **706.000** |

- **Nach Sättigung:** Vor dem Finale haben **514.000** Accounts den Token (bei U = 60 Mio. Accounts, κ = 0,4), im Finale **183.000** (U = 23 Mio. verschiedene BR-Spieler, Agent 5: 20 bis 25 Mio.).
- **Überlapp:** 2,1 % der Finale-Empfänger hatten den Token schon.
- **Gesamt (Basis): 693.000 Accounts.**

Einordnung: 0,7 Mio. bei geschätzt 60 bis 100 Mio. aktiven Accounts entsprechen **ca. 0,7 bis 1,2 % der Spieler**. Im Finale bekam etwa **jeder 125.** der rund 23 Mio. teilnehmenden BR-Spieler den Token.

---

## 5. Sensitivitätstabellen

Raster: Kisten pro 10 Min. pro Spieler im Finale × Ø gleichzeitige BR-Spieler im Finale. Alle übrigen Parameter stehen auf Basis: m_squad 2,49, Serverfaktor 0,90, Sättigung.

### 5.1 Finale (5.12., 2 h, 10x): Token-Halter

| c / 10 min \ N_BR | 8 Mio. | 10 Mio. | 12 Mio. | 14 Mio. |
|---|---|---|---|---|
| 3 | 46.700 | 58.400 | 70.100 | 81.700 |
| 5 | 77.700 | 97.100 | 116.500 | 136.000 |
| 10 | 154.600 | 193.300 | 232.000 | 270.600 |
| 20 | 306.300 | 382.900 | 459.500 | 536.000 |
| 35 | 528.500 | 660.600 | 792.700 | 924.800 |

### 5.2 Gesamt (Finale aus dem Raster plus Basis vor dem Finale von 514.000, mit Überlapp)

| c / 10 min \ N_BR | 8 Mio. | 10 Mio. | 12 Mio. | 14 Mio. |
|---|---|---|---|---|
| 3 | 559.500 | 570.900 | 582.300 | 593.800 |
| 5 | 589.800 | 608.800 | 627.800 | 646.800 |
| 10 | 665.100 | 702.900 | 740.800 | 778.600 |
| 20 | 813.500 | 888.500 | 963.400 | 1.038.300 |
| 35 | 1.030.900 | 1.160.200 | 1.289.500 | 1.418.800 |

### 5.3 Zum Vergleich: Finale mit den Nutzerannahmen

Annahmen: alle in vollen 4er-Squads, alle bleiben im Match, kein Ausfall, dieselben Spieler die vollen 2 h.

| c / 10 min \ N_BR | 8 Mio. | 10 Mio. | 12 Mio. | 14 Mio. |
|---|---|---|---|---|
| 3 | 83.300 | 104.200 | 125.000 | 145.900 |
| 5 | 138.400 | 173.000 | 207.600 | 242.200 |
| 10 | 274.500 | 343.100 | 411.700 | 480.300 |
| 20 | 539.500 | 674.400 | 809.200 | 944.100 |
| 35 | 920.100 | **1.150.100** | 1.380.200 | 1.610.200 |

Die markierte Zelle reproduziert die Nutzerrechnung exakt. Der Unterschied zwischen 5.1 und 5.3 (Faktor ca. 1,78) besteht nur aus Squadmix, f_bleib und Serverfaktor.

---

## 6. Monte Carlo (200.000 Läufe, Seed 20261205)

### 6.1 Verteilungen

| Parameter | Verteilung | Begründung |
|---|---|---|
| p_basis | fest 1/137.500 | OFFIZIELL. Das Szenario 1:700.000 ist separat gerechnet (Abschnitt 7) |
| Multiplikatoren der Abend-Sessions | Bernoulli 1,5x oder 2x (P = 0,5 / 0,5 / 0,7) | widersprüchliche Presse |
| N je Phase | Lognormal über P10/P90 (Tabelle 3.3), Korrelation ρ = 0,5 | Tracker-Snapshots statt Stundenmittel. Lognormal, weil multiplikativ unsicher und positiv |
| c je Phase | Lognormal (Tabelle 3.5), Korrelation ρ = 0,6 | Hauptunsicherheit. Breite etwa Faktor 3 zwischen P10 und P90 |
| Serverfaktor | normal U(0,95; 1), Treasure Hours U(0,90; 1), Finale Dreieck(0,80; 0,90; 0,97) | 11 Min. Ausfall belegt, dazu Nachlauf |
| Modusanteile | Dirichlet (Konzentration 40) um die Mittelwerte aus 3.4 | keine Playlist-Daten |
| k, f_bleib | Gleichverteilung bzw. Dreieck (3.4) | |
| U_vor_Finale | Lognormal 40 bis 90 Mio.; κ ∈ U(0,2; 0,8) | Ungleichverteilung zwischen Farmern und Gelegenheitsspielern |
| Sessiondauer im Finale | U(60; 180) min, U = N × (1 + T/S) | Little's Law nach Agent 5 |
| Überlapp-Anreicherung | U(1; 5) | Token-Besitzer spielen im Finale überproportional mit |

### 6.2 Ergebnisse (Token-Halter bzw. Empfänger)

| Größe | P10 | P50 | P90 | Mittel |
|---|---|---|---|---|
| Normal (linear) | 203.000 | 418.000 | 863.000 | 490.000 |
| Samstags-Treasure-Hours (linear) | 30.000 | 56.000 | 107.000 | 64.000 |
| 4.12. 3x (linear) | 11.000 | 20.000 | 38.000 | 23.000 |
| Halter vor dem Finale | 256.000 | 493.000 | 959.000 | 565.000 |
| **Halter Finale (10x, 2 h)** | **97.000** | **173.000** | **308.000** | 191.000 |
| **Halter gesamt** | **376.000** | **673.000** | **1.215.000** | 750.000 |
| Anteil Finale am Gesamt | 16 % | 25 % | 38 % | |

### 6.3 Treiber (Spearman-Rangkorrelation mit dem Gesamtergebnis)

| Parameter | Korrelation |
|---|---|
| c_normal | 0,77 |
| c_finale | 0,63 |
| N_normal | 0,52 |
| N_finale | 0,33 |
| m_squad | 0,15 |
| f_bleib | 0,14 |
| Serverfaktor Finale | 0,02 |

- **Für das Finale** dominiert c_finale (0,91).
- **Folgerung:** Wer die Schätzung schärfen will, braucht vor allem **Kisten pro Spieler und Minute für die Gesamtbevölkerung**, zum Beispiel aus einer Epic-Angabe "X Mrd. Kisten geöffnet". Genauere Spielerzahlen helfen weniger.

---

## 7. Vergleich mit veröffentlichten Schätzungen

| Quelle | Aussage | Label | Vergleich mit dem Modell |
|---|---|---|---|
| [Beebom](https://beebom.com/fortnite-pirate-shop-token-drop-rate/) (Stand 26.11.) | **13.000 bis 28.500** Token-Besitzer, ca. 500 bis 1.500 neue pro Tag. Methode: Spielerzahl, Kisten, Squad-Teilung | PRESSE | Modell bis 26.11.: **ca. 378.000** (linear), ca. **13.200 pro normalem Tag**, also das 10- bis 25-Fache |
| [GameBoost](https://gameboost.com/blog/fortnite-pirate-token) | Epic hat keine Finder-Zahl veröffentlicht | PRESSE | bestätigt: Es gibt **keine** offizielle Zahl |
| Epic | keine Zahl. Nur "every player has equal opportunity" (Agent 1 R13) | OFFIZIELL | – |
| Presse nach dem Finale | nichts gefunden (Suchbudget erschöpft) | – | – |

**Warum Beebom so viel niedriger liegt (SCHÄTZUNG):**

- Bei Epics Quote, unserem N und m_squad würden Beeboms 1.000 Empfänger am Tag nur **0,3 Kisten pro 10 Min. pro BR-Spieler** bedeuten, also eine Kiste pro halbe Stunde. Das ist unplausibel.
- Mit 1:700.000 wären es 1,5 Kisten pro 10 Min. Das ist niedrig, aber denkbar.
- Laut einer Quelle zitierte Beebom früher die 1:700.000. Beeboms Schätzung beruht also **sehr wahrscheinlich auf der überholten Community-Quote** und einer niedrigen Kistenrate.
- Rechnet man das gesamte Modell mit 1:700.000, ergeben sich ca. **138.000** (vor dem Finale 102.000, Finale 36.000).
- Mit der offiziellen Quote halte ich Beeboms Zahl für **um etwa eine Größenordnung zu niedrig**.

---

## 8. Prüfung der Nutzer-Rechnung

**Nutzer:** "1:13.750, 35 Kisten pro 10 Min., 4er-Squad, 2 Std. ⇒ 1.680 Kisten ⇒ jeder 8. Spieler ⇒ 1,2 Mio. bei 10 Mio. Spielern"

### 8.1 Nachrechnung (Python)

| Schritt | Wert |
|---|---|
| 35/10 min × 120 min | 420 Kisten pro Spieler |
| × 4 Spieler | 1.680 Kisten pro Squad |
| linear: 1.680/13.750 | λ = 0,1222, also "jeder 8,2. Squad" |
| exakt: 1 − (1 − 1/13.750)^1.680 | **0,1150**, also **jeder 8,7. Squad** (Poisson 1 − e^−λ: identisch 0,1150) |
| Alle 4 Squad-Mitglieder bekommen ihn | Wahrscheinlichkeit pro Spieler = pro Squad = 11,5 % |
| × 10 Mio. Spieler | **1,15 Mio.** exakt bzw. 1,22 Mio. linear |

Die Arithmetik ist im Kern richtig. Die lineare Näherung überschätzt um ca. 6 %.

### 8.2 Welche Annahmen zu hoch sind

| Annahme | Bewertung | Wirkung |
|---|---|---|
| **35 Kisten pro 10 Min. pro Spieler** | Das ist Elite-Niveau. Typical Gamers Squad lag geschätzt bei 18 bis 40 pro Spieler. Tracker-Farmer schaffen 21 bis 34 **pro Match**, nicht pro 10 Min. Die "35" stammt vermutlich aus Rechnern mit "35 Kisten **pro Match**". Als Durchschnitt aller Spieler würde sie etwa 4.900 geöffnete Kisten pro Match erfordern. Realistisch sind **ca. 5 bis 14 (Median 8)** | **÷ 4,1** (1,15 Mio. → 282.000) |
| **Alle in vollen 4er-Squads** | Es gab auch Solo, Duo und Trio, und Squads sind nicht immer voll. m_squad liegt bei ca. 2,5 statt 4 | **÷ 1,45** (→ 195.000) |
| Alle Teammitglieder bleiben bis zum Fund im Match | ca. 85 % | ÷ 1,10 (→ 176.000) |
| Kein Serverausfall | Login und Matchmaking fielen 11 Min. aus, Faktor ca. 0,9 | ÷ 1,11 (→ 159.000) |
| **10 Mio. gleichzeitig in BR, 2 Std. lang** | **Nicht zu hoch, eher leicht zu niedrig.** Belegt sind mehr als 10 Mio. BR und 12,3 bis 13,3 Mio. in Matches, Median im Modell 11,5 Mio. | × 1,15 (→ 183.000) |
| Dieselben Leute vs. Wechsel der Spieler | Erwartete Funde hängen an den **Spielerminuten** (Ø gleichzeitig × Dauer), nicht an der Kopfzahl. Ob 10 Mio. die vollen 2 h spielen oder ca. 23 Mio. verschiedene Spieler je ca. 50 Min., ändert das Ergebnis kaum. Wechsel erhöht es minimal (weniger Sättigung). Falsch wäre nur, 10 Mio. **verschiedene** Spieler anzusetzen, die alle volle 2 h spielen, **und** zusätzlich die Peak-Zahl als Durchschnitt zu nehmen | ≈ 0 % |
| "35 Kisten pro 10 Min." vom Team-Zähler abgelesen und dann × 4 | Wäre doppelt gezählt | 1,15 Mio. → 301.000 |

### 8.3 Korrigierte Spanne für die finalen 10x-Stunden

- **Bestwert ca. 180.000 Accounts.** Monte Carlo P10 bis P90: **ca. 100.000 bis 310.000**.
- **Mit den Annahmen des Nutzers** (35 Kisten, nur 4er-Squads, kein Ausfall) wäre 1,15 Mio. korrekt. Das ist eine **Obergrenze**, kein realistischer Wert.
- **Für ein einzelnes hart farmendes 4er-Squad** ist die Rechnung dagegen richtig. Wer 2 h lang 35 Kisten pro 10 Min. geschafft hat, hatte tatsächlich etwa **11,5 %** Chance. Ein durchschnittlicher Squad-Spieler mit ca. 8 Kisten pro 10 Min. und 4 Mitspielern kam auf ca. **2,8 %**.

---

## 9. Neu rechnen mit finalen Werten

In `agent6_modell.py` sind nur zwei Blöcke anzupassen:

- `VERTEILUNGEN`: P10/P90 für N, c und U. Die Mediane für den Basislauf werden daraus automatisch berechnet.
- `PARAMS_BASIS`: Server- und Squad-Parameter.
- Zeitfenster und Multiplikatoren stehen in `BOOST_FENSTER`, die Wahrscheinlichkeit für 2x jeweils in der letzten Spalte.

Danach `python3 agent6_modell.py` ausführen. Das Skript schreibt `agent6_ergebnisse.json` neu: Basis, Phasen, drei Sensitivitätstabellen, Monte Carlo mit Treibern, Nutzer-Rechnung, Checks zu Typical Gamer und Beebom sowie das Szenario 1:700.000.

**Offene Punkte, die die Schätzung am stärksten schärfen würden:**

1. eine offizielle Epic-Zahl zu geöffneten Kisten oder Token-Fundern
2. Stundenmittel der BR-Spieler (Fortnite.GG oder FN360) statt Peaks
3. Playlist-Anteile Solo, Duo, Trio und Squad
4. ob Reload, Blitz und OG zählten (Agent 1 D16: offen)
5. die Gesamtzahl der Kisten pro Match auf Crossbones Isle
