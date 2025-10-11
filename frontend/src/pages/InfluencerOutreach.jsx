import { useState } from 'react'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'
import DashboardLayout from '../components/DashboardLayout'
import { 
  Users, 
  Search, 
  Mail, 
  Star, 
  TrendingUp,
  MapPin,
  ExternalLink,
  Loader2,
  Filter,
  Send,
  MessageSquare,
  Eye,
  Download
} from 'lucide-react'

const InfluencerOutreach = () => {
  const [activeTab, setActiveTab] = useState('search')
  const [loading, setLoading] = useState(false)
  const [searchQuery, setSearchQuery] = useState('')
  const [platforms, setPlatforms] = useState(['twitter', 'youtube'])
  const [filters, setFilters] = useState({
    min_followers: 1000,
    max_followers: 1000000,
    min_engagement_rate: 1.0,
    max_engagement_rate: 20.0,
    verified_only: false,
    location: ''
  })
  
  const [influencers, setInfluencers] = useState([])
  const [selectedInfluencers, setSelectedInfluencers] = useState([])
  const [campaignData, setCampaignData] = useState({
    brand_name: '',
    product_service: '',
    campaign_goal: 'brand_awareness',
    campaign_type: 'collaboration',
    budget_range: '',
    timeline: '',
    compensation_type: 'negotiable'
  })
  const [outreachMessages, setOutreachMessages] = useState([])
  const [templates, setTemplates] = useState([])

  const platformOptions = [
    { id: 'twitter', name: 'Twitter', icon: '🐦' },
    { id: 'youtube', name: 'YouTube', icon: '📺' },
    { id: 'instagram', name: 'Instagram', icon: '📸' },
    { id: 'tiktok', name: 'TikTok', icon: '🎵' },
    { id: 'linkedin', name: 'LinkedIn', icon: '💼' }
  ]

  // Removed automatic template loading - loads when needed

  const loadTemplates = async () => {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/influencers/outreach-templates`, {
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        }
      })
      
      if (response.ok) {
        const data = await response.json()
        setTemplates(data.data.templates)
      }
    } catch (error) {
      // Silently fail - templates are optional
      console.log('Templates not loaded, using defaults')
    }
  }

  const searchInfluencers = async () => {
    if (!searchQuery.trim()) {
      toast.error('Please enter a search query')
      return
    }

    setLoading(true)
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/influencers/search-influencers`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({
          query: searchQuery,
          platforms,
          ...filters
        })
      })
      
      if (response.ok) {
        const data = await response.json()
        // Flatten results from all platforms
        const allInfluencers = []
        Object.values(data.data.results).forEach(platformInfluencers => {
          allInfluencers.push(...platformInfluencers)
        })
        setInfluencers(allInfluencers)
        toast.success(`Found ${allInfluencers.length} influencers`)
        setActiveTab('results')
      } else {
        toast.error('Failed to search influencers')
      }
    } catch (error) {
      console.error('Error searching influencers:', error)
      toast.error('Error searching influencers')
    } finally {
      setLoading(false)
    }
  }

  const generateOutreach = async () => {
    if (selectedInfluencers.length === 0) {
      toast.error('Please select at least one influencer')
      return
    }

    if (!campaignData.brand_name || !campaignData.product_service) {
      toast.error('Please fill in brand name and product/service')
      return
    }

    setLoading(true)
    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/influencers/generate-outreach`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('token')}`
        },
        body: JSON.stringify({
          influencer_ids: selectedInfluencers,
          campaign_context: campaignData
        })
      })
      
      if (response.ok) {
        const data = await response.json()
        setOutreachMessages(data.data.outreach_messages)
        toast.success(`Generated ${data.data.outreach_messages.length} personalized messages`)
        setActiveTab('outreach')
      } else {
        toast.error('Failed to generate outreach messages')
      }
    } catch (error) {
      console.error('Error generating outreach:', error)
      toast.error('Error generating outreach messages')
    } finally {
      setLoading(false)
    }
  }

  const InfluencerCard = ({ influencer, isSelected, onSelect }) => (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className={`bg-white rounded-xl p-6 shadow-lg border-2 cursor-pointer transition-all ${
        isSelected ? 'border-primary-500 bg-primary-50' : 'border-gray-200 hover:border-gray-300'
      }`}
      onClick={() => onSelect(influencer.id)}
    >
      <div className="flex items-start space-x-4">
        <div className="relative">
          <img
            src={influencer.profile_image_url || `https://ui-avatars.com/api/?name=${influencer.display_name}&background=6366f1&color=ffffff`}
            alt={influencer.display_name}
            className="w-16 h-16 rounded-full"
          />
          {influencer.verified && (
            <div className="absolute -top-1 -right-1 bg-blue-500 rounded-full p-1">
              <Star className="w-3 h-3 text-white fill-current" />
            </div>
          )}
        </div>
        
        <div className="flex-1 min-w-0">
          <div className="flex items-center space-x-2 mb-1">
            <h3 className="font-semibold text-gray-900 truncate">{influencer.display_name}</h3>
            <span className="text-sm text-gray-500">@{influencer.username}</span>
            <span className="capitalize px-2 py-1 bg-gray-100 text-xs rounded">
              {influencer.platform}
            </span>
          </div>
          
          <p className="text-sm text-gray-600 mb-3 line-clamp-2">{influencer.bio}</p>
          
          <div className="grid grid-cols-2 gap-4 text-sm">
            <div>
              <span className="text-gray-500">Followers:</span>
              <span className="font-medium ml-1">
                {influencer.followers_count?.toLocaleString()}
              </span>
            </div>
            <div>
              <span className="text-gray-500">Engagement:</span>
              <span className="font-medium ml-1">{influencer.engagement_rate}%</span>
            </div>
            <div>
              <span className="text-gray-500">Niche:</span>
              <span className="font-medium ml-1">{influencer.niche?.join(', ')}</span>
            </div>
            <div>
              <span className="text-gray-500">Collaboration Rate:</span>
              <span className="font-medium ml-1">
                {Math.round(influencer.collaboration_rate * 100)}%
              </span>
            </div>
          </div>
          
          {influencer.location && (
            <div className="flex items-center mt-2 text-sm text-gray-600">
              <MapPin className="w-4 h-4 mr-1" />
              {influencer.location}
            </div>
          )}
        </div>
        
        {influencer.website && (
          <a
            href={influencer.website}
            target="_blank"
            rel="noopener noreferrer"
            className="text-gray-400 hover:text-gray-600"
            onClick={(e) => e.stopPropagation()}
          >
            <ExternalLink className="w-4 h-4" />
          </a>
        )}
      </div>
    </motion.div>
  )

  const OutreachMessageCard = ({ message, index }) => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.1 }}
      className="bg-white rounded-xl p-6 shadow-lg border border-gray-200"
    >
      <div className="flex items-center justify-between mb-4">
        <h3 className="font-semibold text-gray-900">Message #{index + 1}</h3>
        <div className="flex items-center space-x-2">
          <div className="flex items-center text-green-600">
            <Star className="w-4 h-4 mr-1" />
            <span className="text-sm">{message.personalization_score}/10</span>
          </div>
          <span className="px-2 py-1 bg-gray-100 text-xs rounded capitalize">
            {message.template_used?.replace('_', ' ')}
          </span>
        </div>
      </div>
      
      <div className="space-y-4">
        <div>
          <label className="text-sm font-medium text-gray-700">Subject</label>
          <p className="text-gray-900 font-medium">{message.subject}</p>
        </div>
        
        <div>
          <label className="text-sm font-medium text-gray-700">Message</label>
          <p className="text-gray-800 whitespace-pre-wrap text-sm leading-relaxed">
            {message.message}
          </p>
        </div>
        
        {message.optimal_hashtags && message.optimal_hashtags.length > 0 && (
          <div>
            <label className="text-sm font-medium text-gray-700">Suggested Hashtags</label>
            <div className="flex flex-wrap gap-1 mt-1">
              {message.optimal_hashtags.map((hashtag, i) => (
                <span key={i} className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded">
                  {hashtag}
                </span>
              ))}
            </div>
          </div>
        )}
        
        {message.platform_specific_notes && message.platform_specific_notes.length > 0 && (
          <div>
            <label className="text-sm font-medium text-gray-700">Platform Notes</label>
            <ul className="text-sm text-gray-600 mt-1">
              {message.platform_specific_notes.map((note, i) => (
                <li key={i} className="flex items-start">
                  <span className="mr-2">•</span>
                  {note}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
      
      <div className="flex space-x-3 mt-6">
        <button className="flex items-center space-x-2 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700">
          <Send className="w-4 h-4" />
          <span>Send</span>
        </button>
        <button className="flex items-center space-x-2 px-4 py-2 border border-gray-300 text-gray-700 rounded-lg hover:bg-gray-50">
          <Eye className="w-4 h-4" />
          <span>Preview</span>
        </button>
      </div>
    </motion.div>
  )

  const tabs = [
    { id: 'search', name: 'Search', icon: Search },
    { id: 'results', name: 'Results', icon: Users },
    { id: 'campaign', name: 'Campaign', icon: MessageSquare },
    { id: 'outreach', name: 'Outreach', icon: Mail }
  ]

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Influencer Outreach</h1>
          <p className="text-gray-600">
            Find influencers and create personalized outreach campaigns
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
                  {tab.id === 'results' && influencers.length > 0 && (
                    <span className="bg-primary-100 text-primary-600 text-xs px-2 py-1 rounded-full">
                      {influencers.length}
                    </span>
                  )}
                  {tab.id === 'outreach' && outreachMessages.length > 0 && (
                    <span className="bg-green-100 text-green-600 text-xs px-2 py-1 rounded-full">
                      {outreachMessages.length}
                    </span>
                  )}
                </button>
              )
            })}
          </nav>
        </div>

        {/* Search Tab */}
        {activeTab === 'search' && (
          <div className="space-y-6">
            <div className="bg-white rounded-xl p-6 shadow-lg">
              <h2 className="text-xl font-bold text-gray-900 mb-6">Find Influencers</h2>
              
              {/* Search Query */}
              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Search Query
                  </label>
                  <input
                    type="text"
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                    placeholder="e.g., technology, marketing, fitness"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  />
                </div>
                
                {/* Platforms */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Platforms
                  </label>
                  <div className="flex flex-wrap gap-3">
                    {platformOptions.map((platform) => (
                      <label key={platform.id} className="flex items-center">
                        <input
                          type="checkbox"
                          checked={platforms.includes(platform.id)}
                          onChange={(e) => {
                            if (e.target.checked) {
                              setPlatforms([...platforms, platform.id])
                            } else {
                              setPlatforms(platforms.filter(p => p !== platform.id))
                            }
                          }}
                          className="mr-2"
                        />
                        <span>{platform.icon} {platform.name}</span>
                      </label>
                    ))}
                  </div>
                </div>
                
                {/* Filters */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Min Followers
                    </label>
                    <input
                      type="number"
                      value={filters.min_followers}
                      onChange={(e) => setFilters({...filters, min_followers: parseInt(e.target.value)})}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Max Followers
                    </label>
                    <input
                      type="number"
                      value={filters.max_followers}
                      onChange={(e) => setFilters({...filters, max_followers: parseInt(e.target.value)})}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                    />
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-2">
                      Min Engagement Rate (%)
                    </label>
                    <input
                      type="number"
                      step="0.1"
                      value={filters.min_engagement_rate}
                      onChange={(e) => setFilters({...filters, min_engagement_rate: parseFloat(e.target.value)})}
                      className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                    />
                  </div>
                  <div className="flex items-center">
                    <label className="flex items-center">
                      <input
                        type="checkbox"
                        checked={filters.verified_only}
                        onChange={(e) => setFilters({...filters, verified_only: e.target.checked})}
                        className="mr-2"
                      />
                      <span className="text-sm font-medium text-gray-700">Verified accounts only</span>
                    </label>
                  </div>
                </div>
                
                <button
                  onClick={searchInfluencers}
                  disabled={loading || !searchQuery.trim()}
                  className="w-full px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center justify-center space-x-2"
                >
                  {loading ? (
                    <Loader2 className="w-5 h-5 animate-spin" />
                  ) : (
                    <Search className="w-5 h-5" />
                  )}
                  <span>Search Influencers</span>
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Results Tab */}
        {activeTab === 'results' && (
          <div className="space-y-6">
            <div className="flex justify-between items-center">
              <h2 className="text-2xl font-bold text-gray-900">
                Search Results ({influencers.length})
              </h2>
              {selectedInfluencers.length > 0 && (
                <button
                  onClick={() => setActiveTab('campaign')}
                  className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
                >
                  Create Campaign ({selectedInfluencers.length} selected)
                </button>
              )}
            </div>
            
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {influencers.map((influencer) => (
                <InfluencerCard
                  key={influencer.id}
                  influencer={influencer}
                  isSelected={selectedInfluencers.includes(influencer.id)}
                  onSelect={(id) => {
                    if (selectedInfluencers.includes(id)) {
                      setSelectedInfluencers(selectedInfluencers.filter(i => i !== id))
                    } else {
                      setSelectedInfluencers([...selectedInfluencers, id])
                    }
                  }}
                />
              ))}
            </div>
          </div>
        )}

        {/* Campaign Tab */}
        {activeTab === 'campaign' && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold text-gray-900">Campaign Setup</h2>
            
            <div className="bg-white rounded-xl p-6 shadow-lg">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Brand Name *
                  </label>
                  <input
                    type="text"
                    value={campaignData.brand_name}
                    onChange={(e) => setCampaignData({...campaignData, brand_name: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  />
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Product/Service *
                  </label>
                  <input
                    type="text"
                    value={campaignData.product_service}
                    onChange={(e) => setCampaignData({...campaignData, product_service: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  />
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Campaign Goal
                  </label>
                  <select
                    value={campaignData.campaign_goal}
                    onChange={(e) => setCampaignData({...campaignData, campaign_goal: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  >
                    <option value="brand_awareness">Brand Awareness</option>
                    <option value="lead_generation">Lead Generation</option>
                    <option value="product_launch">Product Launch</option>
                    <option value="engagement">Engagement</option>
                  </select>
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Campaign Type
                  </label>
                  <select
                    value={campaignData.campaign_type}
                    onChange={(e) => setCampaignData({...campaignData, campaign_type: e.target.value})}
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  >
                    <option value="collaboration">Collaboration</option>
                    <option value="sponsorship">Sponsorship</option>
                    <option value="product_review">Product Review</option>
                    <option value="partnership">Long-term Partnership</option>
                  </select>
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Budget Range
                  </label>
                  <input
                    type="text"
                    value={campaignData.budget_range}
                    onChange={(e) => setCampaignData({...campaignData, budget_range: e.target.value})}
                    placeholder="e.g., $1000-5000"
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  />
                </div>
                
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Timeline
                  </label>
                  <input
                    type="text"
                    value={campaignData.timeline}
                    onChange={(e) => setCampaignData({...campaignData, timeline: e.target.value})}
                    placeholder="e.g., 2 weeks, 1 month"
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
                  />
                </div>
              </div>
              
              <div className="mt-6 flex justify-end">
                <button
                  onClick={generateOutreach}
                  disabled={loading || selectedInfluencers.length === 0 || !campaignData.brand_name || !campaignData.product_service}
                  className="px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50 flex items-center space-x-2"
                >
                  {loading ? (
                    <Loader2 className="w-5 h-5 animate-spin" />
                  ) : (
                    <Mail className="w-5 h-5" />
                  )}
                  <span>Generate Outreach Messages</span>
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Outreach Tab */}
        {activeTab === 'outreach' && (
          <div className="space-y-6">
            <div className="flex justify-between items-center">
              <h2 className="text-2xl font-bold text-gray-900">
                Outreach Messages ({outreachMessages.length})
              </h2>
              <button className="flex items-center space-x-2 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700">
                <Download className="w-4 h-4" />
                <span>Export All</span>
              </button>
            </div>
            
            <div className="space-y-6">
              {outreachMessages.map((message, index) => (
                <OutreachMessageCard key={index} message={message} index={index} />
              ))}
            </div>
          </div>
        )}
      </div>
    </DashboardLayout>
  )
}

export default InfluencerOutreach
