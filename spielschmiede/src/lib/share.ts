// Ein Spiel steckt komplett im Link (komprimiert im #-Teil): Freunde brauchen keinen Key zum Spielen.

export interface SharedGame {
  title: string
  color: string
  html: string
}

async function pipe(bytes: Uint8Array, stream: CompressionStream | DecompressionStream): Promise<Uint8Array> {
  const out = new Blob([bytes as BlobPart]).stream().pipeThrough(stream)
  return new Uint8Array(await new Response(out).arrayBuffer())
}

function toB64url(bytes: Uint8Array): string {
  let s = ''
  for (let i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode(...bytes.subarray(i, i + 0x8000))
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '')
}

function fromB64url(s: string): Uint8Array {
  let b = s.replace(/-/g, '+').replace(/_/g, '/')
  while (b.length % 4) b += '='
  const bin = atob(b)
  const out = new Uint8Array(bin.length)
  for (let i = 0; i < bin.length; i++) out[i] = bin.charCodeAt(i)
  return out
}

export async function encodeShare(g: SharedGame): Promise<string> {
  const json = JSON.stringify({ v: 1, t: g.title, c: g.color, h: g.html })
  return toB64url(await pipe(new TextEncoder().encode(json), new CompressionStream('deflate-raw')))
}

export async function decodeShare(code: string): Promise<SharedGame | null> {
  try {
    const bytes = await pipe(fromB64url(code), new DecompressionStream('deflate-raw'))
    const o = JSON.parse(new TextDecoder().decode(bytes)) as { t?: unknown; c?: unknown; h?: unknown }
    if (typeof o.h !== 'string') return null
    return { title: String(o.t ?? 'Geteiltes Spiel').slice(0, 40), color: String(o.c ?? '#4f7cff'), html: o.h }
  } catch {
    return null
  }
}

export function shareUrl(code: string): string {
  return `${location.origin}${location.pathname}#s=${code}`
}
