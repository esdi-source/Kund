import { useMemo, useState } from 'react'
import { usage, type UsageEvent } from '../lib/usage.ts'
import { addDays, clock, dayLabel, shopDay } from '../lib/time.ts'

interface Props {
  now: number
  remind: string
}

function ago(ms: number): string {
  const m = Math.round(ms / 60000)
  if (m < 1) return 'gerade eben'
  if (m < 60) return `vor ${m} Min.`
  const h = Math.round(m / 60)
  if (h < 24) return `vor ${h} Std.`
  return `vor ${Math.round(h / 24)} Tagen`
}

export function Usage({ now, remind }: Props) {
  const [sent, setSent] = useState(false)
  // bei jeder Minute neu lesen
  const minute = Math.floor(now / 60000)
  const events = useMemo<UsageEvent[]>(() => usage.events(), [minute])

  const lastOk = [...events].reverse().find(e => e.k === 'ok')
  const lastFail = [...events].reverse().find(e => e.k === 'fail')
  const failing = lastFail && (!lastOk || lastFail.t > lastOk.t)

  const today = shopDay(new Date(now))
  const first = events[0] ? shopDay(new Date(events[0].t)) : today
  const days = Array.from({ length: 7 }, (_, i) => addDays(today, -i)).filter(d => d >= first)
  const byDay = days.map(day => {
    const ev = events.filter(e => shopDay(new Date(e.t)) === day)
    const names = new Map<string, number>()
    for (const e of ev) if (e.k === 'open') names.set(e.n ?? '?', (names.get(e.n ?? '?') ?? 0) + 1)
    return { day, names: [...names.entries()], ok: ev.filter(e => e.k === 'ok').length, fail: ev.filter(e => e.k === 'fail').length }
  })
  const opens7 = byDay.reduce((s, d) => s + d.names.reduce((a, [, n]) => a + n, 0), 0)

  const share = async () => {
    try {
      if (navigator.share) { await navigator.share({ text: remind }); setSent(true); return }
    } catch { return /* abgebrochen */ }
    window.location.href = `https://wa.me/?text=${encodeURIComponent(remind)}`
  }

  return (
    <section className="usage">
      <h2>Verbindung &amp; Nutzung</h2>
      <div className={`ustatus ${failing ? 'bad' : lastOk ? 'good' : ''}`}>
        <i />
        <div>
          <b>{failing ? 'Shop konnte zuletzt nicht geladen werden' : lastOk ? 'Verbindung steht' : 'Noch keine Abfrage'}</b>
          <span>
            {lastOk ? `Letzte erfolgreiche Abfrage ${ago(now - lastOk.t)} (${clock(new Date(lastOk.t))} Uhr)` : ''}
            {failing && lastFail?.m ? ` · Fehler: ${lastFail.m}` : ''}
          </span>
        </div>
      </div>

      <p className="usub">Auf diesem Handy in den letzten 7 Tagen {opens7}× geöffnet.</p>
      <div className="udays">
        {byDay.map(d => (
          <div key={d.day} className="uday">
            <span className="d">{dayLabel(d.day)}</span>
            <span className="unames">
              {d.names.length ? d.names.map(([n, c]) => <em key={n}>{n} {c}×</em>) : <small>nicht geöffnet</small>}
            </span>
            <span className={`ok${d.fail && !d.ok ? ' bad' : ''}`}>
              {d.ok ? '✓' : d.fail ? '!' : ''}
            </span>
          </div>
        ))}
      </div>

      <button className="btn primary" style={{ marginTop: 14 }} onClick={share}>Freunde erinnern</button>
      {sent && <p className="usub">Geteilt.</p>}
    </section>
  )
}
