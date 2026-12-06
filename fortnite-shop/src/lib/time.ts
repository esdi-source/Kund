const DAY = 86400000
const TZ = 'Europe/Berlin'

/** Shop-Tag = UTC-Datum. Der Shop wechselt um 00:00 UTC (01:00 bzw. 02:00 Uhr deutsche Zeit). */
export function shopDay(d: Date): string {
  return d.toISOString().slice(0, 10)
}

export function dayFromIso(iso: string): string {
  return shopDay(new Date(iso))
}

/** Letzter Shop-Tag eines Angebots: der Tag, in dem die letzte Millisekunde vor outDate liegt. */
export function lastDayFromOut(iso: string): string {
  return shopDay(new Date(new Date(iso).getTime() - 1))
}

export function addDays(day: string, n: number): string {
  return shopDay(new Date(Date.parse(day + 'T00:00:00Z') + n * DAY))
}

export function diffDays(a: string, b: string): number {
  return Math.round((Date.parse(b + 'T00:00:00Z') - Date.parse(a + 'T00:00:00Z')) / DAY)
}

export function nextReset(now: Date): Date {
  return new Date(Date.parse(shopDay(now) + 'T00:00:00Z') + DAY)
}

const fmtCache = new Map<string, Intl.DateTimeFormat>()
function fmt(key: string, opts: Intl.DateTimeFormatOptions) {
  let f = fmtCache.get(key)
  if (!f) fmtCache.set(key, (f = new Intl.DateTimeFormat('de-DE', opts)))
  return f
}

/** "Mo., 7. Dez." für einen Shop-Tag */
export function dayLabel(day: string, long = false): string {
  const d = new Date(day + 'T12:00:00Z')
  return long
    ? fmt('dl', { weekday: 'long', day: 'numeric', month: 'long', timeZone: 'UTC' }).format(d)
    : fmt('ds', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' }).format(d)
}

export function weekdayShort(day: string): string {
  return fmt('wd', { weekday: 'short', timeZone: 'UTC' }).format(new Date(day + 'T12:00:00Z')).replace('.', '')
}

export function weekdayLong(day: string): string {
  return fmt('wl', { weekday: 'long', timeZone: 'UTC' }).format(new Date(day + 'T12:00:00Z'))
}

/** Uhrzeit in deutscher Zeit, z. B. "01:00" */
export function clock(d: Date): string {
  return fmt('cl', { hour: '2-digit', minute: '2-digit', timeZone: TZ }).format(d)
}

/** Datum+Uhrzeit in deutscher Zeit, z. B. "Sa., 24.04.2027, 19:25" */
export function dateTime(d: Date): string {
  return fmt('dt', { weekday: 'short', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit', timeZone: TZ }).format(d)
}

/** Wochentag in deutscher Zeit für einen echten Zeitpunkt */
export function berlinWeekday(d: Date): string {
  return fmt('bw', { weekday: 'long', timeZone: TZ }).format(d)
}

/** Wie lange noch: "2 T 14 Std", "5 Std 12 Min", "12 Min" */
export function remaining(ms: number, withSeconds = false): string {
  if (ms <= 0) return 'jetzt'
  const s = Math.floor(ms / 1000)
  const d = Math.floor(s / 86400)
  const h = Math.floor((s % 86400) / 3600)
  const m = Math.floor((s % 3600) / 60)
  if (withSeconds && d === 0) {
    const ss = s % 60
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}:${String(ss).padStart(2, '0')}`
  }
  if (d > 0) return `${d} T ${h} Std`
  if (h > 0) return `${h} Std ${m} Min`
  return `${Math.max(1, m)} Min`
}
