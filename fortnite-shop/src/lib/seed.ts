import type { Offer } from './types.ts'
import type { Entry } from './store.ts'
import { INITIAL_COLLECTION } from './config.ts'
import { cover } from './value.ts'

/**
 * Einträge für alles, was am Starttag im Shop war. Ausgenommen sind nur Angebote, die ausschließlich
 * aus ausgeschlossenen Kategorien bestehen (einzeln verkaufte Jam Tracks). Ein Jam Track in einem
 * gekauften Paket zählt mit, weil man ihn mit dem Paket bekommen hat.
 */
export function initialEntries(offers: Offer[], owned: Set<string>, cfg = INITIAL_COLLECTION): Record<string, Entry> {
  const onDay = offers.filter(o => o.in <= cfg.day && o.last >= cfg.day)
  const names = new Map<string, string>()
  const need = new Set<string>()
  for (const o of onDay) for (const i of o.items) {
    if (o.items.every(x => cfg.exclude.includes(x.cat)) || owned.has(i.key)) continue
    need.add(i.key)
    names.set(i.key, i.name)
  }
  const c = cover(onDay, need)
  const out: Record<string, Entry> = {}
  for (const k of need) out[k] = { v: c.perKey.get(k) ?? 0, t: cfg.at.getTime(), n: names.get(k) ?? k }
  return out
}
