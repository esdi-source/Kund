import { useState } from 'react'
import type { Profile } from '../lib/store.ts'
import { TOKEN_END, TOKEN_START, TOKEN_WEEKS, VBUCK_PACKS } from '../lib/config.ts'
import { dateTime, dayLabel, remaining, shopDay } from '../lib/time.ts'
import { euro, fmtEur, fmtEur2, fmtNum } from '../lib/value.ts'

interface Props {
  profile: Profile
  vbuck: string
  now: number
  onLogout: () => void
  onReset: () => void
}

export function Me({ profile, vbuck, now, onLogout, onReset }: Props) {
  const [confirm, setConfirm] = useState(false)
  const entries = Object.entries(profile.items)
  const earned = entries.reduce((s, [, e]) => s + e.v, 0)
  const collected = entries.filter(([, e]) => !e.owned)
  const days = new Set(collected.map(([, e]) => shopDay(new Date(e.t))))

  const total = TOKEN_END.getTime() - TOKEN_START.getTime()
  const used = Math.min(1, Math.max(0, (now - TOKEN_START.getTime()) / total))
  const left = TOKEN_END.getTime() - now

  const byDay = new Map<string, [string, (typeof entries)[number][1]][]>()
  for (const [k, e] of [...collected].sort((a, b) => b[1].t - a[1].t)) {
    const d = shopDay(new Date(e.t))
    if (!byDay.has(d)) byDay.set(d, [])
    byDay.get(d)!.push([k, e])
  }

  return (
    <div className="wrap">
      <h1 className="page-title">{profile.name}</h1>
      <p className="lead">So viel hast du mit dem Token schon eingesammelt.</p>

      <section className="wallet">
        <div className="big num"><img src={vbuck} alt="" />{fmtNum(earned)}</div>
        <div className="eur">
          ≈ {fmtEur(euro(earned, 'large'))} Echtgeld
          <small>gerechnet mit dem größten Paket ({fmtNum(VBUCK_PACKS.large.vbucks)} V-Bucks für {fmtEur2(VBUCK_PACKS.large.eur)}). Mit kleinen Paketen wären es {fmtEur(euro(earned, 'small'))}.</small>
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

      <section className="log">
        <h2>Verlauf</h2>
        {byDay.size === 0 && <p className="note">Noch nichts eingesammelt. Tipp im Shop auf „Alles eingesammelt“, wenn du durch bist, oder setz einzelne Haken.</p>}
        {[...byDay.entries()].slice(0, 30).map(([d, list]) => (
          <div key={d}>
            <div className="lday">{dayLabel(d, true)} · {fmtNum(list.reduce((s, [, e]) => s + e.v, 0))} V-Bucks</div>
            {list.slice(0, 40).map(([k, e]) => (
              <div className="li" key={k}><span>{e.n}</span><span className="num">{fmtNum(e.v)}</span></div>
            ))}
            {list.length > 40 && <div className="li"><span>… und {list.length - 40} weitere</span><span /></div>}
          </div>
        ))}
      </section>

      <div className="sactions" style={{ marginTop: 24 }}>
        <button className="btn" onClick={onLogout}>Name wechseln</button>
        <button className="btn ghost" onClick={() => setConfirm(true)}>Alle Haken löschen</button>
      </div>

      {confirm && (
        <div className="scrim" onClick={() => setConfirm(false)}>
          <div className="dialog" onClick={e => e.stopPropagation()}>
            <h3>Alle Haken löschen?</h3>
            <p>Dein Verlauf und die gesparten V-Bucks von {profile.name} werden auf diesem Gerät gelöscht.</p>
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
