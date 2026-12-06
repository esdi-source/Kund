import type { History, Offer } from './types.ts'
import { addDays } from './time.ts'
import { cover, keysOf } from './value.ts'
import { slim } from './normalize.ts'

/** Führt Angebote zusammen. Bei gleicher ID gewinnt die neuere Version (z. B. verlängertes Ablaufdatum). */
export function mergeOffers(base: Offer[], incoming: Offer[]): Offer[] {
  const m = new Map(base.map(o => [o.id, o]))
  for (const o of incoming) m.set(o.id, slim(o))
  return [...m.values()].sort((a, b) => (a.in === b.in ? a.id.localeCompare(b.id) : a.in.localeCompare(b.in)))
}

export function mergeHistory(h: History | null, offers: Offer[], day: string, now: Date): History {
  return {
    firstDay: h?.firstDay && h.firstDay < day ? h.firstDay : day,
    updatedAt: now.toISOString(),
    offers: mergeOffers(h?.offers ?? [], offers),
  }
}

export interface DayStat {
  day: string
  offers: Offer[]
  total: number
  newOffers: Offer[]
  newTotal: number
  items: number
  newItems: number
}

export function offersOnDay(offers: Offer[], day: string): Offer[] {
  return offers.filter(o => o.in <= day && o.last >= day)
}

/** Statistik für jeden Tag von firstDay bis today. */
export function dayStats(offers: Offer[], firstDay: string, today: string): DayStat[] {
  const out: DayStat[] = []
  for (let d = firstDay; d <= today; d = addDays(d, 1)) {
    const on = offersOnDay(offers, d)
    if (!on.length) continue
    const fresh = on.filter(o => o.in === d)
    const all = keysOf(on)
    const nk = keysOf(fresh)
    out.push({
      day: d,
      offers: on,
      total: cover(on, all).total,
      newOffers: fresh,
      newTotal: cover(on, nk).total,
      items: all.size,
      newItems: nk.size,
    })
  }
  return out
}
