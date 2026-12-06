import type { Category, Item, Offer, Shop } from './types.ts'
import { dayFromIso, lastDayFromOut, shopDay } from './time.ts'

/* eslint-disable @typescript-eslint/no-explicit-any */
type Raw = any

const RARITY_DE: Record<string, string> = {
  common: 'Gewöhnlich', uncommon: 'Ungewöhnlich', rare: 'Selten', epic: 'Episch', legendary: 'Legendär', mythic: 'Mythisch',
}

function item(cat: Category, r: Raw): Item {
  const img =
    cat === 'track' ? r.albumArt :
    cat === 'br' ? (r.images?.featured || r.images?.icon || r.images?.smallIcon) :
    (r.images?.large || r.images?.small || r.images?.icon || r.images?.featured)
  const rarity = r.rarity?.value ?? (cat === 'track' ? 'track' : 'common')
  return {
    key: `${cat}:${String(r.id).toLowerCase()}`,
    name: cat === 'track' ? r.title : r.name,
    type: cat === 'track' ? `Jam Track · ${r.artist}` : (r.type?.displayValue ?? cat),
    rarity,
    rarityName: r.series?.value ?? r.rarity?.displayValue ?? RARITY_DE[rarity] ?? '',
    series: r.series?.backendValue,
    img: img ?? '',
    cat,
    desc: r.description || undefined,
    set: r.set?.text || undefined,
  }
}

const KEYS: [string, Category][] = [
  ['brItems', 'br'], ['tracks', 'track'], ['instruments', 'instrument'], ['cars', 'car'], ['legoKits', 'lego'],
]

export function normalizeEntry(e: Raw): Offer | null {
  const items: Item[] = []
  for (const [k, cat] of KEYS) for (const r of e[k] ?? []) items.push(item(cat, r))
  if (!items.length || !e.inDate || !e.outDate) return null
  // Doppelte Items innerhalb eines Angebots zusammenfassen
  const uniq = [...new Map(items.map(i => [i.key, i])).values()]
  const tileN = Number(/Size_(\d)_x/.exec(e.tileSize ?? '')?.[1] ?? 1)
  const render = e.newDisplayAsset?.renderImages?.[0]?.image as string | undefined
  const colors = ['color1', 'color2', 'color3'].map(c => e.colors?.[c]).filter(Boolean).map((c: string) => '#' + c.slice(0, 6))
  return {
    id: `${e.offerId}@${dayFromIso(e.inDate)}`,
    in: dayFromIso(e.inDate),
    last: lastDayFromOut(e.outDate),
    out: new Date(e.outDate).toISOString(),
    price: e.finalPrice ?? 0,
    regular: e.regularPrice ?? e.finalPrice ?? 0,
    name: e.bundle?.name ?? uniq[0].name,
    bundle: !!e.bundle || uniq.length > 1,
    banner: e.banner?.value || undefined,
    section: e.layout?.name ?? 'Shop',
    sectionIdx: e.layout?.index ?? 999,
    sort: e.sortPriority ?? 0,
    tile: tileN,
    colors,
    img: e.bundle?.image || render || uniq[0].img,
    items: uniq,
  }
}

export function normalizeShop(json: Raw, fetchedAt = new Date()): Shop {
  const d = json?.data
  if (!d || !Array.isArray(d.entries)) throw new Error('Unerwartete Antwort der Shop-API')
  const offers: Offer[] = []
  const seen = new Set<string>()
  for (const e of d.entries) {
    const o = normalizeEntry(e)
    if (o && !seen.has(o.id)) { seen.add(o.id); offers.push(o) }
  }
  return {
    day: d.date ? shopDay(new Date(d.date)) : shopDay(fetchedAt),
    hash: d.hash ?? '',
    fetchedAt: fetchedAt.toISOString(),
    vbuck: d.vbuckIcon ?? 'https://fortnite-api.com/images/vbuck.png',
    offers,
  }
}

/** Schlanke Kopie für die Historie (ohne Beschreibungstexte). */
export function slim(o: Offer): Offer {
  return { ...o, items: o.items.map(({ desc: _d, set: _s, ...rest }) => rest) }
}
