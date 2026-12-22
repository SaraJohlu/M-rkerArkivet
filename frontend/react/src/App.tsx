import { useState } from 'react'
import './App.css'

interface Items {
  title: string
  year: string | number | null
  cover_url: string | null
  media_type: string
  author?: string
  director?: string
}

function App() {
const [query, setQuery] = useState<string>('')
const [mediaType, setMediatype] = useState<'movies'|'books'|'series'|'documentry'>('movies')
const [result, setResult] = useState<Items[]>([])
const [loading, setLoading] = useState<boolean>(false)

const handleSearch = async (e: React.SubmitEvent<HTMLFormElement>) => {
  e.preventDefault()
  if (!query.trim()) return

  setLoading(true)
  try {
    const host = '127.0.0.1:8000'
    const response = await fetch (`http://${host}/search/${mediaType}?query=${encodeURIComponent(query)}`)
    const data: Items[] = await response.json()
    setResult(data)
  } catch (error) {
    console.error ('Fel vid sökning:', error)
  } finally {
    setLoading(false)
  }
}

  return (
    <>
 <div style={{ maxWidth: '800px', margin: '0 auto', padding: '2rem', fontFamily: 'sans-serif' }}>
      <h1>MörkerArkivet</h1>

      <form onSubmit={handleSearch} style={{ display: 'flex', gap: '0.5rem', marginBottom: '2rem' }}>
        <select
          value={mediaType}
          onChange={(e) => setMediatype(e.target.value as 'movies' | 'books')}
          style={{ padding: '0.5rem' }}
        >
          <option value="movies">Film</option>
          <option value="books">Bok</option>
        </select>

        <input
          type="text"
          placeholder="Sök skräck, thriller eller sci-fi (t.ex. Alien, Dune)..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          style={{ flex: 1, padding: '0.5rem' }}
        />

        <button type="submit" style={{ padding: '0.5rem 1rem', cursor: 'pointer' }}>
          Sök
        </button>
      </form>

      {loading && <p>Söker i arkivet...</p>}

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(150px, 1fr))', gap: '1rem' }}>
        {result.map((item, index) => (
          <div key={index} style={{ border: '1px solid #ddd', borderRadius: '8px', padding: '0.75rem' }}>
            {item.cover_url ? (
              <img
                src={item.cover_url}
                alt={item.title}
                style={{ width: '100%', height: '210px', objectFit: 'cover', borderRadius: '4px' }}
              />
            ) : (
              <div style={{ height: '210px', background: '#eee', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
                Ingen bild
              </div>
            )}
            <h3 style={{ fontSize: '1rem', margin: '0.5rem 0 0.25rem' }}>{item.title}</h3>
            <p style={{ fontSize: '0.85rem', color: '#666', margin: 0 }}>{item.year}</p>
          </div>
        ))}
      </div>
    </div>
    </>
  )
}

export default App
