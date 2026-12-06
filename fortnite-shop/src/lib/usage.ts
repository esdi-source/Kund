/**
 * Nutzungs-Protokoll auf diesem Gerät: wann die App geöffnet wurde (von wem)
 * und ob der Shop dabei geladen werden konnte.
 */
const KEY = 'fnshop:usage'
const MAX = 400
/** Ab dieser Pause zählt das Zurückkehren in die App als neues Öffnen */
const GAP_MS = 30 * 60_000

export interface UsageEvent {
  t: number
  /** open = App geöffnet, ok = Shop geladen, fail = Laden fehlgeschlagen */
  k: 'open' | 'ok' | 'fail'
  n?: string
  m?: string
}

function read(): UsageEvent[] {
  try { return JSON.parse(localStorage.getItem(KEY) ?? '[]') } catch { return [] }
}

function push(e: UsageEvent) {
  const list = read()
  list.push(e)
  try { localStorage.setItem(KEY, JSON.stringify(list.slice(-MAX))) } catch { /* voll */ }
}

let lastActive = 0

export const usage = {
  events: read,
  /** Beim Start und beim Zurückkehren nach längerer Pause aufrufen */
  open(name: string | undefined, now = Date.now()) {
    const ev = read()
    const lastOpen = [...ev].reverse().find(e => e.k === 'open')
    const since = Math.max(lastActive, lastOpen?.t ?? 0)
    lastActive = now
    if (now - since < GAP_MS) return
    push({ t: now, k: 'open', n: name })
  },
  touch(now = Date.now()) { lastActive = now },
  result(ok: boolean, msg?: string, now = Date.now()) {
    const ev = read()
    const last = ev[ev.length - 1]
    // Erfolgreiche Abfragen nur einmal pro Viertelstunde notieren, Fehler immer
    if (ok && last?.k === 'ok' && now - last.t < 15 * 60_000) return
    push(ok ? { t: now, k: 'ok' } : { t: now, k: 'fail', m: msg?.slice(0, 80) })
  },
}
