import { useMemo, useState } from 'react'
import type { Offer } from '../lib/types.ts'
import type { DayStat } from '../lib/history.ts'
import type { Plan } from '../lib/planner.ts'
import { dayLabel } from '../lib/time.ts'
import { euro, fmtEur, fmtNum } from '../lib/value.ts'
import { Tile } from './Tile.tsx'
import { PlanStrip } from './Stage.tsx'

interface Props {
  plan: Plan
  onDay: (d: string) => void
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

const eur = (v: number) => fmtEur(euro(v, 'small'))

export function Stats({ plan, onDay, stats, vbuck, today, now, owned, onOpen }: Props) {
  const [sel, setSel] = useState<string | null>(null)
  const [sort, setSort] = useState<'date' | 'value'>('date')

  // Entscheidend ist, was an dem Tag NEU dazukam
  const best = useMemo(() => stats.reduce<DayStat | null>((b, s) => (!b || s.newTotal > b.newTotal ? s : b), null), [stats])
  const max = Math.max(1, ...stats.map(s => s.newTotal))
  const rows = sort === 'date' ? [...stats].reverse() : [...stats].sort((a, b) => b.newTotal - a.newTotal)
  const sumNew = stats.reduce((s, d) => s + d.newTotal, 0)

  const day = sel ? stats.find(s => s.day === sel) : null
  if (day) {
    const fresh = new Set(day.newOffers.map(o => o.id))
    const ordered = [...day.offers].sort((a, b) => Number(fresh.has(b.id)) - Number(fresh.has(a.id)) || b.price - a.price)
    return (
      <div className="wrap">
        <button className="btn ghost back" onClick={() => setSel(null)}>← Alle Tage</button>
        <h1 className="page-title">{dayLabel(day.day, true)}</h1>
        <p className="lead">
          Neu an diesem Tag: {fmtNum(day.newItems)} Items für <b className="num">{fmtNum(day.newTotal)} V-Bucks</b> (≈ {eur(day.newTotal)}).
          {' '}Insgesamt im Shop: {fmtNum(day.items)} Items, {fmtNum(day.total)} V-Bucks (≈ {eur(day.total)}).
        </p>
        <div className="grid">
          {ordered.map(o => (
            <Tile key={o.id} offer={o} vbuck={vbuck} today={day.day} now={now} got={o.items.every(i => owned.has(i.key))} onOpen={onOpen} />
          ))}
        </div>
        <p className="note">Oben stehen die Angebote, die an diesem Tag neu waren. Die Restzeit bezieht sich auf heute ({dayLabel(today)}).</p>
      </div>
    )
  }

  return (
    <div className="wrap">
      <section className="planbox">
        <PlanStrip plan={plan} onDay={onDay} />
        <p className="pnote">Tipp auf einen Tag, um im Shop zu sehen, was dir fehlt und an dem Tag verschwindet.</p>
      </section>

      <h1 className="page-title">{best && best.newTotal > 0 ? `Bester Tag: ${dayLabel(best.day)}` : 'Statistik'}</h1>
      <p className="lead">Pro Shop-Tag der Wert der Sachen, die neu dazukamen. Euro gerechnet mit den kleinen Paketen (800 V-Bucks für 8,99 €).</p>

      {best && best.newTotal > 0 && (
        <button className="best" style={{ width: '100%', textAlign: 'left', color: 'inherit', gridTemplateColumns: 'minmax(0,1fr)' }} onClick={() => setSel(best.day)}>
          <div>
            <div className="lbl">Neu am {dayLabel(best.day, true)}</div>
            <div className="big num">{eur(best.newTotal)}</div>
            <div className="lbl"><span className="num">{fmtNum(best.newTotal)}</span> V-Bucks · {fmtNum(best.newItems)} neue Items</div>
            <div className="thumbs">{topImages(best.newOffers).map(src => <img key={src} src={src} alt="" loading="lazy" />)}</div>
          </div>
        </button>
      )}
      {stats.length > 1 && <p className="note">Seit Beginn der Aufzeichnung kamen Sachen für {fmtNum(sumNew)} V-Bucks (≈ {eur(sumNew)}) neu in den Shop.</p>}

      <div className="chips" style={{ paddingTop: 14 }}>
        <button className={`chip${sort === 'date' ? ' on' : ''}`} onClick={() => setSort('date')}>Nach Datum</button>
        <button className={`chip${sort === 'value' ? ' on' : ''}`} onClick={() => setSort('value')}>Nach Wert</button>
      </div>
      <div className="rows">
        {rows.map(s => (
          <button key={s.day} className={`row${s === best && s.newTotal > 0 ? ' top1' : ''}`} onClick={() => setSel(s.day)}>
            <span className="d">{dayLabel(s.day)}</span>
            <span className="track"><i className="n" style={{ width: `${(s.newTotal / max) * 100}%` }} /></span>
            <span className="v num">{eur(s.newTotal)}<small>{fmtNum(s.newTotal)} V-Bucks · {fmtNum(s.newItems)} neu</small></span>
          </button>
        ))}
      </div>
      {stats.length <= 1 && <p className="note">Die Aufzeichnung läuft seit heute. Ab morgen kannst du hier die Tage vergleichen.</p>}
    </div>
  )
}
