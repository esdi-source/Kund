import type { Effort, ModelId } from './models.ts'

export interface Settings {
  apiKey: string
  model: ModelId
  effort: Effort
  budget: number
  spent: number
  v?: number
}

const KEY = 'spielschmiede.settings.v1'
export const DEFAULTS: Settings = { apiKey: '', model: 'claude-opus-5-5', effort: 'low', budget: 5, spent: 0, v: 2 }

export function loadSettings(): Settings {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '{}') as Partial<Settings>
    // v2: Denktiefe startet auf „Schnell“ (vorher dachten die Modelle oft so lange, dass das Spiel abgeschnitten wurde)
    return raw.v === 2 ? { ...DEFAULTS, ...raw } : { ...DEFAULTS, ...raw, effort: 'low', v: 2 }
  } catch {
    return { ...DEFAULTS }
  }
}

export function saveSettings(s: Settings): void {
  try {
    localStorage.setItem(KEY, JSON.stringify(s))
  } catch {
    /* privater Modus: Einstellungen gelten nur bis zum Neuladen */
  }
}
