import { useRef, useState } from 'react'
import type { Profile } from '../lib/store.ts'
import { VBUCK_PACKS } from '../lib/config.ts'
import type { Token } from '../lib/tokens.ts'
import { dateTime, remaining, shopDay } from '../lib/time.ts'
import type { Offer } from '../lib/types.ts'
import { Locker } from './Locker.tsx'
import { Usage } from './Usage.tsx'
import { isAdmin, setAdmin } from '../lib/usage.ts'

const ADMIN_START = isAdmin()
import { euro, fmtEur, fmtEur2, fmtNum } from '../lib/value.ts'

interface Props {
  profile: Profile
  vbuck: string
  now: number
  onLogout: () => void
  onReset: () => void
  offers: Offer[]
  onOpen: (o: Offer) => void
  tokens: Token[]
  onSecond: (d: Date | null) => void
  remind: string
}

export function Me({ profile, vbuck, now, onLogout, onReset, offers, onOpen, tokens, onSecond, remind }: Props) {
  const [confirm, setConfirm] = useState(false)
  const [admin, setAdminState] = useState(ADMIN_START)
  const taps = useRef<number[]>([])
  // 7× schnell auf den Namen tippen schaltet die private Ansicht an/aus
  const tapName = () => {
    const t = Date.now()
    taps.current = [...taps.current.filter(x => t - x < 3000), t]
    if (taps.current.length >= 7) { taps.current = []; setAdmin(!admin); setAdminState(!admin) }
  }
  const entries = Object.entries(profile.items)
  const earned = entries.reduce((s, [, e]) => s + e.v, 0)
  const collected = entries.filter(([, e]) => !e.owned)
  const days = new Set(collected.map(([, e]) => shopDay(new Date(e.t))))

  const [askSecond, setAskSecond] = useState(false)
  const second = tokens.find(t => t.n === 2)

  return (
    <div className="wrap">
      <h1 className="page-title" onClick={tapName}>{profile.name}</h1>
      <p className="lead">So viel hast du mit dem Token schon eingesammelt.</p>

      <section className="wallet">
        <div className="big num"><img src={vbuck} alt="" />{fmtNum(earned)}</div>
        <div className="eur">
          ≈ {fmtEur(euro(earned, 'small'))} Echtgeld
          <small>gerechnet mit den kleinen Paketen ({fmtNum(VBUCK_PACKS.small.vbucks)} V-Bucks für {fmtEur2(VBUCK_PACKS.small.eur)}).<br />Mit den großen Paketen ({fmtNum(VBUCK_PACKS.large.vbucks)} V-Bucks für {fmtEur2(VBUCK_PACKS.large.eur)}): {fmtEur(euro(earned, 'large'))}</small>
        </div>
        <div className="grid3">
          <div><b className="num">{fmtNum(collected.length)}</b><span>Items eingesammelt</span></div>
          <div><b className="num">{fmtNum(days.size)}</b><span>Tage im Shop</span></div>
          <div><b className="num">{fmtNum(entries.length - collected.length)}</b><span>hatte ich schon</span></div>
        </div>
      </section>

      {tokens.map(t => {
        const used = Math.min(1, Math.max(0, (now - t.start.getTime()) / (t.end.getTime() - t.start.getTime())))
        const left = t.end.getTime() - now
        const state = now < t.start.getTime() ? 'startet bald' : left > 0 ? `noch ${remaining(left)}` : 'abgelaufen'
        return (
          <section className="token" key={t.n}>
            <div className="trow">
              <b className="num">{state}</b>
              <span>{t.n}. Token · 2 Wochen</span>
            </div>
            <div className="meter"><i style={{ width: `${used * 100}%` }} /></div>
            <div className="tsub">{dateTime(t.start)} bis {dateTime(t.end)} Uhr</div>
            {t.n === 2 && <button className="link" onClick={() => onSecond(null)}>Falsch eingetragen? Zurücksetzen</button>}
          </section>
        )
      })}
      {!second && (
        <section className="token">
          <div className="trow"><b>Noch nicht eingesetzt</b><span>2. Token · 2027</span></div>
          <p className="tsub" style={{ margin: '8px 0 12px' }}>Tipp hier, sobald ihr den zweiten Token einsetzt. Ab dann zählt die App wieder 2 Wochen und sagt dir, wann du rein musst.</p>
          <button className="btn primary" onClick={() => setAskSecond(true)}>Zweiten Token eingesetzt</button>
        </section>
      )}
      {askSecond && (
        <div className="scrim" onClick={() => setAskSecond(false)}>
          <div className="dialog" onClick={e => e.stopPropagation()}>
            <h3>Zweiten Token starten?</h3>
            <p>Der Token läuft dann ab jetzt ({dateTime(new Date(now))} Uhr) genau 2 Wochen.</p>
            <div className="sactions">
              <button className="btn" onClick={() => setAskSecond(false)}>Abbrechen</button>
              <button className="btn primary" onClick={() => { onSecond(new Date()); setAskSecond(false) }}>Jetzt starten</button>
            </div>
          </div>
        </div>
      )}

      {admin && <Usage now={now} remind={remind} />}

      <Locker items={profile.items} offers={offers} vbuck={vbuck} onOpen={onOpen} />

      <div className="sactions" style={{ marginTop: 24 }}>
        <button className="btn" onClick={onLogout}>Name wechseln</button>
        <button className="btn ghost" onClick={() => setConfirm(true)}>Alle Haken löschen</button>
      </div>

      {confirm && (
        <div className="scrim" onClick={() => setConfirm(false)}>
          <div className="dialog" onClick={e => e.stopPropagation()}>
            <h3>Alle Haken löschen?</h3>
            <p>Dein Spind und die gesparten V-Bucks von {profile.name} werden auf diesem Gerät gelöscht.</p>
            <div className="sactions">
              <button className="btn" onClick={() => setConfirm(false)}>Abbrechen</button>
              <button className="btn danger" onClick={() => { onReset(); setConfirm(false) }}>Löschen</button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
