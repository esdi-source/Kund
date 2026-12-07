export interface Version {
  html: string
  note: string
  at: number
  cost: number
}

export interface Game {
  id: string
  title: string
  color: string
  description: string
  createdAt: number
  updatedAt: number
  versions: Version[]
  current: number
  store: Record<string, string>
  cost: number
}

let dbp: Promise<IDBDatabase> | null = null

function open(): Promise<IDBDatabase> {
  dbp ??= new Promise((resolve, reject) => {
    const req = indexedDB.open('spielschmiede', 1)
    req.onupgradeneeded = () => req.result.createObjectStore('games', { keyPath: 'id' })
    req.onsuccess = () => resolve(req.result)
    req.onerror = () => reject(req.error)
  })
  return dbp
}

function run<T>(mode: IDBTransactionMode, fn: (s: IDBObjectStore) => IDBRequest<T>): Promise<T> {
  return open().then(
    (db) =>
      new Promise<T>((resolve, reject) => {
        const tx = db.transaction('games', mode)
        const req = fn(tx.objectStore('games'))
        tx.oncomplete = () => resolve(req.result)
        tx.onerror = () => reject(tx.error)
        tx.onabort = () => reject(tx.error)
      }),
  )
}

export async function listGames(): Promise<Game[]> {
  const all = await run<Game[]>('readonly', (s) => s.getAll() as IDBRequest<Game[]>)
  return all.sort((a, b) => b.updatedAt - a.updatedAt)
}

export function putGame(g: Game): Promise<unknown> {
  return run('readwrite', (s) => s.put(g)).catch(() => undefined)
}

export function deleteGame(id: string): Promise<unknown> {
  return run('readwrite', (s) => s.delete(id)).catch(() => undefined)
}
