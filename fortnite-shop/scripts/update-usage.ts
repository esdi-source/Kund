/**
 * Sammelt die Nutzungs-Meldungen von ntfy.sh (dort nur 12 h gespeichert) dauerhaft ein.
 * Aufruf: node scripts/update-usage.ts <bisherige-usage.json> <ziel.json>
 * Fehler beim Abruf brechen nichts ab: dann bleibt die bisherige Datei erhalten.
 */
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { dirname } from 'node:path'
import { mergeReports, pollNtfy, type UsageFile } from '../src/lib/remote.ts'

const [prevPath, outPath] = process.argv.slice(2)
if (!outPath) throw new Error('Aufruf: update-usage.ts <prev> <out>')

let prev: UsageFile = { updatedAt: '', reports: [] }
try { prev = JSON.parse(readFileSync(prevPath, 'utf8')) } catch { console.log('Noch kein Nutzungs-Archiv.') }

let fresh: Awaited<ReturnType<typeof pollNtfy>> = []
try { fresh = await pollNtfy('12h') } catch (e) { console.log(`ntfy nicht erreichbar (${e}), behalte Archiv.`) }

const reports = mergeReports(prev.reports ?? [], fresh)
mkdirSync(dirname(outPath), { recursive: true })
writeFileSync(outPath, JSON.stringify({ updatedAt: new Date().toISOString(), reports } satisfies UsageFile))
console.log(`Nutzung: ${fresh.length} Meldungen von ntfy, ${reports.length} im Archiv`)
