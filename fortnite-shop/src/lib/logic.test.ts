import { describe, expect, it } from 'vitest'
import type { Offer } from './types.ts'
import { plan, minDuration } from './planner.ts'
import { cover } from './value.ts'
import { addDays, lastDayFromOut, nextReset, shopDay, clock } from './time.ts'
import { normalizeEntry } from './normalize.ts'
import { dayStats, mergeOffers } from './history.ts'
import { initialEntries } from './seed.ts'
import { tokenEnd } from './tokens.ts'

let n = 0
function offer(keys: string[], price: number, inDay: string, lastDay: string, extra: Partial<Offer> = {}): Offer {
  n++
  return {
    id: `o${n}@${inDay}`, in: inDay, last: lastDay, out: `${addDays(lastDay, 1)}T00:00:00.000Z`,
    price, regular: price, name: keys.join('+'), bundle: keys.length > 1, section: 'S', sectionIdx: 0,
    sort: 0, tile: 1, colors: [], img: '',
    items: keys.map(k => ({ key: k, name: k, type: 'Outfit', rarity: 'rare', rarityName: '', img: '', cat: 'br' as const })),
    ...extra,
  }
}

const TOKEN_END = new Date('2027-04-24T17:25:00Z')
const at = (iso: string) => new Date(iso)

function run(offers: Offer[], owned: string[], now: string, opts: { minDur?: number; dataDay?: string; fetched?: string } = {}) {
  const d = at(now)
  return plan({
    offers, owned: new Set(owned), now: d,
    dataDay: opts.dataDay ?? shopDay(d), fetchedAt: opts.fetched ? at(opts.fetched) : d,
    minDuration: opts.minDur ?? 3, tokenEnd: TOKEN_END,
  })
}

describe('Zeit', () => {
  it('Shop-Tag wechselt um 00:00 UTC = 01:00 deutsche Winterzeit', () => {
    expect(shopDay(at('2026-12-06T23:59:59Z'))).toBe('2026-12-06')
    expect(shopDay(at('2026-12-07T00:00:00Z'))).toBe('2026-12-07')
    expect(clock(nextReset(at('2026-12-06T12:00:00Z')))).toBe('01:00')
  })
  it('Sommerzeit: Shop-Wechsel um 02:00', () => {
    expect(clock(nextReset(at('2027-04-10T12:00:00Z')))).toBe('02:00')
  })
  it('letzter Tag aus outDate', () => {
    expect(lastDayFromOut('2026-12-07T23:59:59.999Z')).toBe('2026-12-07')
    expect(lastDayFromOut('2026-12-08T00:00:00Z')).toBe('2026-12-07')
  })
})

describe('Planer', () => {
  it('rot, wenn ein fehlendes Item heute verschwindet', () => {
    const p = run([offer(['a'], 800, '2026-12-04', '2026-12-06'), offer(['b'], 500, '2026-12-06', '2026-12-09')], [], '2026-12-06T15:00:00Z')
    expect(p.state).toBe('today')
    expect(p.dueToday).toHaveLength(1)
    expect(p.dueTodayValue).toBe(800)
    expect(p.nextVisit).toBe('2026-12-06')
  })

  it('grün, wenn alles was heute geht schon eingesammelt ist', () => {
    const p = run([offer(['a'], 800, '2026-12-04', '2026-12-06'), offer(['b'], 500, '2026-12-06', '2026-12-09')], ['a'], '2026-12-06T15:00:00Z')
    expect(p.state).toBe('ok')
    // bekannt: b bis 9.12., Puffer: 3 Tage Mindestdauer - 1 Sicherheitstag = 8.12.
    expect(p.nextVisit).toBe('2026-12-08')
    expect(p.byBuffer).toBe(true)
  })

  it('bekannte Frist schlägt den Puffer', () => {
    const p = run([offer(['b'], 500, '2026-12-05', '2026-12-07')], [], '2026-12-06T15:00:00Z')
    expect(p.state).toBe('ok')
    expect(p.nextVisit).toBe('2026-12-07')
    expect(p.byBuffer).toBe(false)
  })

  it('bei 1-Tages-Items muss man jeden Tag rein', () => {
    const p = run([], [], '2026-12-06T15:00:00Z', { minDur: 1 })
    expect(p.nextVisit).toBe('2026-12-07')
  })

  it('nie grün mit alten Daten', () => {
    const offers = [offer(['b'], 500, '2026-12-05', '2026-12-09')]
    expect(run(offers, [], '2026-12-07T00:10:00Z', { dataDay: '2026-12-06' }).state).toBe('stale')
    expect(run(offers, [], '2026-12-06T15:00:00Z', { fetched: '2026-12-06T14:00:00Z' }).state).toBe('stale')
  })

  it('Bundle zählt als fehlend, solange ein Teil fehlt', () => {
    const p = run([offer(['a', 'b'], 1500, '2026-12-04', '2026-12-06')], ['a'], '2026-12-06T15:00:00Z')
    expect(p.state).toBe('today')
  })

  it('Token-Ende am letzten Tag ist die Frist', () => {
    const p = run([offer(['a'], 800, '2027-04-22', '2027-04-26')], [], '2027-04-24T10:00:00Z')
    expect(p.state).toBe('today')
    expect(p.tokenEndsToday).toBe(true)
    expect(p.deadline.toISOString()).toBe('2027-04-24T17:25:00.000Z')
  })

  it('letzter Token-Tag begrenzt die Aussetz-Empfehlung', () => {
    const d = at('2026-12-17T12:00:00Z')
    const p = plan({ offers: [offer(['b'], 500, '2026-12-16', '2026-12-25')], owned: new Set(), now: d, dataDay: '2026-12-17',
      fetchedAt: d, minDuration: 5, tokenEnd: new Date('2026-12-19T18:25:00Z') })
    expect(p.nextVisit).toBe('2026-12-19')
    expect(p.byToken).toBe(true)
  })

  it('Mindestdauer', () => {
    expect(minDuration([offer(['a'], 1, '2026-12-01', '2026-12-03'), offer(['b'], 1, '2026-12-01', '2026-12-31')])).toBe(3)
  })
})

describe('Wert', () => {
  it('nimmt das Bundle, wenn es günstiger ist', () => {
    const offers = [offer(['a'], 1200, '2026-12-06', '2026-12-08'), offer(['b'], 800, '2026-12-06', '2026-12-08'), offer(['a', 'b'], 1600, '2026-12-06', '2026-12-08')]
    const c = cover(offers, new Set(['a', 'b']))
    expect(c.total).toBe(1600)
    expect(c.perKey.get('a')! + c.perKey.get('b')!).toBe(1600)
  })
  it('nimmt Einzelteile, wenn das Bundle teurer ist', () => {
    const offers = [offer(['a'], 500, '2026-12-06', '2026-12-08'), offer(['b'], 500, '2026-12-06', '2026-12-08'), offer(['a', 'b'], 1500, '2026-12-06', '2026-12-08')]
    expect(cover(offers, new Set(['a', 'b'])).total).toBe(1000)
  })
  it('Items nur im Bundle werden über das Bundle gekauft', () => {
    const offers = [offer(['a'], 500, '2026-12-06', '2026-12-08'), offer(['a', 'c'], 1500, '2026-12-06', '2026-12-08')]
    expect(cover(offers, new Set(['a', 'c'])).total).toBe(1500)
  })
  it('Teil-Bundle wird anteilig gerechnet', () => {
    const offers = [offer(['a'], 1000, '2026-12-06', '2026-12-08'), offer(['c'], 1000, '2026-12-06', '2026-12-08'), offer(['a', 'c'], 1600, '2026-12-06', '2026-12-08')]
    expect(cover(offers, new Set(['c'])).total).toBe(800)
  })
})

describe('Daten', () => {
  it('normalisiert Bundle-Einträge', () => {
    const o = normalizeEntry({
      offerId: 'v2:/x', inDate: '2026-12-04T00:00:00Z', outDate: '2026-12-07T23:59:59.999Z', finalPrice: 2000, regularPrice: 3600,
      bundle: { name: 'Paket', image: 'b.png' }, layout: { name: 'Star Wars', index: 3 }, tileSize: 'Size_2_x_1',
      colors: { color1: '000000ff', color3: '1263d3ff' },
      brItems: [
        { id: 'CID_1', name: 'Mando', type: { displayValue: 'Outfit' }, rarity: { value: 'starwars' }, images: { featured: 'f.png' } },
        { id: 'Pick_1', name: 'Speer', type: { displayValue: 'Spitzhacke' }, rarity: { value: 'starwars' }, images: { icon: 'i.png' } },
      ],
    })!
    expect(o.in).toBe('2026-12-04')
    expect(o.last).toBe('2026-12-07')
    expect(o.items.map(i => i.key)).toEqual(['br:cid_1', 'br:pick_1'])
    expect(o.tile).toBe(2)
    expect(o.colors).toEqual(['#000000', '#1263d3'])
    expect(o.img).toBe('b.png')
  })

  it('Tagesstatistik', () => {
    const offers = [offer(['a'], 800, '2026-12-05', '2026-12-07'), offer(['b'], 500, '2026-12-06', '2026-12-08')]
    const s = dayStats(offers, '2026-12-05', '2026-12-07')
    expect(s.map(x => x.total)).toEqual([800, 1300, 1300])
    expect(s[1].newTotal).toBe(500)
  })

  it('verlängerte Angebote überschreiben die alte Version', () => {
    const a = offer(['a'], 800, '2026-12-05', '2026-12-07')
    const merged = mergeOffers([a], [{ ...a, last: '2026-12-09' }])
    expect(merged).toHaveLength(1)
    expect(merged[0].last).toBe('2026-12-09')
  })
})

describe('Startbestand', () => {
  it('trägt alles vom 05.12. ein, außer Jam Tracks und späteren Items', () => {
    const track = offer(['track:x'], 500, '2026-12-01', '2026-12-31')
    track.items[0].cat = 'track'
    const old = offer(['a'], 800, '2026-12-03', '2026-12-07')
    const fresh = offer(['b'], 500, '2026-12-06', '2026-12-09')
    const bundle = offer(['c', 'track:y'], 1500, '2026-12-04', '2026-12-06')
    bundle.items[1].cat = 'track'
    const e = initialEntries([track, old, fresh, bundle], new Set())
    expect(Object.keys(e).sort()).toEqual(['a', 'c', 'track:y'])
    expect(e.a.v).toBe(800)
  })
})

describe('Token', () => {
  it('2 Wochen, gleiche Uhrzeit', () => {
    expect(tokenEnd(new Date('2026-12-05T18:25:00Z')).toISOString()).toBe('2026-12-19T18:25:00.000Z')
  })
  it('über die Sommerzeit hinweg bleibt die deutsche Uhrzeit gleich', () => {
    // 20.03.2027 19:00 MEZ -> 03.04.2027 19:00 MESZ
    expect(tokenEnd(new Date('2027-03-20T18:00:00Z')).toISOString()).toBe('2027-04-03T17:00:00.000Z')
  })
})

import { mergeReports, parseNtfy } from './remote.ts'
describe('Nutzungs-Meldungen', () => {
  it('liest ntfy-Zeilen und entdoppelt', () => {
    const line = (id: string, n: string) => JSON.stringify({ id, time: 1765000000, event: 'message', message: JSON.stringify({ n, d: 'ab', t: 1765000000000, ok: true, s: 'today', due: 3 }) })
    const text = [line('a', 'Jonas'), JSON.stringify({ id: 'o', event: 'open' }), 'kaputt', line('b', 'Max')].join('\n')
    const r = parseNtfy(text)
    expect(r.map(x => x.n)).toEqual(['Jonas', 'Max'])
    expect(r[0].due).toBe(3)
    const m = mergeReports(r, parseNtfy(line('a', 'Jonas')), 1765000000000)
    expect(m.length).toBe(2)
    expect(mergeReports(r, [], 1765000000000 + 100 * 86400_000).length).toBe(0)
  })
})
