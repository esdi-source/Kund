import { useMemo, useState } from 'react'
import type { Offer } from '../lib/types.ts'
import type { DayStat } from '../lib/history.ts'
import { dayLabel } from '../lib/time.ts'
import { euro, fmtEur, fmtNum } from '../lib/value.ts'
import { Tile } from './Tile.tsx'

interface Props {
  stats: DayStat[]
  vbuck: string
  today: string
  now: number
  owned: Set<string>
  onOpen: (o: Offer) => void
}

function topImages(offers: Offer[], n = 6): string[] {
  return [...offers].sort((a, b) => b.price - a.price).map(o => o.img).filter(Boolean).slice(0, n)
}

export function Stats({ stats, vbuck, today, now, owned, onOpen }: Props) {
  const [sel, setSel] = useState<string | null>(null)
  const [sort, setSort] = useState<'date' | 'value'>('date')

  const best = useMemo(() => stats.reduce<DayStat | null>((b, s) => (!b || s.total > b.total ? s : b), null), [stats])
  const bestNew = useMemo(() => stats.reduce<DayStat | null>((b, s) => (!b || s.newTotal > b.newTotal ? s : b), null), [stats])
  const max = Math.max(1, ...stats.map(s => s.total))
  const rows = sort === 'date' ? [...stats].reverse() : [...stats].sort((a, b) => b.total - a.total)

  const day = sel ? stats.find(s => s.day === sel) : null
  if (day) {
    const fresh = new Set(day.newOffers.map(o => o.id))
    const ordered = [...day.offers].sort((a, b) => Number(fresh.has(b.id)) - Number(fresh.has(a.id)) || b.price - a.price)
    return (
      <div className="wrap">
        <button className="btn ghost back" onClick={() => setSel(null)}>← Alle Tage</button>
        <h1 className="page-title">{dayLabel(day.day, true)}</h1>
        <p className="lead">
          {fmtNum(day.items)} Items im Shop, zusammen <b className="num">{fmtNum(day.total)} V-Bucks</b> (≈ {fmtEur(euro(day.total, 'small'))}).
          {' '}Neu an diesem Tag: {fmtNum(day.newItems)} Items für <b className="num">{fmtNum(day.newTotal)} V-Bucks</b>.
        </p>
        <div className="grid">
          {ordered.map(o => (
            <Tile key={o.id} offer={o} vbuck={vbuck} today={day.day} now={now} got={o.items.every(i => owned.has(i.key))} onOpen={onOpen} />
          ))}
        </div>
        <p className="note">„Neu“ markiert, was an diesem Tag dazukam. Die Restzeit bezieht sich auf heute ({dayLabel(today)}).</p>
      </div>
    )
  }

  return (
    <div className="wrap">
      <h1 className="page-title">{best ? `Bester Tag: ${dayLabel(best.day)}` : 'Statistik'}</h1>
      <p className="lead">Jeder Shop-Tag seit Beginn der Aufzeichnung. Der Wert ist der günstigste Preis, um alles zu kaufen, was an dem Tag im Shop war.</p>

      {best && (
        <button className="best" style={{ width: '100%', textAlign: 'left', color: 'inherit', gridTemplateColumns: 'minmax(0,1fr)' }} onClick={() => setSel(best.day)}>
          <div>
            <div className="lbl">Im Shop am {dayLabel(best.day, true)}</div>
            <div className="big num">{fmtNum(best.total)}</div>
            <div className="lbl">V-Bucks · {fmtNum(best.items)} Items · ≈ {fmtEur(euro(best.total, 'small'))}</div>
            <div className="thumbs">{topImages(best.offers).map(src => <img key={src} src={src} alt="" loading="lazy" />)}</div>
          </div>
        </button>
      )}
      {bestNew && bestNew.newTotal > 0 && (
        <p className="note">Meiste neue Items: {dayLabel(bestNew.day, true)} mit {fmtNum(bestNew.newItems)} neuen Items für {fmtNum(bestNew.newTotal)} V-Bucks.</p>
      )}

      <div className="chips" style={{ paddingTop: 14 }}>
        <button className={`chip${sort === 'date' ? ' on' : ''}`} onClick={() => setSort('date')}>Nach Datum</button>
        <button className={`chip${sort === 'value' ? ' on' : ''}`} onClick={() => setSort('value')}>Nach Wert</button>
      </div>
      <div className="legend"><span><i style={{ background: 'var(--yellow)' }} />neu an dem Tag</span><span><i style={{ background: '#6f7ca3' }} />schon vorher im Shop</span></div>
      <div className="rows">
        {rows.map(s => (
          <button key={s.day} className={`row${s === best ? ' top1' : ''}`} onClick={() => setSel(s.day)}>
            <span className="d">{dayLabel(s.day)}</span>
            <span className="track" style={{ width: `${(s.total / max) * 100}%` }}>
              <i className="n" style={{ width: `${s.total ? (s.newTotal / s.total) * 100 : 0}%` }} />
              <i style={{ flex: 1 }} />
            </span>
            <span className="v num"><span className="vb"><img src={vbuck} alt="" />{fmtNum(s.total)}</span><small>{fmtNum(s.newItems)} neu</small></span>
          </button>
        ))}
      </div>
      {stats.length <= 1 && <p className="note">Die Aufzeichnung läuft seit heute. Ab morgen kannst du hier die Tage vergleichen.</p>}
    </div>
  )
}
