import type { BetaContentBlockParam } from '@anthropic-ai/sdk/resources/beta/messages'
import { callClaude, ForgeError } from './claude.ts'
import { applyEdits, parseEdits } from './edits.ts'
import { extractHtml } from './html.ts'
import type { Settings } from './settings.ts'
import { editText, newGameText } from './prompt.ts'

export interface Sketch {
  data: string // base64 ohne Präfix
  mediaType: 'image/jpeg' | 'image/png' | 'image/webp' | 'image/gif'
  url: string // Vorschau
}

export type Job =
  | { kind: 'new'; idea: string; sketch: Sketch | null }
  | { kind: 'edit'; wish: string; gameId: string; base: string; version: number; history: string[] }

export type Phase = 'connect' | 'thinking' | 'writing' | 'retry'

export interface Progress {
  phase: Phase
  thinking: string
  code: string
}

export interface Outcome {
  html: string
  cost: number
}

/** Baut ein neues Spiel oder ändert ein bestehendes; meldet Kosten sofort, auch wenn danach etwas schiefgeht. */
export async function runJob(
  job: Job,
  s: Settings,
  signal: AbortSignal,
  onProgress: (p: Progress) => void,
  onCost: (c: number) => void,
): Promise<Outcome> {
  let total = 0
  const call = async (content: BetaContentBlockParam[], phase: Phase) => {
    const p: Progress = { phase, thinking: '', code: '' }
    onProgress({ ...p })
    let last = 0
    const emit = () => {
      const now = performance.now()
      if (now - last > 60) {
        last = now
        onProgress({ ...p })
      }
    }
    try {
      const res = await callClaude({
        apiKey: s.apiKey,
        model: s.model,
        effort: s.effort,
        content,
        signal,
        onThinking: (d) => {
          if (p.phase !== 'retry') p.phase = 'thinking'
          p.thinking += d
          emit()
        },
        onText: (d) => {
          p.phase = phase === 'retry' ? 'retry' : 'writing'
          p.code += d
          emit()
        },
      })
      total += res.cost
      onCost(res.cost)
      onProgress({ ...p })
      return res
    } catch (err) {
      const c = (err as { cost?: number }).cost
      if (c) onCost(c)
      throw err
    }
  }

  if (job.kind === 'new') {
    const content: BetaContentBlockParam[] = []
    if (job.sketch) content.push({ type: 'image', source: { type: 'base64', media_type: job.sketch.mediaType, data: job.sketch.data } })
    content.push({ type: 'text', text: newGameText(job.idea, !!job.sketch) })
    const res = await call(content, 'connect')
    let text = res.text
    let stop = res.stopReason
    // Abgeschnitten? Bis zu zweimal genau an der Stelle weiterschreiben lassen.
    for (let i = 0; i < 2 && stop === 'max_tokens' && /<!doctype|<html/i.test(text) && !/<\/html>\s*$/i.test(text.trim()); i++) {
      const more = await call([{ type: 'text', text: continueText(text) }], 'retry')
      text += stripFence(more.text)
      stop = more.stopReason
    }
    const html = extractHtml(text)
    if (!html) throw new ForgeError('Claude hat kein Spiel geliefert.', `Nochmal versuchen oder die Idee genauer beschreiben. (${text.length} Zeichen erhalten)`)
    if (!/<\/html>/i.test(html)) {
      throw new ForgeError('Das Spiel wurde zu lang und ist unvollständig.', `Stell in den Einstellungen die Denktiefe auf „Schnell“ oder beschreib eine kleinere Idee. (${html.length} Zeichen Code)`)
    }
    return { html, cost: total }
  }

  const first = await call([{ type: 'text', text: editText(job.base, job.version, job.history, job.wish, false) }], 'connect')
  const blocks = parseEdits(first.text)
  if (blocks.length && first.stopReason !== 'max_tokens') {
    const applied = applyEdits(job.base, blocks)
    if (applied.failed === 0) return { html: applied.html, cost: total }
  } else if (!blocks.length) {
    const full = extractHtml(first.text)
    if (full && first.stopReason !== 'max_tokens') return { html: full, cost: total }
  }
  // Ersetzungen passten nicht: einmal komplett neu schreiben lassen.
  const second = await call([{ type: 'text', text: editText(job.base, job.version, job.history, job.wish, true) }], 'retry')
  const html = extractHtml(second.text)
  if (!html || second.stopReason === 'max_tokens') {
    throw new ForgeError('Die Änderung hat nicht geklappt.', 'Formuliere sie etwas anders und versuch es nochmal.')
  }
  return { html, cost: total }
}

/** Fotos werden verkleinert, bevor sie zu Claude gehen – spart Tokens und Upload. */
export async function loadSketch(file: File): Promise<Sketch> {
  const bitmap = await createImageBitmap(file)
  const max = 1280
  const scale = Math.min(1, max / Math.max(bitmap.width, bitmap.height))
  const w = Math.max(1, Math.round(bitmap.width * scale))
  const h = Math.max(1, Math.round(bitmap.height * scale))
  const c = document.createElement('canvas')
  c.width = w
  c.height = h
  const ctx = c.getContext('2d')!
  ctx.fillStyle = '#fff'
  ctx.fillRect(0, 0, w, h)
  ctx.drawImage(bitmap, 0, 0, w, h)
  bitmap.close()
  const url = c.toDataURL('image/jpeg', 0.85)
  return { data: url.slice(url.indexOf(',') + 1), mediaType: 'image/jpeg', url }
}

function stripFence(t: string): string {
  return t.replace(/^\s*```[a-z]*\n?/i, '').replace(/\n?```\s*$/, '')
}

function continueText(partial: string): string {
  const tail = partial.slice(-1500)
  return [
    'Du hast ein HTML-Spiel geschrieben, aber die Ausgabe wurde abgeschnitten. Hier ist der GESAMTE bisherige Code:',
    '<bisher>', partial, '</bisher>', '',
    'Schreib JETZT nur die Fortsetzung – beginne exakt mit dem nächsten Zeichen nach diesem Ende:',
    '<ende>', tail, '</ende>', '',
    'Keine Wiederholung, kein Markdown, keine Erklärung. Bring das Spiel kompakt zu Ende und schließe mit </html>. Denk nur kurz nach.',
  ].join('\n')
}
