import { useState } from 'react'
import type { Profile } from '../lib/store.ts'
import { TOKEN_END, TOKEN_START, TOKEN_WEEKS, VBUCK_PACKS } from '../lib/config.ts'
import { dateTime, remaining, shopDay } from '../lib/time.ts'
import type { Offer } from '../lib/types.ts'
import { Locker } from './Locker.tsx'
import { euro, fmtEur, fmtEur2, fmtNum } from '../lib/value.ts'

interface Props {
  profile: Profile
  vbuck: string
  now: number
  onLogout: () => void
  onReset: () => void
  offers: Offer[]
  onOpen: (o: Offer) => void
}

export function Me({ profile, vbuck, now, onLogout, onReset, offers, onOpen }: Props) {
  const [confirm, setConfirm] = useState(false)
  const entries = Object.entries(profile.items)
  const earned = entries.reduce((s, [, e]) => s + e.v, 0)
  const collected = entries.filter(([, e]) => !e.owned)
  const days = new Set(collected.map(([, e]) => shopDay(new Date(e.t))))

  const total = TOKEN_END.getTime() - TOKEN_START.getTime()
  const used = Math.min(1, Math.max(0, (now - TOKEN_START.getTime()) / total))
  const left = TOKEN_END.getTime() - now

  return (
    <div className="wrap">
      <h1 className="page-title">{profile.name}</h1>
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

      <section className="token">
        <div style={{ display: 'flex', justifyContent: 'space-between', gap: 12, alignItems: 'baseline', flexWrap: 'wrap' }}>
          <b className="num">{left > 0 ? `noch ${remaining(left)}` : 'abgelaufen'}</b>
          <span style={{ color: 'var(--mute)', fontSize: 14 }}>Token, {TOKEN_WEEKS} Wochen</span>
        </div>
        <div className="meter"><i style={{ width: `${used * 100}%` }} /></div>
        <div style={{ color: 'var(--mute)', fontSize: 14 }}>Läuft bis {dateTime(TOKEN_END)} Uhr</div>
      </section>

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
