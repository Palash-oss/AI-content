import { useState, useEffect } from 'react'
import { sponsorshipAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'
import { 
  MapPin, Calendar, Users, DollarSign, Search, Trophy, 
  TrendingUp, Award, Target, Filter, X, Sparkles
} from 'lucide-react'

const EventsSponsorship = () => {
  const [activeTab, setActiveTab] = useState('events') // 'events' or 'influencers'
  
  // Events state
  const [events, setEvents] = useState([])
  const [cities, setCities] = useState([])
  const [categories, setCategories] = useState([])
  const [selectedCity, setSelectedCity] = useState('')
  const [selectedCategory, setSelectedCategory] = useState('')
  const [searchQuery, setSearchQuery] = useState('')
  const [loading, setLoading] = useState(false)
  
  // Influencers state (was Athletes)
  const [influencers, setInfluencers] = useState([])
  const [influencerCities, setInfluencerCities] = useState([])
  const [influencerCategories, setInfluencerCategories] = useState([])
  const [selectedInfluencerCategory, setSelectedInfluencerCategory] = useState('')
  const [selectedInfluencerCity, setSelectedInfluencerCity] = useState('')
  const [influencerSearchQuery, setInfluencerSearchQuery] = useState('')

  useEffect(() => {
    fetchEvents()
    fetchEventCities()
    fetchEventCategories()
  }, [])

  useEffect(() => {
    if (activeTab === 'influencers' && influencers.length === 0) {
      fetchInfluencers()
      fetchInfluencerCities()
      fetchInfluencerCategories()
    }
  }, [activeTab])

  const fetchEvents = async () => {
    try {
      setLoading(true)
      const response = await sponsorshipAPI.getEvents()
      setEvents(response.data.events)
    } catch (error) {
      toast.error('Failed to load events')
    } finally {
      setLoading(false)
    }
  }

  const fetchEventCities = async () => {
    try {
      const response = await sponsorshipAPI.getEventCities()
      setCities(response.data.cities)
    } catch (error) {
      console.error('Failed to load cities')
    }
  }

  const fetchEventCategories = async () => {
    try {
      const response = await sponsorshipAPI.getEventCategories()
      setCategories(response.data.categories)
    } catch (error) {
      console.error('Failed to load categories')
    }
  }

  const fetchInfluencers = async () => {
    try {
      setLoading(true)
      const response = await sponsorshipAPI.getAthletes()
      setInfluencers(response.data.influencers || [])
    } catch (error) {
      toast.error('Failed to load influencers')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const fetchInfluencerCities = async () => {
    try {
      const response = await sponsorshipAPI.getAthleteCities()
      setInfluencerCities(response.data.cities || [])
    } catch (error) {
      console.error('Failed to load influencer cities')
    }
  }

  const fetchInfluencerCategories = async () => {
    try {
      const response = await sponsorshipAPI.getAthleteSports()
      setInfluencerCategories(response.data.categories || [])
    } catch (error) {
      console.error('Failed to load influencer categories')
    }
  }

  const handleEventSearch = async () => {
    try {
      setLoading(true)
      if (searchQuery.trim()) {
        const response = await sponsorshipAPI.searchEvents(searchQuery)
        setEvents(response.data.events)
      } else if (selectedCity) {
        const response = await sponsorshipAPI.getEvents({ city: selectedCity })
        setEvents(response.data.events)
      } else if (selectedCategory) {
        const response = await sponsorshipAPI.getEvents({ category: selectedCategory })
        setEvents(response.data.events)
      } else {
        fetchEvents()
      }
    } catch (error) {
      toast.error('Search failed')
    } finally {
      setLoading(false)
    }
  }

  const handleInfluencerSearch = async () => {
    try {
      setLoading(true)
      if (influencerSearchQuery.trim()) {
        const response = await sponsorshipAPI.searchAthletes(influencerSearchQuery)
        setInfluencers(response.data.influencers || [])
      } else if (selectedInfluencerCity) {
        const response = await sponsorshipAPI.getAthletes({ city: selectedInfluencerCity })
        setInfluencers(response.data.influencers || [])
      } else if (selectedInfluencerCategory) {
        const response = await sponsorshipAPI.getAthletes({ category: selectedInfluencerCategory })
        setInfluencers(response.data.influencers || [])
      } else {
        fetchInfluencers()
      }
    } catch (error) {
      toast.error('Search failed')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const clearFilters = () => {
    setSearchQuery('')
    setSelectedCity('')
    setSelectedCategory('')
    setInfluencerSearchQuery('')
    setSelectedInfluencerCity('')
    setSelectedInfluencerCategory('')
    if (activeTab === 'events') {
      fetchEvents()
    } else {
      fetchInfluencers()
    }
  }

  const getTierColor = (tier) => {
    const colors = {
      'Elite': 'bg-purple-100 text-purple-800 border-purple-300',
      'Premier': 'bg-blue-100 text-blue-800 border-blue-300',
      'Premium': 'bg-green-100 text-green-800 border-green-300',
      'Rising Star': 'bg-yellow-100 text-yellow-800 border-yellow-300',
      'Professional': 'bg-orange-100 text-orange-800 border-orange-300',
      'Growth': 'bg-teal-100 text-teal-800 border-teal-300',
      'Local': 'bg-gray-100 text-gray-800 border-gray-300'
    }
    return colors[tier] || 'bg-gray-100 text-gray-800'
  }

  return (
    <DashboardLayout>
      {/* Header */}
      <div className="mb-8">
        <div className="flex items-center gap-3 mb-2">
          <Trophy className="w-8 h-8 text-primary-900" />
          <h1 className="text-3xl font-semibold tracking-tight text-primary-900">
            Events & Sponsorship Opportunities
          </h1>
        </div>
        <p className="text-primary-600">
          Discover events to sponsor and influencers to partner with across different cities
        </p>
      </div>

      {/* Tabs */}
      <div className="flex gap-2 mb-6">
        <button
          onClick={() => setActiveTab('events')}
          className={`px-6 py-3 rounded-lg font-medium transition-colors ${
            activeTab === 'events'
              ? 'bg-primary-900 text-white'
              : 'bg-white text-primary-700 border border-primary-200 hover:bg-primary-50'
          }`}
        >
          <div className="flex items-center gap-2">
            <Calendar className="w-5 h-5" />
            <span>Events</span>
          </div>
        </button>
        <button
          onClick={() => setActiveTab('influencers')}
          className={`px-6 py-3 rounded-lg font-medium transition-colors ${
            activeTab === 'influencers'
              ? 'bg-primary-900 text-white'
              : 'bg-white text-primary-700 border border-primary-200 hover:bg-primary-50'
          }`}
        >
          <div className="flex items-center gap-2">
            <Sparkles className="w-5 h-5" />
            <span>Influencers</span>
          </div>
        </button>
      </div>

      {activeTab === 'events' ? (
        <>
          {/* Events Search & Filters */}
          <div className="card mb-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-lg text-primary-900">Search & Filter Events</h3>
              {(searchQuery || selectedCity || selectedCategory) && (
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
            <div className="flex gap-2 mb-4">
              <div className="relative flex-1">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-primary-400" />
                <input
                  type="text"
                  placeholder="Search events by name, city, or category..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleEventSearch()}
                  className="input-field pl-10"
                />
              </div>
              <button
                onClick={handleEventSearch}
                className="px-6 py-2 bg-primary-900 text-white rounded-md hover:bg-primary-800 transition-colors"
              >
                Search
              </button>
            </div>

            {/* Location & Category Filters */}
            <div className="grid md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  <MapPin className="w-4 h-4 inline mr-1" />
                  Filter by City
                </label>
                <select
                  value={selectedCity}
                  onChange={(e) => {
                    setSelectedCity(e.target.value)
                    setSearchQuery('')
                  }}
                  className="input-field"
                >
                  <option value="">All Cities</option>
                  {cities.map((city) => (
                    <option key={city} value={city}>
                      {city}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  <Filter className="w-4 h-4 inline mr-1" />
                  Filter by Category
                </label>
                <select
                  value={selectedCategory}
                  onChange={(e) => {
                    setSelectedCategory(e.target.value)
                    setSearchQuery('')
                  }}
                  className="input-field"
                >
                  <option value="">All Categories</option>
                  {categories.map((category) => (
                    <option key={category} value={category}>
                      {category}
                    </option>
                  ))}
                </select>
              </div>
            </div>

            <button
              onClick={handleEventSearch}
              className="mt-4 w-full btn-primary"
            >
              Apply Filters
            </button>
          </div>

          {/* Events Grid */}
          {loading ? (
            <div className="text-center py-20">
              <div className="animate-spin rounded-full h-12 w-12 border-2 border-primary-900 border-t-transparent mx-auto"></div>
              <p className="mt-4 text-primary-600">Loading events...</p>
            </div>
          ) : (
            <>
              <div className="mb-4 text-sm text-primary-600">
                Showing {events.length} events
                {selectedCity && ` in ${selectedCity}`}
                {selectedCategory && ` in ${selectedCategory} category`}
              </div>
              <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                {events.map((event) => (
                  <div key={event.id} className="card hover:shadow-lg transition-shadow">
                    <div className="flex justify-between items-start mb-4">
                      <h3 className="font-bold text-lg text-primary-900 leading-tight">
                        {event.name}
                      </h3>
                      <span className={`px-2 py-1 rounded text-xs font-medium border ${getTierColor(event.tier)}`}>
                        {event.tier}
                      </span>
                    </div>

                    <div className="space-y-2 text-sm mb-4">
                      <div className="flex items-center gap-2 text-primary-600">
                        <MapPin className="w-4 h-4 flex-shrink-0" />
                        <span>{event.city}, {event.country}</span>
                      </div>

                      <div className="flex items-center gap-2 text-primary-600">
                        <Calendar className="w-4 h-4 flex-shrink-0" />
                        <span>{new Date(event.date).toLocaleDateString()}</span>
                      </div>

                      <div className="flex items-center gap-2 text-primary-600">
                        <Users className="w-4 h-4 flex-shrink-0" />
                        <span>{event.participants.toLocaleString()} participants</span>
                      </div>

                      <div className="flex items-center gap-2 text-primary-600">
                        <DollarSign className="w-4 h-4 flex-shrink-0" />
                        <span className="font-semibold">{event.sponsorshipCost}</span>
                      </div>

                      <div className="flex items-center gap-2 text-primary-600">
                        <TrendingUp className="w-4 h-4 flex-shrink-0" />
                        <span>{event.mediaReach}</span>
                      </div>
                    </div>

                    <div className="mb-4">
                      <p className="text-sm text-primary-600 line-clamp-2">
                        {event.description}
                      </p>
                    </div>

                    <div className="mb-4">
                      <div className="text-xs font-medium text-primary-700 mb-2">Benefits:</div>
                      <div className="flex flex-wrap gap-1">
                        {event.benefits.slice(0, 3).map((benefit, idx) => (
                          <span
                            key={idx}
                            className="px-2 py-1 bg-primary-100 text-primary-700 rounded text-xs"
                          >
                            {benefit}
                          </span>
                        ))}
                      </div>
                    </div>

                    <div className="pt-4 border-t border-primary-100">
                      <span className="inline-block px-3 py-1 bg-primary-100 text-primary-900 rounded-md text-xs font-medium">
                        {event.category}
                      </span>
                      <span className={`ml-2 text-xs font-medium ${
                        event.status === 'Open for sponsors' ? 'text-green-600' : 'text-orange-600'
                      }`}>
                        {event.status}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </>
          )}
        </>
      ) : (
        <>
          {/* Influencers Search & Filters */}
          <div className="card mb-6">
            <div className="flex items-center justify-between mb-4">
              <h3 className="font-semibold text-lg text-primary-900">Search & Filter Influencers</h3>
              {(influencerSearchQuery || selectedInfluencerCity || selectedInfluencerCategory) && (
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
            <div className="flex gap-2 mb-4">
              <div className="relative flex-1">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-primary-400" />
                <input
                  type="text"
                  placeholder="Search influencers by name, category, or niche..."
                  value={influencerSearchQuery}
                  onChange={(e) => setInfluencerSearchQuery(e.target.value)}
                  onKeyPress={(e) => e.key === 'Enter' && handleInfluencerSearch()}
                  className="input-field pl-10"
                />
              </div>
              <button
                onClick={handleInfluencerSearch}
                className="px-6 py-2 bg-primary-900 text-white rounded-md hover:bg-primary-800 transition-colors"
              >
                Search
              </button>
            </div>

            {/* City & Category Filters */}
            <div className="grid md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  <MapPin className="w-4 h-4 inline mr-1" />
                  Filter by City
                </label>
                <select
                  value={selectedInfluencerCity}
                  onChange={(e) => {
                    setSelectedInfluencerCity(e.target.value)
                    setInfluencerSearchQuery('')
                  }}
                  className="input-field"
                >
                  <option value="">All Cities</option>
                  {influencerCities.map((city) => (
                    <option key={city} value={city}>
                      {city}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  <Target className="w-4 h-4 inline mr-1" />
                  Filter by Category
                </label>
                <select
                  value={selectedInfluencerCategory}
                  onChange={(e) => {
                    setSelectedInfluencerCategory(e.target.value)
                    setInfluencerSearchQuery('')
                  }}
                  className="input-field"
                >
                  <option value="">All Categories</option>
                  {influencerCategories.map((cat) => (
                    <option key={cat} value={cat}>
                      {cat}
                    </option>
                  ))}
                </select>
              </div>
            </div>

            <button
              onClick={handleInfluencerSearch}
              className="mt-4 w-full btn-primary"
            >
              Apply Filters
            </button>
          </div>

          {/* Influencers Grid */}
          {loading ? (
            <div className="text-center py-20">
              <div className="animate-spin rounded-full h-12 w-12 border-2 border-primary-900 border-t-transparent mx-auto"></div>
              <p className="mt-4 text-primary-600">Loading influencers...</p>
            </div>
          ) : (
            <>
              <div className="mb-4 text-sm text-primary-600">
                Showing {influencers.length} influencers
                {selectedInfluencerCity && ` in ${selectedInfluencerCity}`}
                {selectedInfluencerCategory && ` in ${selectedInfluencerCategory}`}
              </div>
              <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
                {influencers.map((influencer) => (
                  <div key={influencer.id} className="card hover:shadow-lg transition-shadow">
                    <div className="flex justify-between items-start mb-4">
                      <div>
                        <h3 className="font-bold text-lg text-primary-900">
                          {influencer.name}
                        </h3>
                        <p className="text-sm text-primary-600">{influencer.category}</p>
                      </div>
                      <span className={`px-2 py-1 rounded text-xs font-medium border ${getTierColor(influencer.tier)}`}>
                        {influencer.tier}
                      </span>
                    </div>

                    <div className="space-y-2 text-sm mb-4">
                      <div className="flex items-center gap-2 text-primary-600">
                        <MapPin className="w-4 h-4 flex-shrink-0" />
                        <span>{influencer.city}, {influencer.country}</span>
                      </div>

                      <div className="flex items-center gap-2 text-primary-600">
                        <DollarSign className="w-4 h-4 flex-shrink-0" />
                        <span className="font-semibold text-xs">{influencer.partnershipCost}</span>
                      </div>

                      <div className="text-primary-600">
                        <TrendingUp className="w-4 h-4 inline mr-1" />
                        <span className="text-xs font-semibold">{influencer.reach}</span>
                      </div>
                    </div>

                    <div className="mb-4">
                      <div className="text-xs font-medium text-primary-700 mb-2">Social Media:</div>
                      <div className="flex flex-wrap gap-2 text-xs">
                        {Object.entries(influencer.socialMedia || {}).slice(0, 3).map(([platform, followers]) => (
                          <span key={platform} className="px-2 py-1 bg-blue-100 text-blue-700 rounded capitalize">
                            {platform}: {followers}
                          </span>
                        ))}
                      </div>
                    </div>

                    {influencer.description && (
                      <div className="mb-4">
                        <p className="text-xs text-primary-600 line-clamp-2">
                          {influencer.description}
                        </p>
                      </div>
                    )}

                    <div className="pt-4 border-t border-primary-100">
                      <span className={`text-xs font-medium ${
                        influencer.sponsorshipStatus === 'Available' ? 'text-green-600' : 'text-orange-600'
                      }`}>
                        {influencer.sponsorshipStatus}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </>
          )}
        </>
      )}
    </DashboardLayout>
  )
}

export default EventsSponsorship
