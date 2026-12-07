// Holt das HTML-Dokument aus Claudes Antwort, liest Titel/Farbe und baut die abgeschottete Spiel-Seite.

export function extractHtml(text: string): string | null {
  let t = text.trim()
  if (!/^<!doctype|^<html/i.test(t)) {
    const fence = t.match(/```(?:html)?[^\n]*\n([\s\S]*?)(?:\n```|$)/i)
    if (fence) t = fence[1]
  }
  const start = t.search(/<!doctype html|<html[\s>]/i)
  if (start < 0) return null
  const end = t.toLowerCase().lastIndexOf('</html>')
  const doc = end > start ? t.slice(start, end + 7) : t.slice(start)
  return /<script|<canvas|<svg|<body/i.test(doc) ? doc : null
}

function decode(s: string): string {
  return s
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;|&apos;/g, "'")
    .replace(/&#(\d+);/g, (_, n: string) => String.fromCodePoint(Number(n)))
    .replace(/&amp;/g, '&')
}

function metaContent(html: string, name: string): string {
  const tags = html.match(/<meta\b[^>]*>/gi) ?? []
  for (const tag of tags) {
    if (new RegExp(`name\\s*=\\s*["']${name}["']`, 'i').test(tag)) {
      const m = tag.match(/content\s*=\s*"([^"]*)"|content\s*=\s*'([^']*)'/i)
      if (m) return decode((m[1] ?? m[2] ?? '').trim())
    }
  }
  return ''
}

export interface Meta {
  title: string
  color: string
  description: string
}

export function readMeta(html: string): Meta {
  const title = decode(html.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1]?.trim() ?? '')
  const color = metaContent(html, 'theme-color')
  return {
    title: title.slice(0, 40) || 'Ohne Titel',
    color: /^#[0-9a-f]{3}([0-9a-f]{3})?$/i.test(color) ? color : '#4f7cff',
    description: metaContent(html, 'description').slice(0, 240),
  }
}

// Spiele laufen ohne Netz und ohne Zugriff auf die App (kein allow-same-origin) – also auch nicht auf den API-Key.
const CSP =
  "default-src 'none'; script-src 'unsafe-inline' 'unsafe-eval' blob:; style-src 'unsafe-inline'; img-src data: blob:; media-src data: blob:; font-src data:; worker-src blob:; connect-src data: blob:"

// Eine Zeile, damit Zeilennummern in Fehlermeldungen zum Code des Spiels passen.
const BRIDGE =
  "(function(){var P=window.parent,D=__STORE__;function s(m){m.__ss=1;try{P.postMessage(m,'*')}catch(e){}}" +
  "function sv(){s({type:'store',data:D})}" +
  "window.addEventListener('error',function(e){s({type:'error',msg:String(e.message||'Fehler'),line:e.lineno||0})});" +
  "window.addEventListener('unhandledrejection',function(e){var r=e.reason;s({type:'error',msg:'Promise: '+String(r&&r.message||r),line:0})});" +
  "var L={getItem:function(k){k=String(k);return Object.prototype.hasOwnProperty.call(D,k)?D[k]:null},setItem:function(k,v){k=String(k);v=String(v);if(D[k]===v)return;D[k]=v;sv()},removeItem:function(k){delete D[String(k)];sv()},clear:function(){for(var k in D)delete D[k];sv()},key:function(i){return Object.keys(D)[i]||null}};" +
  "Object.defineProperty(L,'length',{get:function(){return Object.keys(D).length}});" +
  "var M={},S={getItem:function(k){return Object.prototype.hasOwnProperty.call(M,k)?M[k]:null},setItem:function(k,v){M[k]=String(v)},removeItem:function(k){delete M[k]},clear:function(){M={}},key:function(i){return Object.keys(M)[i]||null}};" +
  "try{Object.defineProperty(window,'localStorage',{value:L,configurable:true})}catch(e){}" +
  "try{Object.defineProperty(window,'sessionStorage',{value:S,configurable:true})}catch(e){}" +
  "window.alert=function(m){s({type:'log',msg:String(m)})};window.confirm=function(){return true};window.prompt=function(){return null};" +
  "s({type:'ready'})})();"

export function buildSrcdoc(html: string, store: Record<string, string>): string {
  const data = JSON.stringify(store ?? {}).replace(/</g, '\\u003c')
  const inject = `<meta http-equiv="Content-Security-Policy" content="${CSP}"><script>${BRIDGE.replace('__STORE__', () => data)}</script>`
  const head = html.match(/<head\b[^>]*>/i)
  if (head && head.index !== undefined) {
    const at = head.index + head[0].length
    return html.slice(0, at) + inject + html.slice(at)
  }
  const root = html.match(/<html\b[^>]*>/i)
  if (root && root.index !== undefined) {
    const at = root.index + root[0].length
    return html.slice(0, at) + '<head>' + inject + '</head>' + html.slice(at)
  }
  return inject + html
}
