import type { Plan } from '../lib/planner.ts'
import { addDays, clock, diffDays, remaining, weekdayLong, weekdayShort } from '../lib/time.ts'
import { fmtNum } from '../lib/value.ts'
import { Check } from './icons.tsx'

interface Props {
  plan: Plan
  now: number
  newCount: number
  newValue: number
  fetchedAt: Date | null
  minDur: number
  daySel: string | null
  loading: boolean
  onDay: (d: string | null) => void
  onFilter: (f: 'new' | 'missing' | 'today') => void
  onCollectAll: () => void
  onRetry: () => void
  tokenEndAt: Date | null
  hasSecond: boolean
}

function visitText(day: string, today: string): string {
  const d = diffDays(today, day)
  if (d <= 0) return 'heute'
  if (d === 1) return 'morgen'
  if (d === 2) return 'übermorgen'
  return `am ${weekdayLong(day)}`
}

export function Stage({ plan: p, now, newCount, newValue, fetchedAt, minDur, daySel, loading, onDay, onFilter, onCollectAll, onRetry, tokenEndAt, hasSecond }: Props) {
  const toDeadline = p.deadline.getTime() - now
  const max = Math.max(1, ...p.strip.map(s => s.offers.length))
  const missingItems = p.missing.length

  let head: string
  let body: React.ReactNode
  let why: React.ReactNode = null
  if (p.state === 'today') {
    head = 'Heute noch einsammeln'
    body = p.tokenEndsToday
      ? <>Dein Token endet heute um {clock(p.deadline)} Uhr. Hol dir vorher alles, was du willst.</>
      : <>{p.dueToday.length === 1 ? '1 Angebot, das dir fehlt, verschwindet' : `${p.dueToday.length} Angebote, die dir fehlen, verschwinden`} heute Nacht um {clock(p.deadline)} Uhr. Wert zusammen: <b className="num">{fmtNum(p.dueTodayValue)} V-Bucks</b>.</>
  } else if (p.state === 'ok') {
    const free = diffDays(p.today, p.nextVisit)
    head = free <= 1 ? 'Heute kannst du aussetzen' : free === 2 ? 'Heute und morgen frei' : `Frei bis ${weekdayLong(addDays(p.nextVisit, -1))}`
    body = <>Spätestens <b>{visitText(p.nextVisit, p.today)}</b> wieder in den Shop.</>
    why = p.byToken
      ? <>Dann endet dein Token um {clock(tokenEndAt!)} Uhr. Hol vorher alles, was du noch willst.</>
      : p.byBuffer
      ? <>Alles, was dir fehlt, bleibt länger. Neue Items blieben bisher mindestens {minDur} Tage im Shop, mit einem Tag Puffer.</>
      : <>Dann verschwinden die nächsten Items, die dir fehlen.</>
  } else if (p.state === 'ended') {
    head = 'Kein Token aktiv'
    body = hasSecond
      ? <>Beide Tokens sind abgelaufen. Den Shop kannst du hier trotzdem weiter verfolgen.</>
      : <>Der erste Token ist abgelaufen. Wenn ihr den zweiten Token einsetzt, tipp unter „Ich“ auf „Zweiten Token eingesetzt“. Dann läuft hier alles wieder.</>
  } else {
    head = loading ? 'Shop wird geprüft' : 'Noch keine Entwarnung'
    body = p.staleReason === 'old-day'
      ? <>Der Shop hat gewechselt, die neuen Daten sind noch nicht da. Bis sie geladen sind, gibt es keine Entwarnung.</>
      : p.staleReason === 'no-data'
        ? <>Die Shop-Daten konnten noch nicht geladen werden. Schau zur Sicherheit im Spiel nach.</>
        : <>Die Daten sind älter als 20 Minuten und werden gerade neu geladen.</>
    why = !loading && <button className="btn ghost" style={{ marginTop: 12, borderColor: 'rgba(255,255,255,.4)' }} onClick={onRetry}>Neu laden</button>
  }

  return (
    <section className="stage" aria-live="polite">
      <div className={`verdict ${p.state}`}>
        <h1>{head}</h1>
        <p>{body}</p>
        {p.state === 'today' && (
          <div className="clock num">{remaining(toDeadline, true)}<span>bis {clock(p.deadline)} Uhr</span></div>
        )}
        {why && <div className="why">{why}</div>}
      </div>

      <div className="figs">
        <button className="fig" onClick={() => onFilter('new')}><b className="num">{newCount}</b><span>neu heute</span></button>
        <button className="fig" onClick={() => onFilter('missing')}><b className="num">{missingItems}</b><span>fehlen dir</span></button>
        <button className="fig" onClick={() => onFilter('new')}><b className="num">{fmtNum(newValue)}</b><span>V-Bucks neu</span></button>
      </div>

      <div className="plan">
        <h2>Was dir fehlt, verschwindet am …</h2>
        <div className="days">
          {p.strip.map((s, i) => {
            const must = i === 0 && s.offers.length > 0
            const next = p.state !== 'stale' && s.day === p.nextVisit && !must
            return (
              <button
                key={s.day}
                className={`day${must ? ' must' : ''}${next ? ' next' : ''}${daySel === s.day ? ' sel' : ''}`}
                onClick={() => onDay(daySel === s.day ? null : s.day)}
                aria-label={`${weekdayLong(s.day)}: ${s.offers.length} Angebote verschwinden`}
              >
                <span className="wd">{i === 0 ? 'Heute' : weekdayShort(s.day)}</span>
                <span className="dn">{Number(s.day.slice(8))}</span>
                <span className="bar"><i style={{ height: `${s.offers.length ? Math.max(8, (s.offers.length / max) * 100) : 0}%` }} /></span>
                <span className="cnt num">{s.offers.length || '–'}</span>
                <span className="tag">{next ? 'spätestens' : ''}</span>
              </button>
            )
          })}
        </div>
      </div>

      <div className="collect">
        <small>
          {fetchedAt ? <>Stand {clock(fetchedAt)} Uhr · Shop-Wechsel in <span className="num">{remaining(Date.parse(p.today + 'T00:00:00Z') + 86400000 - now, true)}</span></> : 'Lade Shop …'}
        </small>
        {missingItems > 0 && p.state !== 'ended' && (
          <button className="btn primary" onClick={onCollectAll}><Check />Alles eingesammelt</button>
        )}
      </div>
    </section>
  )
}
