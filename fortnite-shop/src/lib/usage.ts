/**
 * Nutzungs-Protokoll auf diesem Gerät: wann die App geöffnet wurde (von wem)
 * und ob der Shop dabei geladen werden konnte.
 */
import { NTFY_URL } from './remote.ts'

const KEY = 'fnshop:usage'
const MAX = 400
/** Ab dieser Zeit im Hintergrund zählt das Zurückkehren in die App als neues Öffnen */
const GAP_MS = 60_000
/** Doppelte Meldungen beim Start vermeiden */
const DEDUPE_MS = 10_000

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

let hiddenAt = 0
let pending: { t: number; n?: string } | null = null

function deviceId(): string {
  try {
    let id = localStorage.getItem('fnshop:dev')
    if (!id) { id = Math.random().toString(36).slice(2, 10); localStorage.setItem('fnshop:dev', id) }
    return id
  } catch { return '?' }
}

export const usage = {
  events: read,
  /** Beim Start und bei jedem Zurückkehren aus dem Hintergrund aufrufen */
  open(name: string | undefined, now = Date.now()) {
    const ev = read()
    const lastOpen = [...ev].reverse().find(e => e.k === 'open')
    if (lastOpen && now - lastOpen.t < DEDUPE_MS) return
    if (hiddenAt && now - hiddenAt < GAP_MS) { hiddenAt = 0; return }
    hiddenAt = 0
    push({ t: now, k: 'open', n: name })
    pending = { t: now, n: name }
  },
  /** Ein Öffnen, das noch nicht gemeldet wurde */
  pending(): { t: number; n?: string } | null { return pending },
  /** Öffnen unsichtbar an ntfy.sh melden (für die private Übersicht) */
  report(info: { ok: boolean; s?: string; due?: number; m?: string }) {
    if (!pending?.n) { pending = null; return }
    const body = JSON.stringify({ n: pending.n, d: deviceId(), t: pending.t, ...info })
    pending = null
    fetch(NTFY_URL, { method: 'POST', body, keepalive: true }).catch(() => { /* egal, nächstes Mal */ })
  },
  /** App geht in den Hintergrund */
  hide(now = Date.now()) { hiddenAt = now },
  result(ok: boolean, msg?: string, now = Date.now()) {
    const ev = read()
    const last = ev[ev.length - 1]
    // Erfolgreiche Abfragen nur einmal pro Viertelstunde notieren, Fehler immer
    if (ok && last?.k === 'ok' && now - last.t < 15 * 60_000) return
    push(ok ? { t: now, k: 'ok' } : { t: now, k: 'fail', m: msg?.slice(0, 80) })
  },
}

/** Admin-Ansicht (Verbindung & Nutzung) nur auf Geräten, die einmal den geheimen Link geöffnet haben */
const ADMIN_KEY = 'fnshop:admin'
const ADMIN_HASH = '#chef-8k2p'
export function isAdmin(): boolean {
  try {
    if (location.hash === ADMIN_HASH) {
      localStorage.setItem(ADMIN_KEY, '1')
      history.replaceState(null, '', location.pathname + location.search)
    } else if (location.hash === ADMIN_HASH + '-aus') {
      localStorage.removeItem(ADMIN_KEY)
      history.replaceState(null, '', location.pathname + location.search)
    }
    return localStorage.getItem(ADMIN_KEY) === '1'
  } catch { return false }
}

export function setAdmin(on: boolean) {
  try { if (on) localStorage.setItem(ADMIN_KEY, '1'); else localStorage.removeItem(ADMIN_KEY) } catch { /* egal */ }
}
