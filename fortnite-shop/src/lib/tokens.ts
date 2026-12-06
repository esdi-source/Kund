import { TOKEN1_START, TOKEN_DAYS } from './config.ts'

export interface Token { n: number; start: Date; end: Date }

const KEY = 'fnshop:token2'
const DAY = 86400000

/** Ende = Start + 14 Tage zur gleichen deutschen Uhrzeit (Zeitumstellung berücksichtigt). */
export function tokenEnd(start: Date): Date {
  const naive = new Date(start.getTime() + TOKEN_DAYS * DAY)
  const off = (d: Date) => {
    const p = new Intl.DateTimeFormat('en-US', { timeZone: 'Europe/Berlin', hour: 'numeric', hourCycle: 'h23' }).format(d)
    return (Number(p) - d.getUTCHours() + 24) % 24
  }
  return new Date(naive.getTime() - (off(naive) - off(start)) * 3600000)
}

export function secondTokenStart(): Date | null {
  try {
    const v = localStorage.getItem(KEY)
    return v ? new Date(v) : null
  } catch { return null }
}

export function setSecondTokenStart(d: Date | null) {
  try {
    if (d) localStorage.setItem(KEY, d.toISOString())
    else localStorage.removeItem(KEY)
  } catch { /* nicht verfügbar */ }
}

export function tokens(second: Date | null = secondTokenStart()): Token[] {
  const list: Token[] = [{ n: 1, start: TOKEN1_START, end: tokenEnd(TOKEN1_START) }]
  if (second) list.push({ n: 2, start: second, end: tokenEnd(second) })
  return list
}

export function activeToken(list: Token[], now: Date): Token | null {
  return list.find(t => now >= t.start && now < t.end) ?? null
}
