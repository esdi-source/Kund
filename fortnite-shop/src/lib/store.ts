/**
 * Profile werden auf dem Gerät gespeichert (pro Name).
 * Auf dem iPhone bleiben die Daten in der Home-Bildschirm-App dauerhaft erhalten.
 */
import type { Offer } from './types.ts'

export interface Entry {
  /** V-Bucks, die dieses Item wert war (0 = hatte ich schon) */
  v: number
  /** Zeitpunkt */
  t: number
  /** Name zur Anzeige im Verlauf */
  n: string
  owned?: boolean
}

export interface Profile {
  name: string
  created: number
  items: Record<string, Entry>
  /** Startbestand (05.12.) schon eingetragen */
  seeded?: boolean | number
}

// Neuer Schlüssel = alle bisherigen Benutzer zurückgesetzt (06.12.2026). Alte Daten werden entfernt.
const KEY = 'fnshop:v2'
try { for (const k of ['fnshop:v1', 'fnshop:usage', 'fnshop:remote', 'fnshop:admin', 'fnshop:dev']) localStorage.removeItem(k) } catch { /* nicht verfügbar */ }

interface Saved { current: string | null; profiles: Record<string, Profile>; seen?: Offer[]; firstDay?: string }

function read(): Saved {
  try {
    const raw = localStorage.getItem(KEY)
    if (raw) return JSON.parse(raw)
  } catch { /* privat-Modus o. ä. */ }
  return { current: null, profiles: {} }
}

function write(s: Saved) {
  try { localStorage.setItem(KEY, JSON.stringify(s)) } catch { /* voll oder gesperrt */ }
}

export const store = {
  load: read,
  save: write,
  currentProfile(): Profile | null {
    const s = read()
    return s.current ? s.profiles[s.current.toLowerCase()] ?? null : null
  },
  names(): string[] {
    return Object.values(read().profiles).map(p => p.name)
  },
  login(name: string): Profile {
    const s = read()
    const id = name.trim().toLowerCase()
    const p = s.profiles[id] ?? { name: name.trim(), created: Date.now(), items: {} }
    s.profiles[id] = p
    s.current = p.name
    write(s)
    return p
  },
  logout() {
    const s = read()
    s.current = null
    write(s)
  },
  update(p: Profile) {
    const s = read()
    s.profiles[p.name.toLowerCase()] = p
    write(s)
  },
  seen(): Offer[] {
    return read().seen ?? []
  },
  firstDay(): string | undefined {
    return read().firstDay
  },
  setSeen(offers: Offer[], day: string) {
    const s = read()
    s.seen = offers
    if (!s.firstDay || day < s.firstDay) s.firstDay = day
    write(s)
  },
}
