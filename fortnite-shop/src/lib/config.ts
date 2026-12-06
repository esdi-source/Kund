/** Token eingesetzt am 05.12.2026 um 19:25 Uhr (deutsche Zeit = UTC+1). */
export const TOKEN_START = new Date(Date.UTC(2026, 11, 5, 18, 25))
/** Laufzeit des Tokens in Wochen. */
export const TOKEN_WEEKS = 20
export const TOKEN_END = new Date(TOKEN_START.getTime() + TOKEN_WEEKS * 7 * 86400000)

/** Offizielle V-Bucks-Pakete in Deutschland (seit 19.03.2026). */
export const VBUCK_PACKS = { small: { vbucks: 800, eur: 8.99 }, large: { vbucks: 12500, eur: 89.99 } }

export const SHOP_URL = 'https://fortnite-api.com/v2/shop?language=de'

/**
 * Sicherheits-Puffer in Tagen für noch unbekannte Items:
 * Neue Items bleiben mindestens so lange wie das kürzeste bisher beobachtete Angebot.
 * Davon ziehen wir zur Sicherheit noch einen Tag ab.
 */
export const SAFETY_DAYS = 1

/** Ab diesem Alter gelten die geladenen Daten als nicht mehr frisch genug für eine Empfehlung. */
export const MAX_DATA_AGE_MS = 20 * 60 * 1000

/**
 * Stand vor Beginn der Aufzeichnung: Am 05.12.2026 haben alle den kompletten Shop geholt,
 * außer den Jam Tracks. Wird für jedes Profil einmal automatisch eingetragen.
 */
export const INITIAL_COLLECTION = { day: '2026-12-05', exclude: ['track'] as string[], at: new Date(Date.UTC(2026, 11, 5, 19, 0)) }
