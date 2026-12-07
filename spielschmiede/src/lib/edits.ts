// SEARCH/REPLACE-Blöcke: kleine Änderungen kosten so nur einen Bruchteil einer kompletten Neufassung.

export interface EditBlock {
  search: string
  replace: string
}

export function parseEdits(text: string): EditBlock[] {
  const blocks: EditBlock[] = []
  let mode: 'out' | 'search' | 'replace' = 'out'
  let search: string[] = []
  let replace: string[] = []
  for (const line of text.split(/\r?\n/)) {
    const t = line.trim()
    if (mode === 'out' && /^<{5,9}\s*SEARCH$/.test(t)) {
      mode = 'search'
      search = []
      replace = []
    } else if (mode === 'search' && /^={5,9}$/.test(t)) {
      mode = 'replace'
    } else if (mode === 'replace' && /^>{5,9}\s*REPLACE$/.test(t)) {
      blocks.push({ search: search.join('\n'), replace: replace.join('\n') })
      mode = 'out'
    } else if (mode === 'search') {
      search.push(line)
    } else if (mode === 'replace') {
      replace.push(line)
    }
  }
  return blocks
}

function applyOne(doc: string, b: EditBlock): string | null {
  if (b.search === '') return null
  const at = doc.indexOf(b.search)
  if (at >= 0) return doc.slice(0, at) + b.replace + doc.slice(at + b.search.length)
  // Zweiter Versuch: Zeilen ohne Rücksicht auf Einrückung und Leerzeichen am Rand vergleichen.
  const lines = doc.split('\n')
  const want = b.search.split('\n').map((l) => l.trim())
  while (want.length && want[0] === '') want.shift()
  while (want.length && want[want.length - 1] === '') want.pop()
  if (!want.length) return null
  for (let i = 0; i + want.length <= lines.length; i++) {
    let ok = true
    for (let j = 0; j < want.length; j++) {
      if (lines[i + j].trim() !== want[j]) {
        ok = false
        break
      }
    }
    if (ok) {
      const repl = b.replace.replace(/^\n+|\n+$/g, '')
      return [...lines.slice(0, i), ...(repl === '' ? [] : repl.split('\n')), ...lines.slice(i + want.length)].join('\n')
    }
  }
  return null
}

export interface ApplyResult {
  html: string
  failed: number
}

export function applyEdits(doc: string, blocks: EditBlock[]): ApplyResult {
  let html = doc
  let failed = 0
  for (const b of blocks) {
    const next = applyOne(html, b)
    if (next === null) failed++
    else html = next
  }
  return { html, failed }
}
