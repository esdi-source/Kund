import { useCallback, useEffect, useRef, useState, type CSSProperties, type FormEvent } from 'react'
import { deleteGame, listGames, putGame, type Game } from './lib/db.ts'
import { DEMO_HTML } from './lib/demo.ts'
import { ForgeError } from './lib/claude.ts'
import { loadSketch, runJob, type Job, type Progress, type Sketch } from './lib/forge.ts'
import { readMeta } from './lib/html.ts'
import { EFFORTS, MODELS, money } from './lib/models.ts'
import { IDEAS } from './lib/prompt.ts'
import { loadSettings, saveSettings, type Settings } from './lib/settings.ts'
import { decodeShare, encodeShare, shareUrl, type SharedGame } from './lib/share.ts'
import { ForgeView, GameFrame } from './components/Screen.tsx'
import { Icon } from './components/icons.tsx'

const DEMO_ID = 'demo'
const SHARED_ID = 'shared'
const DEMO_STORE_KEY = 'spielschmiede.demo.store'
const QUICK = ['Mach es schwerer', 'Mehr Effekte und Partikel', 'Füge Sound hinzu', 'Füge einen Boss hinzu', 'Leichter für Anfänger']

interface Running {
  job: Job
  progress: Progress
  startedAt: number
}

interface Failure {
  message: string
  hint?: string
  job: Job
}

interface Shown {
  kind: 'demo' | 'shared' | 'own'
  id: string
  title: string
  color: string
  html: string
  store: Record<string, string>
  game?: Game
}

function uid(): string {
  return crypto.randomUUID?.() ?? `${Date.now().toString(36)}${Math.random().toString(36).slice(2)}`
}

function inkFor(hex: string): string {
  const h = hex.length === 4 ? hex.replace(/([0-9a-f])/gi, '$1$1').slice(1) : hex.slice(1)
  const [r, g, b] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4))
  return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.32 ? '#17151f' : '#ffffff'
}

function relDate(t: number): string {
  const d = new Date(t)
  const today = new Date()
  const y = new Date(today.getFullYear(), today.getMonth(), today.getDate() - 1)
  if (d.toDateString() === today.toDateString()) return `heute ${d.toLocaleTimeString('de-DE', { hour: '2-digit', minute: '2-digit' })}`
  if (d.toDateString() === y.toDateString()) return 'gestern'
  return d.toLocaleDateString('de-DE', { day: 'numeric', month: 'short' })
}

function fileName(title: string): string {
  return (title.toLowerCase().replace(/ä/g, 'ae').replace(/ö/g, 'oe').replace(/ü/g, 'ue').replace(/ß/g, 'ss').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'spiel') + '.html'
}

function loadDemoStore(): Record<string, string> {
  try {
    return JSON.parse(localStorage.getItem(DEMO_STORE_KEY) || '{}') as Record<string, string>
  } catch {
    return {}
  }
}

export default function App() {
  const [settings, setSettings] = useState<Settings>(loadSettings)
  const [games, setGames] = useState<Game[]>([])
  const [activeId, setActiveId] = useState(DEMO_ID)
  const [shared, setShared] = useState<SharedGame | null>(null)
  const [sharedStore, setSharedStore] = useState<Record<string, string>>({})
  const [demoStore, setDemoStore] = useState(loadDemoStore)
  const [running, setRunning] = useState<Running | null>(null)
  const [failure, setFailure] = useState<Failure | null>(null)
  const [settingsOpen, setSettingsOpen] = useState(false)
  const [focus, setFocus] = useState(false)
  const [toast, setToast] = useState<string | null>(null)
  const [restarts, setRestarts] = useState(0)
  const [frameError, setFrameError] = useState<{ msg: string; line: number } | null>(null)
  const [idea, setIdea] = useState('')
  const [sketch, setSketch] = useState<Sketch | null>(null)
  const [wish, setWish] = useState('')
  const [confirmDelete, setConfirmDelete] = useState(false)
  const abortRef = useRef<AbortController | null>(null)
  const gamesRef = useRef(games)
  gamesRef.current = games
  const settingsRef = useRef(settings)
  settingsRef.current = settings
  const screenRef = useRef<HTMLDivElement>(null)
  const toastTimer = useRef<number | undefined>(undefined)

  const say = useCallback((msg: string) => {
    setToast(msg)
    window.clearTimeout(toastTimer.current)
    toastTimer.current = window.setTimeout(() => setToast(null), 3800)
  }, [])

  const update = useCallback((patch: Partial<Settings> | ((s: Settings) => Partial<Settings>)) => {
    setSettings((s) => {
      const next = { ...s, ...(typeof patch === 'function' ? patch(s) : patch) }
      saveSettings(next)
      return next
    })
  }, [])

  const saveGame = useCallback((g: Game) => {
    setGames((gs) => [g, ...gs.filter((x) => x.id !== g.id)].sort((a, b) => b.updatedAt - a.updatedAt))
    void putGame(g)
  }, [])

  useEffect(() => {
    listGames()
      .then((gs) => {
        setGames(gs)
        if (gs.length && !location.hash.startsWith('#s=')) setActiveId(gs[0].id)
      })
      .catch(() => say('Gespeicherte Spiele konnten nicht geladen werden.'))
  }, [say])

  // Geteilte Spiele kommen komplett über den Link (#s=…).
  useEffect(() => {
    const read = () => {
      const m = location.hash.match(/^#s=([\w-]+)/)
      if (!m) return
      void decodeShare(m[1]).then((g) => {
        if (!g) return say('Dieser Spiel-Link ist leider kaputt.')
        setShared(g)
        setSharedStore({})
        setActiveId(SHARED_ID)
      })
    }
    read()
    window.addEventListener('hashchange', read)
    return () => window.removeEventListener('hashchange', read)
  }, [say])

  useEffect(() => {
    setFrameError(null)
    setConfirmDelete(false)
  }, [activeId])

  useEffect(() => {
    if (!focus) return
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && setFocus(false)
    document.documentElement.classList.add('locked')
    window.addEventListener('keydown', onKey)
    return () => {
      document.documentElement.classList.remove('locked')
      window.removeEventListener('keydown', onKey)
    }
  }, [focus])

  const own = games.find((g) => g.id === activeId)
  const shown: Shown = own
    ? { kind: 'own', id: own.id, title: own.title, color: own.color, html: own.versions[own.current].html, store: own.store, game: own }
    : activeId === SHARED_ID && shared
      ? { kind: 'shared', id: SHARED_ID, title: shared.title, color: shared.color, html: shared.html, store: sharedStore }
      : { kind: 'demo', id: DEMO_ID, title: 'Funkenflug', color: '#ff7a1a', html: DEMO_HTML, store: demoStore }

  const onStore = useCallback(
    (data: Record<string, string>) => {
      if (shown.kind === 'demo') {
        setDemoStore(data)
        try {
          localStorage.setItem(DEMO_STORE_KEY, JSON.stringify(data))
        } catch {
          /* egal */
        }
      } else if (shown.kind === 'shared') setSharedStore(data)
      else {
        const g = gamesRef.current.find((x) => x.id === shown.id)
        if (g) {
          const next = { ...g, store: data }
          setGames((gs) => gs.map((x) => (x.id === g.id ? next : x)))
          void putGame(next)
        }
      }
    },
    [shown.kind, shown.id],
  )

  const onFrameError = useCallback((msg: string, line: number) => {
    setFrameError((e) => e ?? { msg, line })
  }, [])

  const start = useCallback(
    async (job: Job) => {
      if (running) return
      if (!settingsRef.current.apiKey.trim()) {
        setSettingsOpen(true)
        say('Trag zuerst deinen API-Key ein – dann geht’s los.')
        return
      }
      const ac = new AbortController()
      abortRef.current = ac
      setFailure(null)
      setFrameError(null)
      setFocus(false)
      setRunning({ job, progress: { phase: 'connect', thinking: '', code: '' }, startedAt: Date.now() })
      screenRef.current?.scrollIntoView({ behavior: 'smooth', block: 'start' })
      try {
        const out = await runJob(
          job,
          settingsRef.current,
          ac.signal,
          (p) => setRunning((r) => (r ? { ...r, progress: p } : r)),
          (c) => update((s) => ({ spent: s.spent + c })),
        )
        const meta = readMeta(out.html)
        const now = Date.now()
        if (job.kind === 'new') {
          const g: Game = {
            id: uid(),
            title: meta.title,
            color: meta.color,
            description: meta.description,
            createdAt: now,
            updatedAt: now,
            versions: [{ html: out.html, note: job.idea.trim() || 'Aus einer Zeichnung', at: now, cost: out.cost }],
            current: 0,
            store: {},
            cost: out.cost,
          }
          saveGame(g)
          setActiveId(g.id)
          setIdea('')
          setSketch(null)
          say(`„${g.title}“ ist fertig · ${money(out.cost)}`)
        } else {
          const base = gamesRef.current.find((g) => g.id === job.gameId)
          if (base) {
            const versions = [...base.versions, { html: out.html, note: job.wish, at: now, cost: out.cost }]
            saveGame({ ...base, title: meta.title, color: meta.color, description: meta.description || base.description, versions, current: versions.length - 1, updatedAt: now, cost: base.cost + out.cost })
            setActiveId(base.id)
            setWish('')
            say(`Version ${versions.length} ist fertig · ${money(out.cost)}`)
          }
        }
        setRestarts((n) => n + 1)
      } catch (err) {
        if (err instanceof ForgeError && err.name === 'abort') say('Abgebrochen.')
        else if (err instanceof ForgeError) setFailure({ message: err.message, hint: err.hint, job })
        else setFailure({ message: 'Etwas ist schiefgelaufen.', hint: err instanceof Error ? err.message : String(err), job })
      } finally {
        abortRef.current = null
        setRunning(null)
      }
    },
    [running, say, saveGame, update],
  )

  const startEdit = (text: string) => {
    const g = shown.game
    const w = text.trim()
    if (!g || !w) return
    const history = g.versions.slice(0, g.current + 1).map((v, i) => (i === 0 ? `Idee: ${v.note}` : `Änderung: ${v.note}`))
    void start({ kind: 'edit', wish: w, gameId: g.id, base: g.versions[g.current].html, version: g.current + 1, history })
  }

  const onCreate = (e: FormEvent) => {
    e.preventDefault()
    if (!idea.trim() && !sketch) return say('Beschreib dein Spiel oder füg eine Zeichnung hinzu.')
    void start({ kind: 'new', idea, sketch })
  }

  const onFile = async (file: File | undefined) => {
    if (!file) return
    try {
      setSketch(await loadSketch(file))
    } catch {
      say('Das Bild konnte nicht gelesen werden.')
    }
  }

  const share = async () => {
    const url = shareUrl(await encodeShare({ title: shown.title, color: shown.color, html: shown.html }))
    if (navigator.share) {
      try {
        await navigator.share({ title: `${shown.title} – Spielschmiede`, text: `Spiel mal mein Spiel „${shown.title}“!`, url })
        return
      } catch (err) {
        if ((err as Error).name === 'AbortError') return
      }
    }
    try {
      await navigator.clipboard.writeText(url)
      say('Link kopiert – schick ihn deinen Freunden!')
    } catch {
      window.prompt('Link zum Kopieren:', url)
    }
  }

  const download = () => {
    const a = document.createElement('a')
    a.href = URL.createObjectURL(new Blob([shown.html], { type: 'text/html' }))
    a.download = fileName(shown.title)
    a.click()
    setTimeout(() => URL.revokeObjectURL(a.href), 4000)
  }

  const keepShared = () => {
    if (!shared) return
    const now = Date.now()
    const meta = readMeta(shared.html)
    const g: Game = {
      id: uid(),
      title: shared.title,
      color: shared.color,
      description: meta.description,
      createdAt: now,
      updatedAt: now,
      versions: [{ html: shared.html, note: `Geteiltes Spiel „${shared.title}“`, at: now, cost: 0 }],
      current: 0,
      store: sharedStore,
      cost: 0,
    }
    saveGame(g)
    setActiveId(g.id)
    setShared(null)
    history.replaceState(null, '', location.pathname + location.search)
    say('In deiner Sammlung gespeichert – du kannst es jetzt auch ändern.')
  }

  const remove = () => {
    if (!shown.game) return
    if (!confirmDelete) return setConfirmDelete(true)
    const id = shown.game.id
    setGames((gs) => gs.filter((g) => g.id !== id))
    void deleteGame(id)
    setActiveId(gamesRef.current.find((g) => g.id !== id)?.id ?? DEMO_ID)
    say('Spiel gelöscht.')
  }

  const pickVersion = (i: number) => {
    const g = shown.game
    if (!g || i === g.current) return
    saveGame({ ...g, current: i })
    setRestarts((n) => n + 1)
  }

  const left = Math.max(0, settings.budget - settings.spent)
  const busy = !!running
  const g = shown.game

  return (
    <div className="app">
      <header className="top">
        <div>
          <h1 className="brand">Spielschmiede</h1>
          <p className="tag">Du hast die Idee, Claude baut das Spiel.</p>
        </div>
        <div className="top-actions">
          <button type="button" className="pill num" onClick={() => setSettingsOpen(true)} title="Geschätztes Restguthaben – Einstellungen öffnen">
            {settings.apiKey ? `≈ ${money(left)}` : 'Key eintragen'}
          </button>
          <button type="button" className="round" onClick={() => setSettingsOpen(true)} aria-label="Einstellungen">
            <Icon name="gear" />
          </button>
        </div>
      </header>

      <div className="stagecol">
        <div ref={screenRef} className={'screen' + (focus ? ' focus' : '')} style={{ '--c': shown.color } as CSSProperties}>
          {running ? (
            <ForgeView job={running.job} progress={running.progress} startedAt={running.startedAt} onCancel={() => abortRef.current?.abort()} />
          ) : failure ? (
            <div className="fail">
              <h3>{failure.message}</h3>
              {failure.hint && <p>{failure.hint}</p>}
              <div className="fail-row">
                <button type="button" className="btn a sm" onClick={() => void start(failure.job)}>
                  Nochmal versuchen
                </button>
                <button type="button" className="btn dark sm" onClick={() => setFailure(null)}>
                  Zurück zum Spiel
                </button>
              </div>
            </div>
          ) : (
            <GameFrame html={shown.html} title={shown.title} store={shown.store} reloadKey={`${shown.id}:${restarts}`} onStore={onStore} onError={onFrameError} />
          )}
          {focus && (
            <button type="button" className="unfocus" onClick={() => setFocus(false)} aria-label="Vollbild verlassen">
              <Icon name="close" />
            </button>
          )}
          {frameError && !running && !failure && (
            <div className="bug">
              <span>
                Fehler im Spiel: {frameError.msg}
                {frameError.line ? ` (Zeile ${frameError.line})` : ''}
              </span>
              {shown.kind === 'own' && (
                <button type="button" className="btn a sm" onClick={() => startEdit(`Behebe diesen Fehler, der beim Spielen aufgetreten ist: ${frameError.msg}${frameError.line ? ` (Zeile ${frameError.line})` : ''}`)}>
                  <Icon name="wrench" size={16} /> Reparieren
                </button>
              )}
              <button type="button" className="x" onClick={() => setFrameError(null)} aria-label="Hinweis schließen">
                <Icon name="close" size={16} />
              </button>
            </div>
          )}
        </div>

        <div className="deck">
          <div className="deck-title">
            <h2>{shown.title}</h2>
            <p className="num">
              {shown.kind === 'demo' && 'Beispielspiel'}
              {shown.kind === 'shared' && 'Geteiltes Spiel'}
              {g && `Version ${g.current + 1}${g.versions.length > 1 ? ` von ${g.versions.length}` : ''} · ${money(g.cost)}`}
            </p>
          </div>
          <div className="deck-tools">
            <button type="button" className="tool" onClick={() => setRestarts((n) => n + 1)} disabled={busy}>
              <Icon name="restart" />
              <span>Neustart</span>
            </button>
            <button type="button" className="tool" onClick={() => setFocus(true)} disabled={busy}>
              <Icon name="expand" />
              <span>Vollbild</span>
            </button>
            <button type="button" className="tool" onClick={() => void share()} disabled={busy}>
              <Icon name="share" />
              <span>Teilen</span>
            </button>
            <button type="button" className="tool" onClick={download} disabled={busy}>
              <Icon name="download" />
              <span>Datei</span>
            </button>
            {g && (
              <button type="button" className={'tool' + (confirmDelete ? ' warn' : '')} onClick={remove} disabled={busy}>
                <Icon name="trash" />
                <span>{confirmDelete ? 'Sicher?' : 'Löschen'}</span>
              </button>
            )}
          </div>
        </div>

        {g && g.versions.length > 1 && (
          <div className="versions" role="group" aria-label="Versionen">
            {g.versions.map((v, i) => (
              <button key={v.at} type="button" className={'ver' + (i === g.current ? ' on' : '')} onClick={() => pickVersion(i)} disabled={busy} title={v.note}>
                <b>v{i + 1}</b>
                <span>{v.note}</span>
              </button>
            ))}
          </div>
        )}

        {shown.kind === 'own' && (
          <form
            className="change"
            onSubmit={(e) => {
              e.preventDefault()
              startEdit(wish)
            }}
          >
            <label htmlFor="wish">Was soll anders sein?</label>
            <div className="change-row">
              <input id="wish" value={wish} onChange={(e) => setWish(e.target.value)} placeholder="z. B. Gegner sollen schneller werden" maxLength={600} disabled={busy} enterKeyHint="send" />
              <button type="submit" className="btn a sq" disabled={busy || !wish.trim()} aria-label="Änderung bauen">
                <Icon name="send" />
              </button>
            </div>
            <div className="chips">
              {QUICK.map((q) => (
                <button key={q} type="button" className="chip" disabled={busy} onClick={() => startEdit(q)}>
                  {q}
                </button>
              ))}
            </div>
          </form>
        )}
        {shown.kind === 'shared' && (
          <div className="note">
            <p>Jemand hat dir dieses Spiel geschickt. Speicher es, dann kannst du es auch umbauen.</p>
            <button type="button" className="btn a sm" onClick={keepShared}>
              <Icon name="save" size={18} /> Speichern
            </button>
          </div>
        )}
      </div>

      <div className="benchcol">
        <form className="bench" onSubmit={onCreate}>
          <h2>Neues Spiel schmieden</h2>
          <label htmlFor="idea" className="sr">
            Deine Spielidee
          </label>
          <textarea
            id="idea"
            value={idea}
            onChange={(e) => setIdea(e.target.value)}
            placeholder="Beschreib dein Spiel – z. B. „Ein Hamster im Weltall sammelt Käse und weicht Kometen aus“"
            rows={3}
            maxLength={1500}
            disabled={busy}
          />
          {sketch && (
            <div className="sketch">
              <img src={sketch.url} alt="Deine Zeichnung" />
              <span>Claude baut das Spiel nach deiner Zeichnung.</span>
              <button type="button" className="x" onClick={() => setSketch(null)} aria-label="Zeichnung entfernen">
                <Icon name="close" size={16} />
              </button>
            </div>
          )}
          <div className="bench-row">
            <label className={'btn ghost' + (busy ? ' off' : '')}>
              <Icon name="camera" />
              <span>Zeichnung</span>
              <input
                type="file"
                accept="image/*"
                disabled={busy}
                onChange={(e) => {
                  void onFile(e.target.files?.[0])
                  e.target.value = ''
                }}
              />
            </label>
            <button type="button" className="btn ghost" disabled={busy} onClick={() => setIdea(IDEAS[Math.floor(Math.random() * IDEAS.length)])}>
              <Icon name="dice" />
              <span>Idee würfeln</span>
            </button>
          </div>
          <button type="submit" className="btn a big" disabled={busy}>
            {busy ? 'Die Schmiede glüht …' : 'Schmieden!'}
          </button>
          <p className="fine">
            Mit {MODELS.find((m) => m.id === settings.model)?.name}: {MODELS.find((m) => m.id === settings.model)?.perGame} pro Spiel, fertig in 1–2 Minuten. Tipp: Zeichne ein Level auf Papier und fotografier es.
          </p>
        </form>

        <section className="shelf" aria-label="Deine Spiele">
          <h2>Deine Spiele</h2>
          <div className="carts">
            {shared && (
              <Cart title={shared.title} color={shared.color} meta="Geteilt" on={activeId === SHARED_ID} onClick={() => setActiveId(SHARED_ID)} disabled={busy} />
            )}
            {games.map((x) => (
              <Cart key={x.id} title={x.title} color={x.color} meta={`v${x.versions.length} · ${relDate(x.updatedAt)}`} on={x.id === activeId} onClick={() => setActiveId(x.id)} disabled={busy} />
            ))}
            <Cart title="Funkenflug" color="#ff7a1a" meta="Beispiel" on={activeId === DEMO_ID} onClick={() => setActiveId(DEMO_ID)} disabled={busy} />
          </div>
          {!games.length && <p className="fine">Hier landen deine Spiele. Sie bleiben auf diesem Gerät gespeichert.</p>}
        </section>
      </div>

      {settingsOpen && <SettingsSheet settings={settings} update={update} onClose={() => setSettingsOpen(false)} />}
      {toast && (
        <div className="toast" role="status">
          {toast}
        </div>
      )}
    </div>
  )
}

function Cart(p: { title: string; color: string; meta: string; on: boolean; onClick: () => void; disabled?: boolean }) {
  return (
    <button type="button" className={'cart' + (p.on ? ' on' : '')} style={{ '--c': p.color, '--cl': inkFor(p.color) } as CSSProperties} onClick={p.onClick} disabled={p.disabled} aria-pressed={p.on}>
      <span className="cart-label">
        <b>{p.title}</b>
      </span>
      <span className="cart-meta num">{p.meta}</span>
    </button>
  )
}

function SettingsSheet({ settings, update, onClose }: { settings: Settings; update: (p: Partial<Settings>) => void; onClose: () => void }) {
  const [show, setShow] = useState(false)
  const key = settings.apiKey.trim()
  const looksOk = !key || key.startsWith('sk-ant-')
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose()
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [onClose])
  return (
    <div className="sheet-back" onMouseDown={(e) => e.target === e.currentTarget && onClose()}>
      <div className="sheet" role="dialog" aria-modal="true" aria-labelledby="set-h">
        <div className="sheet-head">
          <h2 id="set-h">Einstellungen</h2>
          <button type="button" className="round" onClick={onClose} aria-label="Schließen">
            <Icon name="close" />
          </button>
        </div>

        <label htmlFor="key" className="lbl">
          <Icon name="key" size={18} /> Anthropic API-Key
        </label>
        <div className="keyrow">
          <input
            id="key"
            type={show ? 'text' : 'password'}
            value={settings.apiKey}
            onChange={(e) => update({ apiKey: e.target.value.trim() })}
            placeholder="sk-ant-…"
            autoComplete="off"
            spellCheck={false}
          />
          <button type="button" className="btn ghost sm" onClick={() => setShow((v) => !v)}>
            {show ? 'Verbergen' : 'Zeigen'}
          </button>
        </div>
        {!looksOk && <p className="warn-text">Das sieht nicht wie ein Anthropic-Key aus – die beginnen mit sk-ant-.</p>}
        <p className="fine">
          Der Key bleibt nur auf diesem Gerät und geht direkt an api.anthropic.com. Die Spiele laufen abgeschottet und kommen nicht an ihn heran. Einen Key bekommst du unter{' '}
          <a href="https://platform.claude.com/settings/keys" target="_blank" rel="noreferrer">
            platform.claude.com → API Keys
          </a>
          .
        </p>

        <fieldset>
          <legend>Modell</legend>
          <div className="models">
            {MODELS.map((m) => (
              <label key={m.id} className={'model' + (settings.model === m.id ? ' on' : '')}>
                <input type="radio" name="model" checked={settings.model === m.id} onChange={() => update({ model: m.id })} />
                <b>{m.name}</b>
                <span>{m.hint}</span>
                <span className="num">{m.perGame} pro Spiel</span>
              </label>
            ))}
          </div>
        </fieldset>

        <fieldset>
          <legend>Denktiefe</legend>
          <div className="seg">
            {EFFORTS.map((e) => (
              <button key={e.id} type="button" className={settings.effort === e.id ? 'on' : ''} onClick={() => update({ effort: e.id })} aria-pressed={settings.effort === e.id}>
                {e.name}
              </button>
            ))}
          </div>
          <p className="fine">Gründlicher denken heißt bessere Spiele, aber etwas teurer und langsamer.</p>
        </fieldset>

        <fieldset>
          <legend>Guthaben</legend>
          <div className="budget">
            <label>
              Aufgeladen
              <span className="money-in">
                <input type="number" min={0} step={1} inputMode="decimal" value={settings.budget} onChange={(e) => update({ budget: Math.max(0, Number(e.target.value) || 0) })} />$
              </span>
            </label>
            <div>
              Verbraucht
              <b className="num">{money(settings.spent)}</b>
            </div>
            <button type="button" className="btn ghost sm" onClick={() => update({ spent: 0 })}>
              Zähler auf 0
            </button>
          </div>
          <p className="fine">Die App rechnet mit den offiziellen Preisen pro Token. Den genauen Stand zeigt platform.claude.com.</p>
        </fieldset>

        <div className="sheet-foot">
          {settings.apiKey && (
            <button type="button" className="btn ghost sm" onClick={() => update({ apiKey: '' })}>
              Key von diesem Gerät löschen
            </button>
          )}
          <button type="button" className="btn a sm" onClick={onClose}>
            Fertig
          </button>
        </div>
      </div>
    </div>
  )
}
