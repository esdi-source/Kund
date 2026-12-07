import type AnthropicSdk from '@anthropic-ai/sdk'
import type { BetaContentBlockParam } from '@anthropic-ai/sdk/resources/beta/messages'
import { costOf, priceOf, type Effort, type ModelId } from './models.ts'
import { SYSTEM_PROMPT } from './prompt.ts'

export interface CallOptions {
  apiKey: string
  model: ModelId
  effort: Effort
  content: BetaContentBlockParam[]
  signal: AbortSignal
  onThinking: (delta: string) => void
  onText: (delta: string) => void
}

export interface CallResult {
  text: string
  stopReason: string | null
  cost: number
  model: string
}

export class ForgeError extends Error {
  hint?: string
  constructor(message: string, hint?: string) {
    super(message)
    this.hint = hint
  }
}

/** Ein Aufruf direkt aus dem Browser; der Key geht nur an api.anthropic.com. */
export async function callClaude(o: CallOptions): Promise<CallResult> {
  // Das SDK wird erst beim ersten Schmieden geladen – die App startet so schneller.
  const { default: Anthropic } = await import('@anthropic-ai/sdk')
  const baseURL = import.meta.env.DEV ? (localStorage.getItem('spielschmiede.dev.baseURL') ?? undefined) : undefined
  const client = new Anthropic({ apiKey: o.apiKey, baseURL, dangerouslyAllowBrowser: true, maxRetries: 2 })
  let streamed = 0
  // Lehnt Claude eine Anfrage ab, springt serverseitig ein Ausweichmodell ein (fallbacks: 'default').
  const open = (withFallback: boolean) =>
    client.beta.messages.stream(
      {
        model: o.model,
        max_tokens: 40000,
        ...(withFallback ? { betas: ['server-side-fallback-2026-07-01'], fallbacks: 'default' as const } : {}),
        thinking: { type: 'adaptive', display: 'summarized' },
        output_config: { effort: o.effort },
        system: SYSTEM_PROMPT,
        messages: [{ role: 'user', content: o.content }],
      },
      { signal: o.signal },
    )
  const wire = (stream: ReturnType<typeof open>) =>
    stream
      .on('thinking', (d) => {
        streamed += d.length
        o.onThinking(d)
      })
      .on('text', (d) => {
        streamed += d.length
        o.onText(d)
      })
  try {
    let stream = wire(open(true))
    try {
      await stream.withResponse()
    } catch (err) {
      // Nimmt die API die Ausweich-Option nicht an, einmal ohne sie versuchen (ein 400 kostet nichts).
      if (!(err instanceof Anthropic.BadRequestError && /fallback|beta/i.test(err.message))) throw err
      stream = wire(open(false))
    }
    const msg = await stream.finalMessage()
    const text = msg.content.map((b) => (b.type === 'text' ? b.text : '')).join('')
    if (msg.stop_reason === 'refusal') {
      throw new ForgeError('Claude möchte dieses Spiel nicht bauen.', 'Formuliere die Idee etwas anders und versuch es nochmal.')
    }
    return { text, stopReason: msg.stop_reason, cost: costOf(msg.model, msg.usage), model: msg.model }
  } catch (err) {
    throw toForgeError(Anthropic, err, o.model, streamed)
  }
}

/** Grobe Kostenschätzung für abgebrochene Läufe (bezahlt wird, was schon erzeugt wurde). */
export function estimateCost(model: string, chars: number): number {
  return ((chars / 3.4) * priceOf(model)[1]) / 1e6
}

function toForgeError(Anthropic: typeof AnthropicSdk, err: unknown, model: string, streamed: number): ForgeError {
  if (err instanceof ForgeError) return err
  if (err instanceof Anthropic.APIUserAbortError) {
    const e = new ForgeError('Abgebrochen.')
    e.name = 'abort'
    ;(e as ForgeError & { cost?: number }).cost = estimateCost(model, streamed)
    return e
  }
  if (err instanceof Anthropic.AuthenticationError) {
    return new ForgeError('Der API-Key wurde abgelehnt.', 'Prüfe ihn in den Einstellungen – er beginnt mit sk-ant-.')
  }
  if (err instanceof Anthropic.PermissionDeniedError) {
    return new ForgeError('Dieser Key darf das Modell nicht nutzen.', 'Wähle in den Einstellungen ein anderes Modell.')
  }
  if (err instanceof Anthropic.RateLimitError) {
    const body = err.error as { error?: { details?: { error_code?: string } } } | undefined
    if (body?.error?.details?.error_code === 'enforced_spend_limit_reached') {
      return new ForgeError('Das monatliche API-Limit ist erreicht.', 'Im Claude Console kannst du das Limit anpassen.')
    }
    const wait = err.headers?.get('retry-after')
    return new ForgeError('Gerade zu viele Anfragen.', wait ? `In etwa ${wait} Sekunden nochmal versuchen.` : 'In einer Minute nochmal versuchen.')
  }
  if (err instanceof Anthropic.BadRequestError) {
    if (/credit balance/i.test(err.message)) {
      return new ForgeError('Das Guthaben ist aufgebraucht.', 'Unter platform.claude.com → Billing kannst du aufladen.')
    }
    if (/usage limits/i.test(err.message)) {
      return new ForgeError('Dein eigenes Ausgabenlimit ist erreicht.', 'Du kannst es in der Claude Console anheben.')
    }
    return new ForgeError('Die Anfrage wurde abgelehnt.', err.message.slice(0, 200))
  }
  if (err instanceof Anthropic.InternalServerError || (err instanceof Anthropic.APIError && err.status === 529)) {
    return new ForgeError('Claude ist gerade überlastet.', 'Gleich nochmal versuchen.')
  }
  if (err instanceof Anthropic.APIConnectionError) {
    return new ForgeError('Keine Verbindung zu Claude.', 'Internet prüfen und nochmal versuchen.')
  }
  if (err instanceof Anthropic.APIError) {
    return new ForgeError(`Fehler ${err.status ?? ''} von der API.`.replace('  ', ' '), err.message.slice(0, 200))
  }
  return new ForgeError('Unerwarteter Fehler.', err instanceof Error ? err.message.slice(0, 200) : String(err))
}
