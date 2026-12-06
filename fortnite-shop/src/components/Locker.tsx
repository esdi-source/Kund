import { useMemo, useState, type CSSProperties } from 'react'
import type { Item, Offer } from '../lib/types.ts'
import type { Entry } from '../lib/store.ts'
import { dayLabel, shopDay } from '../lib/time.ts'
import { fmtNum } from '../lib/value.ts'

/** Hintergrundfarben wie im Spind: Seltenheit bzw. Reihe */
const RARITY: Record<string, [string, string]> = {
  common: ['#b4b4b4', '#5a5a5a'], uncommon: ['#7ad330', '#1c6b17'], rare: ['#3cc9ff', '#144a8c'],
  epic: ['#c76bff', '#4a1e8a'], legendary: ['#f39a3b', '#7a321a'], mythic: ['#f8d75a', '#8a6a12'],
  exotic: ['#7ff0ff', '#1d6b88'], marvel: ['#e33f3f', '#5e0f12'], dc: ['#4f7cf0', '#132a6b'],
  dark: ['#ff4fd8', '#3c0c55'], icon: ['#3fd9d3', '#0f5156'], gaminglegends: ['#6d6bff', '#21195e'],
  starwars: ['#2e64c9', '#05101f'], shadow: ['#717171', '#151515'], slurp: ['#2fe0d0', '#0d5b7a'],
  frozen: ['#bfe6ff', '#4b84b0'], lava: ['#ff8f3a', '#701515'], track: ['#9a6cff', '#2a1563'],
}

const ORDER = ['Outfit', 'Rücken-Accessoire', 'Spitzhacke', 'Hängegleiter', 'Emote', 'Kondensstreifen', 'Verpackung',
  'Begleiter', 'Schuhe', 'Musik', 'Lade-Bildschirm', 'Spray', 'Emoticon', 'Jam Tracks', 'Instrumente', 'Autos', 'LEGO']

function group(i: Item): string {
  if (i.cat === 'track') return 'Jam Tracks'
  if (i.cat === 'instrument') return 'Instrumente'
  if (i.cat === 'car') return 'Autos'
  if (i.cat === 'lego') return 'LEGO'
  return i.type
}

const RANK = ['common', 'uncommon', 'rare', 'epic', 'legendary', 'mythic']
const rank = (r: string) => (RANK.includes(r) ? RANK.indexOf(r) : 6)

interface LockerItem { key: string; entry: Entry; item: Item | null; offer: Offer | null }
type Sort = 'new' | 'value' | 'name' | 'rarity'

interface Props {
  items: Record<string, Entry>
  offers: Offer[]
  vbuck: string
  onOpen: (o: Offer) => void
}

const PAGE = 60

export function Locker({ items, offers, vbuck, onOpen }: Props) {
  const [filter, setFilter] = useState('Alle')
  const [sort, setSort] = useState<Sort>('new')
  const [limit, setLimit] = useState(PAGE)

  // Item-Daten aus allen bekannten Angeboten; bevorzugt das Einzelangebot des Items
  const lookup = useMemo(() => {
    const m = new Map<string, { item: Item; offer: Offer }>()
    for (const o of offers) for (const i of o.items) {
      const cur = m.get(i.key)
      if (!cur || (o.items.length === 1 && cur.offer.items.length > 1)) m.set(i.key, { item: i, offer: o })
    }
    return m
  }, [offers])

  const all: LockerItem[] = useMemo(() => Object.entries(items).map(([key, entry]) => {
    const l = lookup.get(key)
    return { key, entry, item: l?.item ?? null, offer: l?.offer ?? null }
  }), [items, lookup])

  const groups = useMemo(() => {
    const c = new Map<string, number>()
    for (const x of all) { const g = x.item ? group(x.item) : 'Sonstiges'; c.set(g, (c.get(g) ?? 0) + 1) }
    return [...c.entries()].sort((a, b) => {
      const ia = ORDER.indexOf(a[0]), ib = ORDER.indexOf(b[0])
      return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a[0].localeCompare(b[0])
    })
  }, [all])

  const shown = useMemo(() => {
    const list = all.filter(x => filter === 'Alle' || (x.item ? group(x.item) : 'Sonstiges') === filter)
    const name = (x: LockerItem) => x.item?.name ?? x.entry.n
    list.sort((a, b) =>
      sort === 'new' ? b.entry.t - a.entry.t || name(a).localeCompare(name(b)) :
      sort === 'value' ? b.entry.v - a.entry.v :
      sort === 'name' ? name(a).localeCompare(name(b), 'de') :
      rank(b.item?.rarity ?? '') - rank(a.item?.rarity ?? '') || name(a).localeCompare(name(b), 'de'))
    return list
  }, [all, filter, sort])

  const chips: [string, number][] = [['Alle', all.length], ...groups]
  const sorts: [Sort, string][] = [['new', 'Neueste'], ['value', 'Wert'], ['rarity', 'Seltenheit'], ['name', 'A–Z']]

  let lastDay = ''
  return (
    <section className="locker">
      <div className="lhead">
        <h2>Spind<span className="num">{fmtNum(all.length)}</span></h2>
        <label className="sortsel">
          <span>Sortieren</span>
          <select value={sort} onChange={e => setSort(e.target.value as Sort)}>
            {sorts.map(([v, l]) => <option key={v} value={v}>{l}</option>)}
          </select>
        </label>
      </div>
      <div className="chips">
        {chips.map(([g, n]) => (
          <button key={g} className={`chip${filter === g ? ' on' : ''}`} onClick={() => { setFilter(g); setLimit(PAGE) }}>
            {g}<em className="num">{n}</em>
          </button>
        ))}
      </div>

      {all.length === 0 && <p className="note">Noch leer. Alles, was du einsammelst, landet hier.</p>}

      <div className="lgrid">
        {shown.slice(0, limit).map(x => {
          const r = x.item?.rarity ?? 'common'
          const [c1, c2] = RARITY[r] ?? RARITY.common
          const day = shopDay(new Date(x.entry.t))
          const header = sort === 'new' && day !== lastDay
          lastDay = day
          return [
            header && <div key={'h' + day} className="lday">{dayLabel(day, true)}</div>,
            <button
              key={x.key}
              className={`litem${x.entry.owned ? ' had' : ''}`}
              style={{ '--r1': c1, '--r2': c2 } as CSSProperties}
              onClick={() => x.offer && onOpen(x.offer)}
              aria-label={x.item?.name ?? x.entry.n}
            >
              {x.item?.img && <img src={x.item.img} alt="" loading="lazy" decoding="async" />}
              <span className="lname">{x.item?.name ?? x.entry.n}</span>
              <span className="lval">
                {x.entry.owned ? 'hatte ich' : <><img src={vbuck} alt="" />{fmtNum(x.entry.v)}</>}
              </span>
            </button>,
          ]
        })}
      </div>
      {shown.length > limit && (
        <button className="btn more" onClick={() => setLimit(l => l + PAGE * 2)}>Mehr zeigen ({fmtNum(shown.length - limit)} weitere)</button>
      )}
    </section>
  )
}
