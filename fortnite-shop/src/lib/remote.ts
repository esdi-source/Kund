/**
 * Nutzungs-Meldungen aller Handys über ntfy.sh (ohne Anmeldung).
 * ntfy.sh hält Meldungen 12 Stunden; dauerhaft gesammelt werden sie
 * vom GitHub-Lauf (data/usage.json) und auf dem Handy mit der privaten Ansicht.
 */
export const NTFY_TOPIC = 'fnshop-y02qlhfc'
export const NTFY_URL = `https://ntfy.sh/${NTFY_TOPIC}`

/** Eine Meldung: ein Öffnen der App */
export interface Report {
  /** ntfy-Meldungs-ID (zum Entdoppeln) */
  id: string
  t: number
  /** Name */
  n: string
  /** Geräte-ID (zufällig) */
  d: string
  /** Shop erfolgreich geladen */
  ok: boolean
  /** Planer-Zustand: today/ok/stale/ended */
  s?: string
  /** Angebote, die heute verschwinden und noch fehlen */
  due?: number
  m?: string
}

export interface UsageFile { updatedAt: string; reports: Report[] }

/** Wie lange Meldungen aufgehoben werden */
export const KEEP_DAYS = 90

/** Antwort von ntfy (?poll=1, JSON-Zeilen) in Meldungen umwandeln */
export function parseNtfy(text: string): Report[] {
  const out: Report[] = []
  for (const line of text.split('\n')) {
    if (!line.trim()) continue
    try {
      const ev = JSON.parse(line)
      if (ev.event !== 'message' || typeof ev.message !== 'string') continue
      const p = JSON.parse(ev.message)
      if (typeof p.n !== 'string' || !p.n) continue
      out.push({
        id: String(ev.id), t: typeof p.t === 'number' ? p.t : ev.time * 1000,
        n: p.n.slice(0, 40), d: String(p.d ?? '').slice(0, 20), ok: !!p.ok,
        s: typeof p.s === 'string' ? p.s.slice(0, 10) : undefined,
        due: typeof p.due === 'number' ? p.due : undefined,
        m: typeof p.m === 'string' ? p.m.slice(0, 80) : undefined,
      })
    } catch { /* fremde oder kaputte Meldung */ }
  }
  return out
}

export function mergeReports(a: Report[], b: Report[], now = Date.now()): Report[] {
  const m = new Map<string, Report>()
  for (const r of [...a, ...b]) m.set(r.id, r)
  const cutoff = now - KEEP_DAYS * 86400_000
  return [...m.values()].filter(r => r.t >= cutoff).sort((x, y) => x.t - y.t)
}

export async function pollNtfy(since = '12h'): Promise<Report[]> {
  const res = await fetch(`${NTFY_URL}/json?poll=1&since=${since}`, { cache: 'no-store' })
  if (!res.ok) throw new Error(`ntfy ${res.status}`)
  return parseNtfy(await res.text())
}
