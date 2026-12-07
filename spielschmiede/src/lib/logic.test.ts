import { describe, expect, it } from 'vitest'
import { applyEdits, parseEdits } from './edits.ts'
import { buildSrcdoc, extractHtml, readMeta } from './html.ts'
import { decodeShare, encodeShare } from './share.ts'
import { DEMO_HTML } from './demo.ts'

const DOC = `<!DOCTYPE html>
<html><head><title>Käse &amp; Kometen</title>
<meta name="theme-color" content="#ff00aa">
<meta content="Ein Hamster im All." name="description">
</head><body><script>
  let speed = 2;
  function go() {
    return speed * 2;
  }
</script></body></html>`

describe('extractHtml', () => {
  it('nimmt reines HTML', () => {
    expect(extractHtml(DOC)).toBe(DOC)
  })
  it('holt HTML aus Code-Zäunen und Geplauder', () => {
    expect(extractHtml('Hier ist dein Spiel:\n```html\n' + DOC + '\n```\nViel Spaß!')).toBe(DOC)
  })
  it('lehnt Text ohne Dokument ab', () => {
    expect(extractHtml('Tut mir leid.')).toBeNull()
  })
})

describe('readMeta', () => {
  it('liest Titel, Farbe und Beschreibung', () => {
    expect(readMeta(DOC)).toEqual({ title: 'Käse & Kometen', color: '#ff00aa', description: 'Ein Hamster im All.' })
  })
  it('hat Vorgaben, wenn etwas fehlt', () => {
    expect(readMeta('<html><body></body></html>').color).toBe('#4f7cff')
  })
})

describe('edits', () => {
  it('parst und wendet exakte Blöcke an', () => {
    const text = '<<<<<<< SEARCH\n  let speed = 2;\n=======\n  let speed = 5;\n>>>>>>> REPLACE'
    const r = applyEdits(DOC, parseEdits(text))
    expect(r.failed).toBe(0)
    expect(r.html).toContain('let speed = 5;')
  })
  it('verzeiht abweichende Einrückung', () => {
    const text = '<<<<<<< SEARCH\nfunction go() {\nreturn speed * 2;\n=======\nfunction go() {\n    return speed * 3;\n>>>>>>> REPLACE'
    const r = applyEdits(DOC, parseEdits(text))
    expect(r.failed).toBe(0)
    expect(r.html).toContain('    return speed * 3;')
    expect(r.html).not.toContain('speed * 2')
  })
  it('kann Zeilen löschen und meldet Fehlschläge', () => {
    const blocks = parseEdits('<<<<<<< SEARCH\n  let speed = 2;\n=======\n>>>>>>> REPLACE\n<<<<<<< SEARCH\ngibt es nicht\n=======\nx\n>>>>>>> REPLACE')
    expect(blocks).toHaveLength(2)
    const r = applyEdits(DOC, blocks)
    expect(r.failed).toBe(1)
    expect(r.html).not.toContain('let speed')
  })
})

describe('buildSrcdoc', () => {
  it('setzt Sandbox-Regeln in dieselbe Zeile wie <head>', () => {
    const out = buildSrcdoc(DOC, { best: '42</script>' })
    expect(out.split('\n').length).toBe(DOC.split('\n').length)
    expect(out).toContain('Content-Security-Policy')
    expect(out).not.toContain('42</script>')
  })
})

describe('share', () => {
  it('packt ein Spiel in den Link und wieder aus', async () => {
    const code = await encodeShare({ title: 'Funkenflug', color: '#ff7a1a', html: DEMO_HTML })
    expect(code).toMatch(/^[\w-]+$/)
    expect(code.length).toBeLessThan(DEMO_HTML.length)
    expect(await decodeShare(code)).toEqual({ title: 'Funkenflug', color: '#ff7a1a', html: DEMO_HTML })
    expect(await decodeShare('kaputt')).toBeNull()
  })
})
