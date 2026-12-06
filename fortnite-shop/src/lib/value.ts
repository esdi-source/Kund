import type { Offer } from './types.ts'
import { VBUCK_PACKS } from './config.ts'

export interface Pick { offer: Offer; cost: number; keys: string[] }
export interface Cover { total: number; picks: Pick[]; perKey: Map<string, number> }

/** Günstigster Einzelpreis je Item (nur Angebote mit genau einem Item). */
function singlePrices(offers: Offer[]): Map<string, number> {
  const m = new Map<string, number>()
  for (const o of offers) {
    if (o.items.length !== 1) continue
    const k = o.items[0].key
    if (!m.has(k) || o.price < m.get(k)!) m.set(k, o.price)
  }
  return m
}

/**
 * Preis eines Bundles, wenn man einen Teil schon hat: Fortnite rechnet Bundles
 * anteilig günstiger. Wir verteilen den Preis nach Einzelpreisen (falls bekannt),
 * sonst gleichmäßig.
 */
function share(o: Offer, keys: string[], singles: Map<string, number>): number {
  if (keys.length === o.items.length) return o.price
  const all = o.items.map(i => i.key)
  const known = all.every(k => singles.has(k))
  const w = (k: string) => (known ? singles.get(k)! : 1)
  const sumAll = all.reduce((s, k) => s + w(k), 0)
  const sumKeys = keys.reduce((s, k) => s + w(k), 0)
  return sumAll > 0 ? Math.round((o.price * sumKeys) / sumAll) : 0
}

/**
 * Was würde es mindestens kosten, alle Items aus `need` zu kaufen?
 * Nimmt Bundles, wenn sie günstiger sind als die Einzelteile (oder Items nur im Bundle gibt).
 */
export function cover(offers: Offer[], need: Set<string>): Cover {
  const singles = singlePrices(offers)
  const covered = new Set<string>()
  const picks: Pick[] = []
  const bundles = offers.filter(o => o.items.length > 1 && o.items.some(i => need.has(i.key)))

  for (;;) {
    let best: { o: Offer; keys: string[]; cost: number; saving: number } | null = null
    for (const o of bundles) {
      const keys = o.items.map(i => i.key).filter(k => need.has(k) && !covered.has(k))
      if (!keys.length) continue
      const cost = share(o, keys, singles)
      const singleSum = keys.reduce((s, k) => s + (singles.get(k) ?? Infinity), 0)
      const saving = singleSum - cost
      if (saving > 0 && (!best || saving > best.saving || (saving === best.saving && cost < best.cost))) {
        best = { o, keys, cost, saving }
      }
    }
    if (!best) break
    best.keys.forEach(k => covered.add(k))
    picks.push({ offer: best.o, cost: best.cost, keys: best.keys })
  }

  for (const k of need) {
    if (covered.has(k)) continue
    const o = offers.filter(x => x.items.length === 1 && x.items[0].key === k).sort((a, b) => a.price - b.price)[0]
    if (!o) continue
    covered.add(k)
    picks.push({ offer: o, cost: o.price, keys: [k] })
  }

  const perKey = new Map<string, number>()
  for (const p of picks) {
    const ws = p.keys.map(k => singles.get(k) ?? 1)
    const sum = ws.reduce((a, b) => a + b, 0)
    let rest = p.cost
    p.keys.forEach((k, i) => {
      const v = i === p.keys.length - 1 ? rest : Math.round((p.cost * ws[i]) / sum)
      rest -= v
      perKey.set(k, v)
    })
  }
  return { total: picks.reduce((s, p) => s + p.cost, 0), picks, perKey }
}

/** Alle Item-Schlüssel einer Angebotsliste */
export function keysOf(offers: Offer[]): Set<string> {
  const s = new Set<string>()
  for (const o of offers) for (const i of o.items) s.add(i.key)
  return s
}

export function euro(vbucks: number, pack: 'small' | 'large'): number {
  const p = VBUCK_PACKS[pack]
  return (vbucks * p.eur) / p.vbucks
}

const nf = new Intl.NumberFormat('de-DE')
const ef = new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'EUR', maximumFractionDigits: 0 })
export const fmtNum = (n: number) => nf.format(n)
const ef2 = new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'EUR' })
export const fmtEur = (n: number) => ef.format(n)
export const fmtEur2 = (n: number) => ef2.format(n)
