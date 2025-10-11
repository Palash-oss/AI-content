import { useState, useEffect } from 'react'
import { trendingSongsAPI } from '../services/api'
import toast from 'react-hot-toast'
import { Music, Search, TrendingUp, CheckCircle2, Filter, Sparkles, X } from 'lucide-react'

const TrendingSongs = ({ onSongsSelected, selectedSongs = [] }) => {
  const [songs, setSongs] = useState([])
  const [loading, setLoading] = useState(false)
  const [searchQuery, setSearchQuery] = useState('')
  const [selected, setSelected] = useState(selectedSongs)
  const [genres, setGenres] = useState([])
  const [selectedGenre, setSelectedGenre] = useState('')
  const [recommendations, setRecommendations] = useState([])
  const [showRecommendations, setShowRecommendations] = useState(false)

  useEffect(() => {
    fetchTrendingSongs()
    fetchGenres()
  }, [])

  useEffect(() => {
    if (selected.length > 0) {
      fetchRecommendations()
    } else {
      setRecommendations([])
      setShowRecommendations(false)
    }
  }, [selected])

  const fetchTrendingSongs = async () => {
    try {
      setLoading(true)
      const response = await trendingSongsAPI.getAll(100)
      setSongs(response.data.songs)
    } catch (error) {
      toast.error('Failed to load songs')
    } finally {
      setLoading(false)
    }
  }

  const fetchGenres = async () => {
    try {
      const response = await trendingSongsAPI.getAllGenres()
      setGenres(response.data.genres)
    } catch (error) {
      console.error('Failed to load genres:', error)
    }
  }

  const fetchRecommendations = async () => {
    try {
      const songIds = selected.map(s => s.id)
      const response = await trendingSongsAPI.getRecommendations(songIds, 10)
      setRecommendations(response.data.recommendations || [])
    } catch (error) {
      console.error('Failed to load recommendations:', error)
    }
  }

  const handleSearch = async () => {
    try {
      setLoading(true)
      setSelectedGenre('')
      const response = await trendingSongsAPI.search(searchQuery.trim(), 100)
      setSongs(response.data.songs)
      if (response.data.songs.length === 0 && searchQuery.trim()) {
        toast('No songs found. Try a different search term.', { icon: '🔍' })
      }
    } catch (error) {
      toast.error('Search failed')
    } finally {
      setLoading(false)
    }
  }

  const handleGenreFilter = async (genre) => {
    if (genre === selectedGenre) {
      setSelectedGenre('')
      fetchTrendingSongs()
      return
    }

    try {
      setLoading(true)
      setSelectedGenre(genre)
      setSearchQuery('')
      const response = await trendingSongsAPI.getByGenre(genre, 100)
      setSongs(response.data.songs)
    } catch (error) {
      toast.error('Failed to filter by genre')
    } finally {
      setLoading(false)
    }
  }

  const clearFilters = () => {
    setSearchQuery('')
    setSelectedGenre('')
    fetchTrendingSongs()
  }

  const toggleSongSelection = (song) => {
    const isSelected = selected.some(s => s.id === song.id)
    let newSelected

    if (isSelected) {
      newSelected = selected.filter(s => s.id !== song.id)
    } else {
      // Limit to 3 songs maximum
      if (selected.length >= 3) {
        toast.error('You can select up to 3 songs only')
        return
      }
      newSelected = [...selected, song]
    }

    setSelected(newSelected)
    onSongsSelected(newSelected)
  }

  const isSelected = (songId) => {
    return selected.some(s => s.id === songId)
  }

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between text-primary-900 mb-3">
        <div className="flex items-center gap-2">
          <TrendingUp className="w-5 h-5" />
          <h4 className="font-semibold">Browse 100+ Songs</h4>
          <span className="text-xs bg-primary-100 text-primary-700 px-2 py-1 rounded-full">
            {selected.length}/3 selected
          </span>
        </div>
        {(searchQuery || selectedGenre) && (
          <button
            onClick={clearFilters}
            className="text-xs flex items-center gap-1 text-primary-600 hover:text-primary-900"
          >
            <X className="w-3 h-3" />
            Clear filters
          </button>
        )}
      </div>

      {/* Search Bar */}
      <div className="space-y-2">
        <div className="flex gap-2">
          <div className="relative flex-1">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-primary-400" />
            <input
              type="text"
              placeholder="Search any song, artist, album, or genre..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
              className="input-field pl-10"
              disabled={selectedGenre !== ''}
            />
          </div>
          <button
            onClick={handleSearch}
            disabled={selectedGenre !== ''}
            className="px-4 py-2 bg-primary-900 text-white rounded-md hover:bg-primary-800 transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Search
          </button>
        </div>

        {/* Genre Filter */}
        <div className="flex items-center gap-2">
          <Filter className="w-4 h-4 text-primary-600" />
          <span className="text-xs font-medium text-primary-700">Filter by Genre:</span>
          <div className="flex flex-wrap gap-1">
            {genres.slice(0, 8).map((genre) => (
              <button
                key={genre}
                onClick={() => handleGenreFilter(genre)}
                className={`px-2 py-1 text-xs rounded-full transition-colors ${
                  selectedGenre === genre
                    ? 'bg-primary-900 text-white'
                    : 'bg-primary-100 text-primary-700 hover:bg-primary-200'
                }`}
              >
                {genre}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Songs List */}
      {loading ? (
        <div className="text-center py-8">
          <div className="animate-spin rounded-full h-8 w-8 border-2 border-primary-900 border-t-transparent mx-auto"></div>
        </div>
      ) : (
        <div className="max-h-96 overflow-y-auto space-y-2 border border-primary-200 rounded-md p-3 bg-primary-50">
          {songs.length === 0 ? (
            <div className="text-center py-8 text-primary-500">
              <Music className="w-12 h-12 mx-auto mb-2 opacity-50" />
              <p>No songs found</p>
            </div>
          ) : (
            songs.map((song) => (
              <div
                key={song.id}
                onClick={() => toggleSongSelection(song)}
                className={`p-3 rounded-md cursor-pointer transition-all ${
                  isSelected(song.id)
                    ? 'bg-primary-900 text-white'
                    : 'bg-white hover:bg-primary-100 text-primary-900'
                }`}
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-2">
                      <Music className="w-4 h-4 flex-shrink-0" />
                      <h5 className="font-semibold text-sm truncate">{song.title}</h5>
                      {isSelected(song.id) && (
                        <CheckCircle2 className="w-4 h-4 flex-shrink-0" />
                      )}
                    </div>
                    <p className={`text-xs mt-1 ${isSelected(song.id) ? 'text-primary-200' : 'text-primary-600'}`}>
                      {song.artist}
                    </p>
                    <div className="flex items-center gap-2 mt-1">
                      <span className={`text-xs px-2 py-0.5 rounded ${
                        isSelected(song.id) 
                          ? 'bg-primary-800 text-primary-100' 
                          : 'bg-primary-100 text-primary-700'
                      }`}>
                        {song.genre}
                      </span>
                      <span className={`text-xs ${isSelected(song.id) ? 'text-primary-300' : 'text-primary-500'}`}>
                        🔥 {song.popularity}% popularity
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      )}

      {/* Info and Recommendations */}
      {selected.length > 0 && (
        <div className="space-y-2">
          <div className="text-xs text-primary-600 italic">
            💡 Selected songs will be incorporated into your social media content
          </div>
          
          {recommendations.length > 0 && (
            <div>
              <button
                onClick={() => setShowRecommendations(!showRecommendations)}
                className="text-xs flex items-center gap-1 text-primary-700 hover:text-primary-900 font-medium"
              >
                <Sparkles className="w-3 h-3" />
                {showRecommendations ? 'Hide' : 'Show'} {recommendations.length} recommendations based on your selection
              </button>
              
              {showRecommendations && (
                <div className="mt-2 max-h-48 overflow-y-auto space-y-1 border border-primary-200 rounded-md p-2 bg-gradient-to-br from-purple-50 to-primary-50">
                  {recommendations.map((song) => (
                    <div
                      key={song.id}
                      onClick={() => toggleSongSelection(song)}
                      className="p-2 rounded cursor-pointer bg-white hover:bg-primary-100 transition-all text-xs"
                    >
                      <div className="flex items-center justify-between">
                        <div className="flex-1 min-w-0">
                          <div className="font-semibold text-primary-900 truncate">{song.title}</div>
                          <div className="text-primary-600">{song.artist} • {song.genre}</div>
                        </div>
                        <Sparkles className="w-3 h-3 text-purple-500 flex-shrink-0" />
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default TrendingSongs
