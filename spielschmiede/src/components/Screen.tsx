import { useEffect, useMemo, useRef, useState } from 'react'
import { buildSrcdoc } from '../lib/html.ts'
import type { Job, Progress } from '../lib/forge.ts'

interface FrameProps {
  html: string
  title: string
  store: Record<string, string>
  reloadKey: string
  onStore: (data: Record<string, string>) => void
  onError: (msg: string, line: number) => void
}

/** Das Spiel läuft in einer Sandbox ohne eigene Herkunft: kein Zugriff auf App, Key oder Netz. */
export function GameFrame({ html, title, store, reloadKey, onStore, onError }: FrameProps) {
  const ref = useRef<HTMLIFrameElement>(null)
  const storeRef = useRef(store)
  storeRef.current = store
  const handlers = useRef({ onStore, onError })
  handlers.current = { onStore, onError }
  // Neu laden nur bei neuem Code oder Neustart – nicht bei jedem gespeicherten Highscore.
  const srcDoc = useMemo(() => buildSrcdoc(html, storeRef.current), [html, reloadKey])

  useEffect(() => {
    // Manche Spiele speichern jeden Frame – höchstens einmal pro Sekunde weitergeben.
    let pending: Record<string, string> | null = null
    let timer: number | undefined
    const flush = () => {
      timer = undefined
      if (pending) handlers.current.onStore(pending)
      pending = null
    }
    const onMsg = (e: MessageEvent) => {
      if (!ref.current || e.source !== ref.current.contentWindow) return
      const d = e.data as { __ss?: number; type?: string; data?: unknown; msg?: unknown; line?: unknown } | null
      if (!d || d.__ss !== 1) return
      if (d.type === 'store' && d.data && typeof d.data === 'object') {
        const clean: Record<string, string> = {}
        for (const [k, v] of Object.entries(d.data as Record<string, unknown>).slice(0, 50)) clean[String(k).slice(0, 80)] = String(v).slice(0, 4000)
        pending = clean
        timer ??= window.setTimeout(flush, 1000)
      }
      if (d.type === 'error') handlers.current.onError(String(d.msg ?? 'Fehler').slice(0, 300), Number(d.line) || 0)
    }
    window.addEventListener('message', onMsg)
    return () => {
      window.removeEventListener('message', onMsg)
      if (timer !== undefined) {
        window.clearTimeout(timer)
        flush()
      }
    }
  }, [])

  return (
    <iframe
      key={reloadKey + ':' + html.length}
      ref={ref}
      className="game"
      title={title}
      sandbox="allow-scripts allow-pointer-lock"
      allow="autoplay; gamepad"
      srcDoc={srcDoc}
      onLoad={() => {
        if (matchMedia('(pointer: fine)').matches) ref.current?.focus()
      }}
    />
  )
}

const PHASES: Record<Progress['phase'], string> = {
  connect: 'Verbinde mit Claude',
  thinking: 'Claude überlegt',
  writing: 'Schreibt den Code',
  retry: 'Schreibt alles neu',
}

interface ForgeProps {
  job: Job
  progress: Progress
  startedAt: number
  onCancel: () => void
}

export function ForgeView({ job, progress: p, startedAt, onCancel }: ForgeProps) {
  const [now, setNow] = useState(() => Date.now())
  useEffect(() => {
    const i = setInterval(() => setNow(Date.now()), 250)
    return () => clearInterval(i)
  }, [])
  const secs = Math.max(0, Math.floor((now - startedAt) / 1000))
  const clock = `${Math.floor(secs / 60)}:${String(secs % 60).padStart(2, '0')}`
  const found = p.code.match(/<title[^>]*>([^<]{1,40})</i)?.[1]
  const title = job.kind === 'new' ? found ?? (job.sketch && !job.idea.trim() ? 'Deine Zeichnung' : 'Neues Spiel') : 'Änderung'
  const lines = p.code.split('\n')
  const tail = lines.slice(-18)
  const expected = job.kind === 'new' ? 26000 : 3000
  const writing = p.phase === 'writing' || p.phase === 'retry'
  const frac = writing ? Math.min(0.96, 0.04 + p.code.length / expected) : 0
  const thought = p.thinking.replace(/\s+/g, ' ').trim().slice(-320)
  const tokens = Math.round(p.code.length / 3.4)
  const label = job.kind === 'edit' && p.phase === 'writing' ? 'Baut die Änderung ein' : PHASES[p.phase]

  return (
    <div className="forge" aria-live="polite">
      <div className="forge-top">
        <span className="phase">
          <i />
          {label}
        </span>
        <span className="num">{clock}</span>
      </div>
      <h3 className="forge-title">{title}</h3>
      {job.kind === 'edit' && <p className="forge-wish">„{job.wish}“</p>}
      {!writing && <p className="thought">{thought || 'Liest deine Idee …'}</p>}
      <pre className={'rain' + (writing ? ' on' : '')} aria-hidden="true">
        {tail.map((l, i) => (
          <span key={lines.length - tail.length + i} className={i === tail.length - 1 ? 'hot' : undefined}>
            {l.slice(0, 140) || ' '}
            {'\n'}
          </span>
        ))}
      </pre>
      <div className="forge-foot">
        <div className={'meter' + (writing ? '' : ' wait')}>
          <div style={{ width: `${frac * 100}%` }} />
        </div>
        <div className="forge-row">
          <span className="num">{writing ? `${tokens.toLocaleString('de-DE')} Tokens Code` : 'Plant das Spiel'}</span>
          <button type="button" className="link" onClick={onCancel}>
            Abbrechen
          </button>
        </div>
      </div>
    </div>
  )
}
