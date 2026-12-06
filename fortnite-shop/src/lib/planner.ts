import type { Offer } from './types.ts'
import { addDays, diffDays, nextReset, shopDay } from './time.ts'
import { MAX_DATA_AGE_MS, SAFETY_DAYS } from './config.ts'
import { cover, keysOf } from './value.ts'

export type PlanState = 'stale' | 'today' | 'ok' | 'ended'

export interface PlanInput {
  offers: Offer[]
  owned: Set<string>
  now: Date
  /** Shop-Tag, zu dem die geladenen Daten gehören */
  dataDay: string | null
  fetchedAt: Date | null
  /** Kürzeste bisher beobachtete Verweildauer in Tagen */
  minDuration: number
  tokenEnd: Date
}

export interface Plan {
  state: PlanState
  today: string
  /** Bis wann heute eingesammelt werden muss (Shop-Wechsel oder Token-Ende) */
  deadline: Date
  missing: Offer[]
  dueToday: Offer[]
  dueTodayValue: number
  /** Spätester Tag, an dem man wieder in den Shop muss */
  nextVisit: string
  /** Tag aus den bekannten Ablaufdaten (ohne Puffer) */
  knownDeadline: string | null
  /** true, wenn nextVisit durch den Sicherheits-Puffer für unbekannte Items bestimmt ist */
  byBuffer: boolean
  /** true, wenn nextVisit der letzte Token-Tag ist */
  byToken: boolean
  strip: { day: string; offers: Offer[] }[]
  tokenEndsToday: boolean
  staleReason?: 'old-day' | 'old-fetch' | 'no-data'
}

export function isMissing(o: Offer, owned: Set<string>): boolean {
  return o.items.some(i => !owned.has(i.key))
}

/** Kürzeste Verweildauer (in Shop-Tagen, inklusive) aller bekannten Angebote. */
export function minDuration(offers: Offer[], fallback = 1): number {
  let m = Infinity
  for (const o of offers) m = Math.min(m, diffDays(o.in, o.last) + 1)
  return Number.isFinite(m) ? Math.max(1, m) : fallback
}

export function plan(p: PlanInput): Plan {
  const today = shopDay(p.now)
  const reset = nextReset(p.now)
  const tokenEndsToday = p.tokenEnd.getTime() < reset.getTime()
  const deadline = tokenEndsToday ? p.tokenEnd : reset

  const missing = p.offers.filter(o => isMissing(o, p.owned))
  const dueToday = missing.filter(o => o.last <= today)
  const need = new Set([...keysOf(dueToday)].filter(k => !p.owned.has(k)))
  const dueTodayValue = cover(p.offers, need).total

  const known = missing.reduce<string | null>((m, o) => (m === null || o.last < m ? o.last : m), null)
  // Unbekannte Items erscheinen frühestens morgen und bleiben mindestens minDuration Tage.
  const buffer = addDays(today, Math.max(1, p.minDuration - SAFETY_DAYS))
  let nextVisit = known !== null && known <= today ? today : known !== null && known < buffer ? known : buffer
  // Endet der Token vorher, ist sein letzter Tag die spätere Frist
  const tokenDay = shopDay(p.tokenEnd)
  const byToken = tokenDay > today && nextVisit > tokenDay
  if (byToken) nextVisit = tokenDay

  const strip = Array.from({ length: 7 }, (_, i) => {
    const day = addDays(today, i)
    return { day, offers: missing.filter(o => o.last === day) }
  })

  let state: PlanState
  let staleReason: Plan['staleReason']
  if (p.now.getTime() >= p.tokenEnd.getTime()) state = 'ended'
  else if (!p.dataDay || !p.fetchedAt) { state = 'stale'; staleReason = 'no-data' }
  else if (p.dataDay !== today) { state = 'stale'; staleReason = 'old-day' }
  else if (p.now.getTime() - p.fetchedAt.getTime() > MAX_DATA_AGE_MS) { state = 'stale'; staleReason = 'old-fetch' }
  else if (dueToday.length > 0 || tokenEndsToday) state = 'today'
  else state = 'ok'

  return {
    state, today, deadline, missing, dueToday, dueTodayValue, nextVisit,
    knownDeadline: known, byBuffer: !byToken && nextVisit === buffer && (known === null || known > buffer), byToken,
    strip, tokenEndsToday, staleReason,
  }
}
