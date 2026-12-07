export type ModelId = 'claude-opus-5-5' | 'claude-sonnet-5-5' | 'claude-haiku-5-5'
export type Effort = 'low' | 'medium' | 'high'

export interface ModelInfo {
  id: ModelId
  name: string
  hint: string
  perGame: string
}

export const MODELS: ModelInfo[] = [
  { id: 'claude-opus-5-5', name: 'Opus 5.5', hint: 'Die besten Spiele', perGame: '≈ 0,20–0,40 $' },
  { id: 'claude-sonnet-5-5', name: 'Sonnet 5.5', hint: 'Schneller, halber Preis', perGame: '≈ 0,10–0,20 $' },
  { id: 'claude-haiku-5-5', name: 'Haiku 5.5', hint: 'Blitzschnell, fast gratis', perGame: '≈ 0,01 $' },
]

export const EFFORTS: { id: Effort; name: string }[] = [
  { id: 'low', name: 'Schnell' },
  { id: 'medium', name: 'Normal' },
  { id: 'high', name: 'Gründlich' },
]

// $ pro 1 Mio. Tokens [Eingabe, Ausgabe] – auch für Modelle, auf die der Server bei einer Ablehnung ausweicht
const PRICES: Record<string, [number, number]> = {
  'claude-opus-5-5': [4, 20],
  'claude-sonnet-5-5': [2, 10],
  'claude-haiku-5-5': [0.1, 0.5],
  'claude-opus-5': [5, 25],
  'claude-opus-4-8': [5, 25],
  'claude-sonnet-5': [2, 10],
}

export interface UsageLike {
  input_tokens?: number | null
  output_tokens?: number | null
  cache_creation_input_tokens?: number | null
  cache_read_input_tokens?: number | null
}

export function priceOf(model: string): [number, number] {
  return PRICES[model] ?? PRICES[Object.keys(PRICES).find((k) => model.startsWith(k)) ?? 'claude-opus-5-5']
}

export function costOf(model: string, u: UsageLike): number {
  const [pin, pout] = priceOf(model)
  const input = u.input_tokens ?? 0
  const write = u.cache_creation_input_tokens ?? 0
  const read = u.cache_read_input_tokens ?? 0
  const out = u.output_tokens ?? 0
  return (input * pin + write * pin * 1.25 + read * pin * 0.1 + out * pout) / 1e6
}

const usd2 = new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'USD', minimumFractionDigits: 2, maximumFractionDigits: 2 })
const usd3 = new Intl.NumberFormat('de-DE', { style: 'currency', currency: 'USD', minimumFractionDigits: 3, maximumFractionDigits: 3 })

export function money(v: number): string {
  return v > 0 && v < 0.1 ? usd3.format(v) : usd2.format(v)
}
