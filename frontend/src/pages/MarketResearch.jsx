import { useState } from 'react'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'
import { auth } from '../config/firebase'
import DashboardLayout from '../components/DashboardLayout'
import { 
  TrendingUp, 
  Search, 
  BarChart3, 
  Eye, 
  ExternalLink,
  Loader2,
  RefreshCw,
  Globe,
  Download,
  Users,
  Target,
  ArrowUpRight
} from 'lucide-react'

const MarketResearch = () => {
  const [activeTab, setActiveTab] = useState('dashboard')
  const [loading, setLoading] = useState(false)
  const [dashboardData, setDashboardData] = useState({
    summary: {
      trending_topics_count: 0,
      keywords_analyzed: 0,
      total_mentions: 0,
      average_sentiment: 0
    },
    sentiment_overview: {
      positive: 0,
      neutral: 0,
      negative: 0
    },
    top_trends: []
  })
  const [trendingTopics, setTrendingTopics] = useState([])
  const [searchQuery, setSearchQuery] = useState('')
  const [searchResults, setSearchResults] = useState(null)

  // Removed automatic loading - data loads when user interacts

  const loadDashboardData = async () => {
    setLoading(true)
    try {
      const token = await auth.currentUser?.getIdToken()
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/market-research/dashboard`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })
      
      if (response.ok) {
        const data = await response.json()
        setDashboardData({
          ...data.data,
          top_trends: data.data.top_trends || []
        })
      }
      // Don't show error toast on initial load, just silently fail
    } catch (error) {
      console.log('Dashboard data not available yet')
      // Keep default initialization
    } finally {
      setLoading(false)
    }
  }

  const loadTrendingTopics = async () => {
    setLoading(true)
    try {
      const token = await auth.currentUser?.getIdToken()
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/market-research/trending-topics`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })
      
      if (response.ok) {
        const data = await response.json()
        setTrendingTopics(data.data)
        toast.success(`Loaded ${data.count} trending topics`)
      } else {
        toast.error('Failed to load trending topics')
      }
    } catch (error) {
      console.error('Error loading trending topics:', error)
      toast.error('Error loading trending topics')
    } finally {
      setLoading(false)
    }
  }

  const performWebScraping = async () => {
    if (!searchQuery.trim()) {
      toast.error('Please enter a search query')
      return
    }

    setLoading(true)
    try {
      const token = await auth.currentUser?.getIdToken()
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/market-research/web-scraping`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          search_query: searchQuery,
          num_results: 10
        })
      })
      
      if (response.ok) {
        const data = await response.json()
        setSearchResults(data.data)
        toast.success(`Scraped ${data.pages_scraped} pages`)
        setActiveTab('results')
      } else {
        toast.error('Failed to perform web scraping')
      }
    } catch (error) {
      console.error('Error performing web scraping:', error)
      toast.error('Error performing web scraping')
    } finally {
      setLoading(false)
    }
  }

  const StatCard = ({ icon: Icon, title, value, subtitle, trend }) => (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className="bg-white rounded-xl p-6 shadow-lg border border-gray-200"
    >
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-3">
          <div className="p-3 bg-primary-100 rounded-lg">
            <Icon className="w-6 h-6 text-primary-600" />
          </div>
          <div>
            <h3 className="font-medium text-gray-900">{title}</h3>
            <p className="text-sm text-gray-500">{subtitle}</p>
          </div>
        </div>
        {trend && (
          <div className="flex items-center text-green-600">
            <ArrowUpRight className="w-4 h-4" />
            <span className="text-sm font-medium">{trend}</span>
          </div>
        )}
      </div>
      <div className="text-3xl font-bold text-gray-900">{value}</div>
    </motion.div>
  )

  const TrendCard = ({ trend, index }) => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      className="bg-white rounded-lg p-4 shadow-md border border-gray-200"
    >
      <div className="flex items-center justify-between mb-2">
        <h4 className="font-medium text-gray-900">{trend.keyword}</h4>
        <div className="flex items-center text-green-600">
          <TrendingUp className="w-4 h-4 mr-1" />
          <span className="text-sm font-medium">{trend.interest_score}/100</span>
        </div>
      </div>
      <p className="text-sm text-gray-600 mb-3">
        {trend.category} • {trend.region}
      </p>
      {trend.related_queries && trend.related_queries.length > 0 && (
        <div className="space-y-1">
          <p className="text-xs font-medium text-gray-700">Related:</p>
          <div className="flex flex-wrap gap-1">
            {trend.related_queries.slice(0, 3).map((query, i) => (
              <span key={i} className="px-2 py-1 bg-gray-100 text-xs rounded">
                {query}
              </span>
            ))}
          </div>
        </div>
      )}
    </motion.div>
  )

  const tabs = [
    { id: 'dashboard', name: 'Dashboard', icon: BarChart3 },
    { id: 'trends', name: 'Trending Topics', icon: TrendingUp },
    { id: 'search', name: 'Web Research', icon: Search },
    { id: 'results', name: 'Results', icon: Eye }
  ]

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Market Research</h1>
          <p className="text-gray-600">
            Analyze market trends, research competitors, and discover opportunities
          </p>
        </div>

        {/* Navigation Tabs */}
        <div className="mb-8">
          <nav className="flex space-x-8" aria-label="Tabs">
            {tabs.map((tab) => {
              const Icon = tab.icon
              return (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`${
                    activeTab === tab.id
                      ? 'border-primary-500 text-primary-600'
                      : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                  } whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm flex items-center space-x-2`}
                >
                  <Icon className="w-4 h-4" />
                  <span>{tab.name}</span>
                </button>
              )
            })}
          </nav>
        </div>

        {/* Dashboard Tab */}
        {activeTab === 'dashboard' && (
          <div className="space-y-8">
            <div className="flex justify-between items-center">
              <h2 className="text-2xl font-bold text-gray-900">Market Overview</h2>
              <button
                onClick={loadDashboardData}
                disabled={loading}
                className="flex items-center space-x-2 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50"
              >
                <RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />
                <span>Refresh</span>
              </button>
            </div>

            {dashboardData && (
              <>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
                  <StatCard
                    icon={TrendingUp}
                    title="Trending Topics"
                    value={dashboardData.summary.trending_topics_count}
                    subtitle="Active trends"
                    trend="+12%"
                  />
                  <StatCard
                    icon={Search}
                    title="Keywords Analyzed"
                    value={dashboardData.summary.keywords_analyzed}
                    subtitle="This period"
                  />
                  <StatCard
                    icon={Users}
                    title="Total Mentions"
                    value={dashboardData.summary.total_mentions?.toLocaleString() || '0'}
                    subtitle="Social & news"
                  />
                  <StatCard
                    icon={Target}
                    title="Avg Sentiment"
                    value={`${(dashboardData.summary.average_sentiment * 100).toFixed(1)}%`}
                    subtitle="Market sentiment"
                  />
                </div>

                {/* Sentiment Overview */}
                <div className="bg-white rounded-xl p-6 shadow-lg">
                  <h3 className="text-xl font-bold text-gray-900 mb-4">Market Sentiment</h3>
                  <div className="grid grid-cols-3 gap-4">
                    <div className="text-center">
                      <div className="text-3xl font-bold text-green-600">
                        {dashboardData.sentiment_overview.positive}
                      </div>
                      <div className="text-sm text-gray-600">Positive</div>
                    </div>
                    <div className="text-center">
                      <div className="text-3xl font-bold text-gray-600">
                        {dashboardData.sentiment_overview.neutral}
                      </div>
                      <div className="text-sm text-gray-600">Neutral</div>
                    </div>
                    <div className="text-center">
                      <div className="text-3xl font-bold text-red-600">
                        {dashboardData.sentiment_overview.negative}
                      </div>
                      <div className="text-sm text-gray-600">Negative</div>
                    </div>
                  </div>
                </div>

                {/* Top Trends Preview */}
                <div className="bg-white rounded-xl p-6 shadow-lg">
                  <h3 className="text-xl font-bold text-gray-900 mb-4">Top Trends</h3>
                  <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                    {dashboardData.top_trends.slice(0, 6).map((trend, index) => (
                      <TrendCard key={index} trend={trend} index={index} />
                    ))}
                  </div>
                </div>
              </>
            )}
          </div>
        )}

        {/* Trending Topics Tab */}
        {activeTab === 'trends' && (
          <div className="space-y-6">
            <div className="flex justify-between items-center">
              <h2 className="text-2xl font-bold text-gray-900">Trending Topics</h2>
              <button
                onClick={loadTrendingTopics}
                disabled={loading}
                className="flex items-center space-x-2 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50"
              >
                {loading ? (
                  <Loader2 className="w-4 h-4 animate-spin" />
                ) : (
                  <TrendingUp className="w-4 h-4" />
                )}
                <span>Load Trends</span>
              </button>
            </div>

            {trendingTopics.length > 0 && (
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {trendingTopics.map((trend, index) => (
                  <TrendCard key={index} trend={trend} index={index} />
                ))}
              </div>
            )}
          </div>
        )}

        {/* Web Research Tab */}
        {activeTab === 'search' && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold text-gray-900">Web Research</h2>
            
            <div className="bg-white rounded-xl p-6 shadow-lg">
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Search Query
                  </label>
                  <div className="flex space-x-4">
                    <input
                      type="text"
                      value={searchQuery}
                      onChange={(e) => setSearchQuery(e.target.value)}
                      placeholder="e.g., AI marketing trends 2024"
                      className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                    />
                    <button
                      onClick={performWebScraping}
                      disabled={loading || !searchQuery.trim()}
                      className="px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center space-x-2"
                    >
                      {loading ? (
                        <Loader2 className="w-4 h-4 animate-spin" />
                      ) : (
                        <Search className="w-4 h-4" />
                      )}
                      <span>Research</span>
                    </button>
                  </div>
                </div>
                
                <div className="text-sm text-gray-600">
                  Enter a topic or keyword to research. We'll scrape relevant web content and analyze trends.
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Results Tab */}
        {activeTab === 'results' && searchResults && (
          <div className="space-y-6">
            <div className="flex justify-between items-center">
              <h2 className="text-2xl font-bold text-gray-900">Research Results</h2>
              <button className="flex items-center space-x-2 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700">
                <Download className="w-4 h-4" />
                <span>Export</span>
              </button>
            </div>

            {/* Trending Topics from Search */}
            {searchResults.trending_topics && (
              <div className="bg-white rounded-xl p-6 shadow-lg">
                <h3 className="text-xl font-bold text-gray-900 mb-4">Trending Topics</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {searchResults.trending_topics.trending_topics?.slice(0, 6).map((topic, index) => (
                    <div key={index} className="bg-gray-50 rounded-lg p-4">
                      <div className="flex justify-between items-center">
                        <span className="font-medium text-gray-900">{topic.word}</span>
                        <span className="text-sm text-gray-600">{topic.frequency}</span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Scraped Content */}
            <div className="bg-white rounded-xl p-6 shadow-lg">
              <h3 className="text-xl font-bold text-gray-900 mb-4">
                Scraped Content ({searchResults.scraped_content?.length || 0} pages)
              </h3>
              <div className="space-y-4">
                {searchResults.scraped_content?.slice(0, 5).map((content, index) => (
                  <div key={index} className="border border-gray-200 rounded-lg p-4">
                    <div className="flex items-start justify-between mb-2">
                      <h4 className="font-medium text-gray-900 flex-1">{content.title}</h4>
                      <a
                        href={content.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="text-primary-600 hover:text-primary-700 ml-4"
                      >
                        <Globe className="w-4 h-4" />
                      </a>
                    </div>
                    <p className="text-gray-600 text-sm mb-3">{content.content}</p>
                    {content.keywords && content.keywords.length > 0 && (
                      <div className="flex flex-wrap gap-1">
                        {content.keywords.slice(0, 5).map((keyword, i) => (
                          <span key={i} className="px-2 py-1 bg-primary-100 text-primary-700 text-xs rounded">
                            {keyword}
                          </span>
                        ))}
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </DashboardLayout>
  )
}

export default MarketResearch
