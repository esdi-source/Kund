import { useEffect } from 'react'
import type { Offer } from '../lib/types.ts'
import { berlinWeekday, dayLabel, clock, remaining } from '../lib/time.ts'
import { fmtNum } from '../lib/value.ts'
import { tileStyle, typeLabel } from './Tile.tsx'
import { Check, Close } from './icons.tsx'

interface Props {
  offer: Offer
  vbuck: string
  today: string
  now: number
  owned: Set<string>
  ownedBefore: Set<string>
  onClose: () => void
  onTick?: (o: Offer) => void
  onOwned?: (o: Offer) => void
}

export function Sheet({ offer: o, vbuck, today, now, owned, ownedBefore, onClose, onTick, onOwned }: Props) {
  useEffect(() => {
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose() }
    window.addEventListener('keydown', k)
    document.body.style.overflow = 'hidden'
    return () => { window.removeEventListener('keydown', k); document.body.style.overflow = '' }
  }, [onClose])

  const got = o.items.every(i => owned.has(i.key))
  const out = new Date(o.out)
  const first = o.items[0]
  const live = o.last >= today
  const gone = new Date(Math.ceil(out.getTime() / 60000) * 60000)
  const vanishDay = berlinWeekday(gone)
  const wasOwnedBefore = o.items.every(i => ownedBefore.has(i.key))

  return (
    <div className="scrim" onClick={onClose}>
      <div className="sheet" role="dialog" aria-modal="true" aria-label={o.name} onClick={e => e.stopPropagation()}>
        <div className="hero" style={tileStyle(o)}>
          <div className="bg" />
          {o.img && <img src={o.img} alt="" />}
          <button className="close" onClick={onClose} aria-label="Schließen"><Close /></button>
        </div>
        <div className="sbody">
          <h3>{o.name}</h3>
          <div className="meta">
            {typeLabel(o)}{o.items.length === 1 && first.rarityName ? ` · ${first.rarityName}` : ''}{o.items.length === 1 && first.set ? ` · ${first.set}` : ''}
          </div>
          {o.items.length === 1 && first.desc && <p className="desc">{first.desc}</p>}

          <div className="facts">
            <div>
              <b className="vb"><img src={vbuck} alt="" /><span className="num">{fmtNum(o.price)}</span></b>
              <span>{o.regular > o.price ? `statt ${fmtNum(o.regular)}${o.banner ? ` · ${o.banner}` : ''}` : 'Preis im Shop'}</span>
            </div>
            <div>
              <b className="num">{live ? remaining(out.getTime() - now) : 'Vorbei'}</b>
              <span>{live ? `weg in der Nacht auf ${vanishDay}, ${clock(gone)} Uhr` : `war bis ${dayLabel(o.last)} im Shop`}</span>
            </div>
            <div>
              <b>{dayLabel(o.in)}</b>
              <span>im Shop seit</span>
            </div>
            <div>
              <b>{dayLabel(o.last)}</b>
              <span>letzter Tag</span>
            </div>
          </div>

          {o.items.length > 1 && (
            <div className="contents">
              <h4>Enthalten</h4>
              <ul>
                {o.items.map(i => (
                  <li key={i.key} className={owned.has(i.key) ? 'got' : ''}>
                    {i.img ? <img src={i.img} alt="" loading="lazy" /> : <div style={{ aspectRatio: 1 }} />}
                    <div>{i.name}<small>{i.type}</small></div>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {onTick && (
            <div className="sactions">
              <button className={`btn${got ? '' : ' primary'}`} onClick={() => onTick(o)}>
                <Check />{got ? 'Haken entfernen' : 'Eingesammelt'}
              </button>
            </div>
          )}
          {onOwned && !got && (
            <button className="link" onClick={() => onOwned(o)}>Hatte ich schon vor dem Token (zählt nicht als gespart)</button>
          )}
          {got && wasOwnedBefore && <p className="note">Als „hatte ich schon“ markiert, zählt nicht zum Gesparten.</p>}
        </div>
      </div>
    </div>
  )
}
