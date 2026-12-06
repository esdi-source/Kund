import { useEffect, useMemo, useState } from 'react'
import { usage, type UsageEvent } from '../lib/usage.ts'
import { mergeReports, pollNtfy, type Report, type UsageFile } from '../lib/remote.ts'
import { addDays, clock, shopDay, weekdayShort } from '../lib/time.ts'

interface Props {
  now: number
  remind: string
}

const STORE = 'fnshop:remote'

function ago(ms: number): string {
  const m = Math.round(ms / 60000)
  if (m < 1) return 'gerade eben'
  if (m < 60) return `vor ${m} Min.`
  const h = Math.round(m / 60)
  if (h < 24) return `vor ${h} Std.`
  const d = Math.round(h / 24)
  return d === 1 ? 'vor 1 Tag' : `vor ${d} Tagen`
}

function loadStored(): Report[] {
  try { return JSON.parse(localStorage.getItem(STORE) ?? '[]') } catch { return [] }
}

export function Usage({ now, remind }: Props) {
  const [sent, setSent] = useState(false)
  const [reports, setReports] = useState<Report[]>(loadStored)
  const [syncErr, setSyncErr] = useState<string | null>(null)
  const [syncedAt, setSyncedAt] = useState<number | null>(null)

  // Meldungen aller Handys holen: ntfy.sh (letzte 12 h) + Archiv vom GitHub-Lauf
  useEffect(() => {
    let dead = false
    const sync = async () => {
      const parts: Report[][] = []
      let err: string | null = null
      try { parts.push(await pollNtfy('12h')) } catch (e) { err = String(e) }
      try {
        const r = await fetch('./data/usage.json', { cache: 'no-cache' })
        if (r.ok) parts.push(((await r.json()) as UsageFile).reports ?? [])
      } catch { /* Archiv fehlt noch */ }
      if (dead) return
      setReports(prev => {
        const next = mergeReports(prev, parts.flat())
        try { localStorage.setItem(STORE, JSON.stringify(next)) } catch { /* voll */ }
        return next
      })
      setSyncErr(err)
      setSyncedAt(Date.now())
    }
    sync()
    const t = setInterval(sync, 5 * 60_000)
    return () => { dead = true; clearInterval(t) }
  }, [])

  // Dieses Handy
  const minute = Math.floor(now / 60000)
  const events = useMemo<UsageEvent[]>(() => usage.events(), [minute])
  const lastOk = [...events].reverse().find(e => e.k === 'ok')
  const lastFail = [...events].reverse().find(e => e.k === 'fail')
  const failing = lastFail && (!lastOk || lastFail.t > lastOk.t)

  // Alle Namen
  const today = shopDay(new Date(now))
  const days = useMemo(() => Array.from({ length: 7 }, (_, i) => addDays(today, i - 6)), [today])
  const people = useMemo(() => {
    const m = new Map<string, Report[]>()
    for (const r of reports) {
      const k = r.n.trim().toLowerCase()
      m.set(k, [...(m.get(k) ?? []), r])
    }
    return [...m.values()].map(list => {
      const last = list[list.length - 1]
      const perDay = days.map(d => list.filter(r => shopDay(new Date(r.t)) === d).length)
      const devices = new Set(list.map(r => r.d)).size
      return { name: last.n, last, perDay, devices }
    }).sort((a, b) => b.last.t - a.last.t)
  }, [reports, days])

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
            {lastOk ? `Dieses Handy: letzte Abfrage ${ago(now - lastOk.t)} (${clock(new Date(lastOk.t))} Uhr)` : ''}
            {failing && lastFail?.m ? ` · Fehler: ${lastFail.m}` : ''}
          </span>
        </div>
      </div>

      <div className="ppl">
        <div className="phead">
          <span />
          {days.map(d => <span key={d} className={d === today ? 'now' : ''}>{weekdayShort(d)}</span>)}
        </div>
        {people.map(p => {
          const stale = now - p.last.t > 26 * 3600_000
          return (
            <div key={p.name} className="prow">
              <div className="pwho">
                <b>{p.name}</b>
                <span className={!p.last.ok || stale ? 'warn' : ''}>
                  {ago(now - p.last.t)}
                  {!p.last.ok && ' · Laden fehlgeschlagen'}
                  {p.last.ok && p.last.s === 'today' && p.last.due ? ` · ${p.last.due} heute fällig` : ''}
                  {p.devices > 1 ? ` · ${p.devices} Geräte` : ''}
                </span>
              </div>
              {p.perDay.map((c, i) => <span key={i} className={`pc${c ? ' on' : ''}`}>{c || '·'}</span>)}
            </div>
          )
        })}
        {people.length === 0 && <p className="usub" style={{ padding: '10px 12px', margin: 0 }}>Noch keine Meldungen. Sobald jemand die neue Version öffnet, erscheint er hier.</p>}
      </div>
      <p className="usub">
        Zahlen = wie oft geöffnet (Shop-Tag).
        {syncErr ? ' Abgleich gerade nicht möglich.' : syncedAt ? ` Abgeglichen ${clock(new Date(syncedAt))} Uhr.` : ' Gleiche ab…'}
      </p>

      <button className="btn primary" style={{ marginTop: 10 }} onClick={share}>Freunde erinnern</button>
      {sent && <p className="usub">Geteilt.</p>}
    </section>
  )
}
