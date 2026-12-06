export type Category = 'br' | 'track' | 'instrument' | 'car' | 'lego'

export interface Item {
  /** Eindeutiger Schlüssel über alle Kategorien, z. B. "br:CID_123" */
  key: string
  name: string
  type: string
  rarity: string
  rarityName: string
  series?: string
  img: string
  cat: Category
  desc?: string
  set?: string
}

export interface Offer {
  /** offerId + Starttag, damit wiederkehrende Angebote getrennt bleiben */
  id: string
  /** Erster Shop-Tag (UTC-Datum, YYYY-MM-DD) */
  in: string
  /** Letzter Shop-Tag (UTC-Datum, YYYY-MM-DD) */
  last: string
  /** Exakter Zeitpunkt, ab dem das Angebot weg ist (ISO) */
  out: string
  price: number
  regular: number
  name: string
  bundle: boolean
  banner?: string
  section: string
  sectionIdx: number
  sort: number
  tile: number
  colors: string[]
  img: string
  items: Item[]
}

export interface Shop {
  day: string
  hash: string
  fetchedAt: string
  vbuck: string
  offers: Offer[]
}

export interface History {
  /** Erster Tag, an dem der Shop vollständig beobachtet wurde */
  firstDay: string
  updatedAt: string
  offers: Offer[]
}
