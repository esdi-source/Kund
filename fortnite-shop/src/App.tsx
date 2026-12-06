import { usage } from './lib/usage.ts'
import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import type { History, Offer, Shop } from './lib/types.ts'
import { INITIAL_COLLECTION, SHOP_URL } from './lib/config.ts'
import { activeToken, secondTokenStart, setSecondTokenStart, tokens } from './lib/tokens.ts'

const SEED_VERSION = 2
import { normalizeShop } from './lib/normalize.ts'
import { minDuration, plan as makePlan } from './lib/planner.ts'
import { dayStats, mergeOffers } from './lib/history.ts'
import { cover, fmtNum, keysOf } from './lib/value.ts'
import { addDays, clock, dayLabel, shopDay, weekdayLong } from './lib/time.ts'
import { store, type Profile } from './lib/store.ts'
import { initialEntries } from './lib/seed.ts'
import { Tile } from './components/Tile.tsx'
import { Stage } from './components/Stage.tsx'
import { Sheet } from './components/Sheet.tsx'
import { Stats } from './components/Stats.tsx'
import { Me } from './components/Me.tsx'
import { Login } from './components/Login.tsx'
import { MeIcon, ShopIcon, StatsIcon } from './components/icons.tsx'

type Tab = 'shop' | 'stats' | 'me'
type Filter = 'all' | 'new' | 'today' | 'missing' | `day:${string}`

async function fetchShop(): Promise<Shop> {
  const res = await fetch(SHOP_URL, { cache: 'no-store' })
  if (!res.ok) throw new Error(`Shop-API antwortet mit ${res.status}`)
  return normalizeShop(await res.json(), new Date())
}

async function fetchHistory(): Promise<History | null> {
  try {
    const res = await fetch('./data/history.json', { cache: 'no-cache' })
    return res.ok ? await res.json() : null
  } catch { return null }
}

const COLLAPSE = 12

export default function App() {
  const [profile, setProfile] = useState<Profile | null>(() => store.currentProfile())
  const [shop, setShop] = useState<Shop | null>(null)
  const [history, setHistory] = useState<History | null>(null)
  const [seen, setSeen] = useState<Offer[]>(() => store.seen())
  const [error, setError] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [now, setNow] = useState(() => Date.now())
  const [tab, setTab] = useState<Tab>('shop')
  const [filter, setFilter] = useState<Filter>('all')
  const [open, setOpen] = useState<Offer | null>(null)
  const [expanded, setExpanded] = useState<Set<string>>(new Set())
  const [toast, setToast] = useState<{ text: string; undo?: () => void } | null>(null)
  const lastFetch = useRef(0)

  const load = useCallback(async () => {
    setLoading(true)
    try {
      const s = await fetchShop()
      lastFetch.current = Date.now()
      setShop(s)
      setError(null)
      usage.result(true)
      setSeen(prev => {
        // Lokal nur die letzten 3 Wochen merken, ältere Tage liefert die Server-Historie.
        const cutoff = addDays(s.day, -21)
        const merged = mergeOffers(prev, s.offers).filter(o => o.last >= cutoff)
        store.setSeen(merged, s.day)
        return merged
      })
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Unbekannter Fehler')
      usage.result(false, e instanceof Error ? e.message : undefined)
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    load()
    fetchHistory().then(setHistory)
  }, [load])

  // Öffnen protokollieren (pro Name, auf diesem Gerät)
  const profileName = profile?.name
  useEffect(() => { if (profileName) usage.open(profileName) }, [profileName])

  // Uhr + automatische Aktualisierung: nach dem Shop-Wechsel jede Minute, sonst alle 5 Minuten.
  useEffect(() => {
    const t = setInterval(() => {
      const n = Date.now()
      setNow(n)
      const staleDay = shop && shop.day !== shopDay(new Date(n))
      const age = n - lastFetch.current
      if ((staleDay && age > 60_000) || age > 5 * 60_000) load()
    }, 1000)
    const vis = () => {
      if (document.visibilityState !== 'visible') { usage.hide(); return }
      const p = store.currentProfile()
      if (p) usage.open(p.name)
      if (Date.now() - lastFetch.current > 60_000) load()
    }
    document.addEventListener('visibilitychange', vis)
    // iOS stellt Seiten manchmal aus dem Zwischenspeicher wieder her, ohne visibilitychange
    const show = (e: PageTransitionEvent) => { if (e.persisted) vis() }
    window.addEventListener('pageshow', show)
    return () => { clearInterval(t); document.removeEventListener('visibilitychange', vis); window.removeEventListener('pageshow', show) }
  }, [load, shop])

  // Damit die Sekundenanzeige nicht die ganze Seite neu berechnet, runden wir für die Logik auf die Minute.
  const minute = Math.floor(now / 60000) * 60000
  const nowDate = useMemo(() => new Date(minute), [minute])
  const today = shopDay(nowDate)
  const offers = useMemo(() => shop?.offers ?? [], [shop])
  const owned = useMemo(() => new Set(Object.keys(profile?.items ?? {})), [profile])
  const ownedBefore = useMemo(() => new Set(Object.entries(profile?.items ?? {}).filter(([, e]) => e.owned).map(([k]) => k)), [profile])

  const allOffers = useMemo(() => mergeOffers(history?.offers ?? [], seen), [history, seen])
  const minDur = useMemo(() => minDuration(allOffers.length ? allOffers : offers, 1), [allOffers, offers])

  const [second, setSecond] = useState<Date | null>(() => secondTokenStart())
  const tokenList = useMemo(() => tokens(second), [second])
  const token = activeToken(tokenList, nowDate)
  const changeSecond = (d: Date | null) => { setSecondTokenStart(d); setSecond(d) }

  const plan = useMemo(() => makePlan({
    offers, owned, now: nowDate, dataDay: shop?.day ?? null,
    fetchedAt: shop ? new Date(shop.fetchedAt) : null, minDuration: minDur, tokenEnd: token?.end ?? new Date(0),
  }), [offers, owned, nowDate, shop, minDur, token])

  const stats = useMemo(() => {
    // Erster Tag, an dem der Shop beobachtet wurde (Server-Historie oder dieses Gerät)
    const first = [history?.firstDay, store.firstDay(), today].filter((d): d is string => !!d).sort()[0]
    return dayStats(allOffers, first, today)
  }, [allOffers, history, today])

  const save = useCallback((p: Profile) => { store.update(p); setProfile({ ...p }) }, [])

  // Einmal pro Profil: alles aus dem Shop vom 05.12. (außer Jam Tracks) als eingesammelt eintragen.
  // SEED_VERSION erhöhen, wenn sich die Berechnung ändert: alte Starteinträge werden dann neu berechnet.
  useEffect(() => {
    if (!profile || profile.seeded === SEED_VERSION || !shop) return
    const at = INITIAL_COLLECTION.at.getTime()
    const kept = Object.fromEntries(Object.entries(profile.items).filter(([, e]) => e.t !== at))
    const add = initialEntries(allOffers, new Set(Object.keys(kept)))
    if (!Object.keys(add).length) return
    profile.items = { ...add, ...kept }
    profile.seeded = SEED_VERSION
    save(profile)
  }, [profile, shop, allOffers, save])

  const toastTimer = useRef(0)
  const showToast = (text: string, undo?: () => void) => {
    setToast({ text, undo })
    window.clearTimeout(toastTimer.current)
    toastTimer.current = window.setTimeout(() => setToast(null), 6000)
  }

  const collectAll = () => {
    if (!profile || !shop) return
    const need = new Set([...keysOf(offers)].filter(k => !owned.has(k)))
    const c = cover(offers, need)
    const before = { ...profile.items }
    const names = new Map(offers.flatMap(o => o.items.map(i => [i.key, i.name] as const)))
    const t = Date.now()
    for (const k of need) profile.items[k] = { v: c.perKey.get(k) ?? 0, t, n: names.get(k) ?? k }
    save(profile)
    showToast(`${fmtNum(need.size)} Items eingesammelt · ${fmtNum(c.total)} V-Bucks`, () => { profile.items = before; save(profile); setToast(null) })
  }

  const tick = (o: Offer) => {
    if (!profile) return
    const keys = o.items.map(i => i.key)
    if (keys.every(k => owned.has(k))) {
      keys.forEach(k => delete profile.items[k])
    } else {
      const need = new Set(keys.filter(k => !owned.has(k)))
      const c = cover([o], need)
      const t = Date.now()
      for (const i of o.items) if (need.has(i.key)) profile.items[i.key] = { v: c.perKey.get(i.key) ?? 0, t, n: i.name }
    }
    save(profile)
  }

  const markOwned = (o: Offer) => {
    if (!profile) return
    const t = Date.now()
    for (const i of o.items) if (!owned.has(i.key)) profile.items[i.key] = { v: 0, t, n: i.name, owned: true }
    save(profile)
    setOpen(null)
  }

  // Öffnen melden, sobald klar ist, ob der Shop geladen werden konnte (oder nach 45 s)
  useEffect(() => {
    const p = usage.pending()
    if (!p) return
    const fresh = shop && plan.state !== 'stale'
    if (fresh || error || now - p.t > 45_000) {
      usage.report({ ok: !!fresh, s: plan.state, due: plan.dueToday.length, m: fresh ? undefined : error ?? plan.staleReason })
    }
  }, [shop, error, plan, now])

  if (!profile) {
    return <Login names={store.names()} offers={offers} onLogin={n => { setProfile(store.login(n)) }} />
  }

  const appUrl = location.origin + location.pathname
  const remind = plan.state === 'today'
    ? `Fortnite-Shop: Heute noch einsammeln! ${plan.dueToday.length} Angebote verschwinden um ${clock(plan.deadline)} Uhr. ${appUrl}`
    : plan.state === 'ended'
      ? `Fortnite-Shop: Schau mal in die App. ${appUrl}`
      : `Fortnite-Shop: Denk an den Piraten-Token! Spätestens ${dayLabel(plan.nextVisit)} wieder alles einsammeln. ${appUrl}`
  const vbuck = shop?.vbuck ?? 'https://fortnite-api.com/images/vbuck.png'
  const isGot = (o: Offer) => o.items.every(i => owned.has(i.key))
  const newOffers = offers.filter(o => o.in === today)
  const newValue = cover(offers, keysOf(newOffers)).total
  const dayFilter = filter.startsWith('day:') ? filter.slice(4) : null
  const filtered = offers.filter(o =>
    filter === 'all' ? true :
    filter === 'new' ? o.in === today :
    filter === 'today' ? o.last === today :
    filter === 'missing' ? !isGot(o) :
    !isGot(o) && o.last === dayFilter)

  const sections = new Map<string, { name: string; idx: number; offers: Offer[] }>()
  for (const o of filtered) {
    const s = sections.get(o.section) ?? { name: o.section, idx: o.sectionIdx, offers: [] }
    s.offers.push(o)
    sections.set(o.section, s)
  }
  const ordered = [...sections.values()].sort((a, b) => a.idx - b.idx)
  ordered.forEach(s => s.offers.sort((a, b) => b.sort - a.sort || b.price - a.price))

  const chips: [Filter, string, number][] = [
    ['all', 'Alles', offers.length],
    ['new', 'Neu heute', newOffers.length],
    ['today', 'Weg heute Nacht', offers.filter(o => o.last === today).length],
    ['missing', 'Fehlt mir', plan.missing.length],
  ]

  return (
    <>
      <main>
        <div className="wrap">
          <header className="top">
            <p className="brand">Shop-Tracker<small>{dayLabel(today, true)}</small></p>
            <button className="who" onClick={() => setTab('me')}><span className="avatar">{profile.name[0]?.toUpperCase()}</span>{profile.name}</button>
          </header>
        </div>

        {tab === 'shop' && (
          <div className="wrap">
            <Stage
              plan={plan} now={now} newCount={newOffers.length} newValue={newValue} fetchedAt={shop ? new Date(shop.fetchedAt) : null}
              minDur={minDur} loading={loading}
              tokenEndAt={token?.end ?? null} hasSecond={!!second}
              onCollectAll={collectAll}
              onRetry={load}
            />
            {error && <div className="error">Shop konnte nicht geladen werden ({error}). Es wird automatisch erneut versucht.</div>}

            <div className="chips" role="tablist">
              {chips.map(([f, label, n]) => (
                <button key={f} className={`chip${filter === f ? ' on' : ''}`} onClick={() => setFilter(f)}>{label}<em className="num">{n}</em></button>
              ))}
              {dayFilter && <button className="chip on" onClick={() => setFilter('all')}>Letzter Tag {dayFilter === today ? 'heute' : weekdayLong(dayFilter)} ✕</button>}
            </div>

            {!shop && !error && <div className="loading">Lade den Shop …</div>}
            {shop && filtered.length === 0 && (
              <div className="empty">{filter === 'missing' || dayFilter ? 'Nichts offen. Du hast hier alles.' : 'Keine Angebote in dieser Ansicht.'}</div>
            )}

            {ordered.map(s => {
              const isOpen = expanded.has(s.name) || filter !== 'all'
              const list = isOpen ? s.offers : s.offers.slice(0, COLLAPSE)
              return (
                <section className="sec" key={s.name}>
                  <h2>{s.name}<span className="num">{s.offers.length}</span></h2>
                  <div className="grid">
                    {list.map(o => (
                      <Tile key={o.id} offer={o} vbuck={vbuck} today={today} now={now} got={isGot(o)} onOpen={setOpen} onTick={tick} />
                    ))}
                  </div>
                  {list.length < s.offers.length && (
                    <button className="btn more" onClick={() => setExpanded(prev => new Set(prev).add(s.name))}>Alle {s.offers.length} anzeigen</button>
                  )}
                </section>
              )
            })}
          </div>
        )}

        {tab === 'stats' && <Stats plan={plan} onDay={d => { setFilter(`day:${d}`); setTab('shop'); window.scrollTo(0, 0) }} stats={stats} vbuck={vbuck} today={today} now={now} owned={owned} onOpen={setOpen} />}

        {tab === 'me' && (
          <Me
            profile={profile} vbuck={vbuck} now={now} offers={allOffers} onOpen={setOpen}
            tokens={tokenList} onSecond={changeSecond} remind={remind}
            onLogout={() => { store.logout(); setProfile(null); setTab('shop') }}
            onReset={() => { profile.items = {}; save(profile) }}
          />
        )}
      </main>

      {open && (
        <Sheet
          offer={open} vbuck={vbuck} today={today} now={now} owned={owned} ownedBefore={ownedBefore}
          onClose={() => setOpen(null)}
          onTick={offers.some(o => o.id === open.id) ? tick : undefined}
          onOwned={offers.some(o => o.id === open.id) ? markOwned : undefined}
        />
      )}

      {toast && (
        <div className="toast" role="status">
          <span>{toast.text}</span>
          {toast.undo && <button onClick={toast.undo}>Rückgängig</button>}
        </div>
      )}

      <nav className="tabs">
        <button className={tab === 'shop' ? 'on' : ''} onClick={() => { setTab('shop'); window.scrollTo(0, 0) }}><ShopIcon />Shop</button>
        <button className={tab === 'stats' ? 'on' : ''} onClick={() => { setTab('stats'); window.scrollTo(0, 0) }}><StatsIcon />Statistik</button>
        <button className={tab === 'me' ? 'on' : ''} onClick={() => { setTab('me'); window.scrollTo(0, 0) }}><MeIcon />Ich</button>
      </nav>
    </>
  )
}
