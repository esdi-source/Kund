/**
 * Holt den aktuellen Shop und ergänzt die Historie.
 * Aufruf: node scripts/update-history.ts <bisherige-history.json> <ziel.json>
 * Läuft automatisch per GitHub Actions (alle 30 Minuten).
 */
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs'
import { dirname } from 'node:path'
import { normalizeShop } from '../src/lib/normalize.ts'
import { mergeHistory } from '../src/lib/history.ts'
import { SHOP_URL } from '../src/lib/config.ts'
import type { History } from '../src/lib/types.ts'

const [prevPath, outPath] = process.argv.slice(2)
if (!outPath) throw new Error('Aufruf: update-history.ts <prev> <out>')

let prev: History | null = null
try { prev = JSON.parse(readFileSync(prevPath, 'utf8')) } catch { console.log('Keine bisherige Historie, starte neu.') }

let json: unknown
for (let attempt = 1; ; attempt++) {
  try {
    const res = await fetch(SHOP_URL)
    if (!res.ok) throw new Error(`HTTP ${res.status}`)
    json = await res.json()
    break
  } catch (e) {
    if (attempt >= 4) throw e
    console.log(`Abruf fehlgeschlagen (${e}), neuer Versuch…`)
    await new Promise(r => setTimeout(r, attempt * 5000))
  }
}

const shop = normalizeShop(json)
const next = mergeHistory(prev, shop.offers, shop.day, new Date())
mkdirSync(dirname(outPath), { recursive: true })
writeFileSync(outPath, JSON.stringify(next))
console.log(`Shop ${shop.day}: ${shop.offers.length} Angebote, Historie: ${next.offers.length} Angebote seit ${next.firstDay}`)
