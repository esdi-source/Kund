import type { Effort, ModelId } from './models.ts'

export interface Settings {
  apiKey: string
  model: ModelId
  effort: Effort
  budget: number
  spent: number
}

const KEY = 'spielschmiede.settings.v1'
export const DEFAULTS: Settings = { apiKey: '', model: 'claude-opus-5-5', effort: 'medium', budget: 5, spent: 0 }

export function loadSettings(): Settings {
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '{}') as Partial<Settings>
    return { ...DEFAULTS, ...raw }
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
