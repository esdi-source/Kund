import type { CSSProperties } from 'react'
import type { Offer } from '../lib/types.ts'
import { remaining } from '../lib/time.ts'
import { fmtNum } from '../lib/value.ts'
import { Check } from './icons.tsx'

export function tileStyle(o: Offer): CSSProperties {
  const [c1, c2, c3] = o.colors
  return { '--c1': c1 ?? '#2d3858', '--c2': c2 ?? c1 ?? '#4b5a86', '--c3': c3 ?? c1 ?? '#151b2e' } as CSSProperties
}

export function typeLabel(o: Offer): string {
  if (o.items.length > 1) return `${o.items.length} Items`
  return o.items[0].type
}

interface Props {
  offer: Offer
  vbuck: string
  today: string
  now: number
  got: boolean
  onOpen: (o: Offer) => void
  onTick?: (o: Offer) => void
}

export function Tile({ offer: o, vbuck, today, now, got, onOpen, onTick }: Props) {
  const leftMs = Date.parse(o.out) - now
  const isNew = o.in === today
  const wide = o.tile >= 2
  return (
    <div
      className={`tile${wide ? ' wide' : ''}${got ? ' got' : ''}${o.items[0].cat === 'track' ? ' track' : ''}`}
      style={tileStyle(o)}
      role="button"
      tabIndex={0}
      onClick={() => onOpen(o)}
      onKeyDown={e => { if (e.key === 'Enter') onOpen(o) }}
    >
      <div className="bg" />
      {o.img && <img className="art" src={o.img} alt="" loading="lazy" decoding="async" />}
      <div className="badges">
        {isNew && <span className="badge">Neu</span>}
      </div>
      {onTick && (
        <button
          className="tick"
          aria-label={got ? 'Als nicht eingesammelt markieren' : 'Als eingesammelt markieren'}
          aria-pressed={got}
          onClick={e => { e.stopPropagation(); onTick(o) }}
        >
          <i><Check /></i>
        </button>
      )}
      <div className="info">
        <div className="nm">{o.name}</div>
        <div className="ty">{typeLabel(o)}</div>
        <div className="pr">
          <span className="vb">
            <img src={vbuck} alt="" />
            <span className="num">{fmtNum(o.price)}</span>
            {o.regular > o.price && <s className="num">{fmtNum(o.regular)}</s>}
          </span>
          <span className={`left${o.last === today ? ' hot' : ''}`}>{remaining(leftMs)}</span>
        </div>
      </div>
    </div>
  )
}
