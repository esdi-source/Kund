import { useState } from 'react'
import type { Offer } from '../lib/types.ts'
import { tileStyle } from './Tile.tsx'

interface Props {
  names: string[]
  offers: Offer[]
  onLogin: (name: string) => void
}

export function Login({ names, offers, onLogin }: Props) {
  const [name, setName] = useState('')
  const pics = [...offers].filter(o => o.items[0].cat === 'br').sort((a, b) => b.price - a.price).slice(0, 9)
  const cols = [0, 1, 2].map(c => pics.filter((_, i) => i % 3 === c))

  return (
    <div className="login">
      <div className="collage" aria-hidden="true">
        {cols.map((col, i) => (
          <div key={i} style={{ marginTop: i === 1 ? -40 : 0 }}>
            {col.map(o => (
              <div key={o.id} className="tile" style={tileStyle(o)}>
                <div className="bg" />
                <img className="art" src={o.img} alt="" />
              </div>
            ))}
          </div>
        ))}
      </div>
      <form className="lform" onSubmit={e => { e.preventDefault(); if (name.trim()) onLogin(name) }}>
        <h1>Shop-Tracker</h1>
        <p>Was heute neu ist, was bald verschwindet und wann du wieder rein musst.</p>
        {names.length > 0 && (
          <div className="known">
            {names.map(n => <button type="button" key={n} className="chip" onClick={() => onLogin(n)}>{n}</button>)}
          </div>
        )}
        <label htmlFor="name">Dein Name</label>
        <input id="name" value={name} onChange={e => setName(e.target.value)} autoComplete="given-name" autoCapitalize="words" maxLength={24} placeholder="z. B. Jonas" />
        <button className="btn primary" type="submit" disabled={!name.trim()}>Los geht’s</button>
      </form>
    </div>
  )
}
