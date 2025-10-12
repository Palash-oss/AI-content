import { useState } from 'react'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'
import { auth } from '../config/firebase'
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
  Download,
  CheckCircle2,
  Twitter,
  Youtube,
  Instagram,
  Music,
  Linkedin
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
    { id: 'twitter', name: 'Twitter', icon: Twitter },
    { id: 'youtube', name: 'YouTube', icon: Youtube },
    { id: 'instagram', name: 'Instagram', icon: Instagram },
    { id: 'tiktok', name: 'TikTok', icon: Music },
    { id: 'linkedin', name: 'LinkedIn', icon: Linkedin }
  ]

  const loadTemplates = async () => {
    try {
      const token = await auth.currentUser?.getIdToken()
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/influencers/outreach-templates`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      })
      
      if (response.ok) {
        const data = await response.json()
        setTemplates(data.data.templates)
      }
    } catch (error) {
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
      const token = await auth.currentUser?.getIdToken()
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/influencers/search-influencers`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        },
        body: JSON.stringify({
          query: searchQuery,
          platforms,
          ...filters
        })
      })
      
      if (response.ok) {
        const data = await response.json()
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
      const token = await auth.currentUser?.getIdToken()
      const response = await fetch(`${import.meta.env.VITE_API_URL}/api/influencers/generate-outreach`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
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

  const InfluencerCard = ({ influencer, isSelected, onSelect }) => {
    const PlatformIcon = platformOptions.find(p => p.id === influencer.platform)?.icon || Users
    
    return (
      <motion.div
        whileHover={{ y: -2 }}
        transition={{ duration: 0.2 }}
        className={`card-hover cursor-pointer ${
          isSelected ? 'ring-2 ring-primary-900' : ''
        }`}
        onClick={() => onSelect(influencer.id)}
      >
        <div className="flex items-start gap-4">
          <div className="relative flex-shrink-0">
            <img
              src={influencer.profile_image_url || `https://ui-avatars.com/api/?name=${influencer.display_name}&background=1a1a2e&color=ffffff`}
              alt={influencer.display_name}
              className="w-14 h-14 rounded-full"
            />
            {influencer.verified && (
              <div className="absolute -top-1 -right-1 bg-primary-900 rounded-full p-1">
                <CheckCircle2 className="w-3 h-3 text-white" />
              </div>
            )}
          </div>
          
          <div className="flex-1 min-w-0">
            <div className="flex items-center gap-2 mb-1">
              <h3 className="font-semibold text-primary-900 truncate">{influencer.display_name}</h3>
              <span className="text-sm text-primary-600">@{influencer.username}</span>
            </div>
            
            <div className="flex items-center gap-2 mb-3">
              <PlatformIcon className="w-3.5 h-3.5 text-primary-600" />
              <span className="text-xs text-primary-600 capitalize">{influencer.platform}</span>
            </div>
            
            {influencer.bio && (
              <p className="text-sm text-primary-600 mb-4 line-clamp-2 leading-relaxed">{influencer.bio}</p>
            )}
            
            <div className="grid grid-cols-2 gap-x-6 gap-y-2 text-sm">
              <div className="flex justify-between">
                <span className="text-primary-600">Followers</span>
                <span className="font-medium text-primary-900">
                  {influencer.followers_count?.toLocaleString()}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-primary-600">Engagement</span>
                <span className="font-medium text-primary-900">{influencer.engagement_rate}%</span>
              </div>
              {influencer.niche && influencer.niche.length > 0 && (
                <div className="flex justify-between col-span-2">
                  <span className="text-primary-600">Niche</span>
                  <span className="font-medium text-primary-900">{influencer.niche.join(', ')}</span>
                </div>
              )}
            </div>
            
            {influencer.location && (
              <div className="flex items-center gap-2 mt-3 text-sm text-primary-600">
                <MapPin className="w-3.5 h-3.5" />
                <span>{influencer.location}</span>
              </div>
            )}
          </div>
          
          {influencer.website && (
            <a
              href={influencer.website}
              target="_blank"
              rel="noopener noreferrer"
              className="text-primary-600 hover:text-primary-900 transition-colors"
              onClick={(e) => e.stopPropagation()}
            >
              <ExternalLink className="w-4 h-4" />
            </a>
          )}
        </div>
      </motion.div>
    )
  }

  const OutreachMessageCard = ({ message, index }) => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.05 }}
      className="card"
    >
      <div className="flex items-center justify-between mb-6">
        <h3 className="font-semibold text-primary-900">Message {index + 1}</h3>
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <Star className="w-4 h-4 text-primary-900" />
            <span className="text-sm font-medium text-primary-900">{message.personalization_score}/10</span>
          </div>
          <span className="px-3 py-1 bg-primary-100 text-primary-900 text-xs rounded-md capitalize">
            {message.template_used?.replace('_', ' ')}
          </span>
        </div>
      </div>
      
      <div className="space-y-6">
        <div>
          <label className="block text-sm font-medium text-primary-900 mb-2">Subject</label>
          <p className="text-primary-600 font-medium">{message.subject}</p>
        </div>
        
        <div>
          <label className="block text-sm font-medium text-primary-900 mb-2">Message</label>
          <p className="text-primary-600 whitespace-pre-wrap leading-relaxed">
            {message.message}
          </p>
        </div>
        
        {message.optimal_hashtags && message.optimal_hashtags.length > 0 && (
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">Suggested Hashtags</label>
            <div className="flex flex-wrap gap-2">
              {message.optimal_hashtags.map((hashtag, i) => (
                <span key={i} className="px-3 py-1 bg-primary-100 text-primary-900 text-sm rounded-md">
                  {hashtag}
                </span>
              ))}
            </div>
          </div>
        )}
        
        {message.platform_specific_notes && message.platform_specific_notes.length > 0 && (
          <div>
            <label className="block text-sm font-medium text-primary-900 mb-2">Platform Notes</label>
            <ul className="space-y-2">
              {message.platform_specific_notes.map((note, i) => (
                <li key={i} className="flex items-start gap-3 text-primary-600">
                  <span className="text-primary-900 font-medium">•</span>
                  <span>{note}</span>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
      
      <div className="flex gap-3 mt-8">
        <button className="btn-primary flex items-center gap-2">
          <Send className="w-4 h-4" />
          <span>Send</span>
        </button>
        <button className="btn-secondary flex items-center gap-2">
          <Eye className="w-4 h-4" />
          <span>Preview</span>
        </button>
      </div>
    </motion.div>
  )

  const tabs = [
    { id: 'search', name: 'Search', icon: Search },
    { id: 'results', name: 'Results', icon: Users, count: influencers.length },
    { id: 'campaign', name: 'Campaign', icon: MessageSquare },
    { id: 'outreach', name: 'Outreach', icon: Mail, count: outreachMessages.length }
  ]

  return (
    <DashboardLayout>
      <div className="mb-12">
        <h1 className="text-3xl font-semibold tracking-tight mb-2 text-primary-900">
          Influencer Outreach
        </h1>
        <p className="text-primary-600">Find influencers and create personalized outreach campaigns</p>
      </div>

      {/* Navigation Tabs */}
      <div className="mb-12 border-b border-gray-200">
        <nav className="flex gap-8" aria-label="Tabs">
          {tabs.map((tab) => {
            const Icon = tab.icon
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`${
                  activeTab === tab.id
                    ? 'border-primary-900 text-primary-900'
                    : 'border-transparent text-primary-600 hover:text-primary-900 hover:border-gray-300'
                } whitespace-nowrap pb-4 border-b-2 font-medium text-sm flex items-center gap-2 transition-colors`}
              >
                <Icon className="w-4 h-4" />
                <span>{tab.name}</span>
                {tab.count > 0 && (
                  <span className="bg-primary-100 text-primary-900 text-xs px-2 py-0.5 rounded-full font-semibold">
                    {tab.count}
                  </span>
                )}
              </button>
            )
          })}
        </nav>
      </div>

      {/* Search Tab */}
      {activeTab === 'search' && (
        <div className="card max-w-4xl">
          <h2 className="text-xl font-semibold text-primary-900 mb-8">Find Influencers</h2>
          
          <div className="space-y-8">
            <div>
              <label className="block text-sm font-medium text-primary-900 mb-3">
                Search Query
              </label>
              <input
                type="text"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                placeholder="e.g., technology, marketing, fitness"
                className="input-field"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-primary-900 mb-3">
                Platforms
              </label>
              <div className="flex flex-wrap gap-3">
                {platformOptions.map((platform) => {
                  const Icon = platform.icon
                  const isSelected = platforms.includes(platform.id)
                  return (
                    <button
                      key={platform.id}
                      onClick={() => {
                        if (isSelected) {
                          setPlatforms(platforms.filter(p => p !== platform.id))
                        } else {
                          setPlatforms([...platforms, platform.id])
                        }
                      }}
                      className={`flex items-center gap-2 px-4 py-2.5 rounded-lg border transition-all ${
                        isSelected
                          ? 'bg-primary-900 border-primary-900 text-white'
                          : 'bg-white border-gray-200 text-primary-600 hover:border-primary-900'
                      }`}
                    >
                      <Icon className="w-4 h-4" />
                      <span className="text-sm font-medium">{platform.name}</span>
                    </button>
                  )
                })}
              </div>
            </div>
            
            <div className="pt-4 border-t border-gray-200">
              <div className="flex items-center gap-2 mb-4">
                <Filter className="w-4 h-4 text-primary-900" />
                <label className="text-sm font-medium text-primary-900">Filters</label>
              </div>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                  <label className="block text-sm text-primary-600 mb-2">
                    Min Followers
                  </label>
                  <input
                    type="number"
                    value={filters.min_followers}
                    onChange={(e) => setFilters({...filters, min_followers: parseInt(e.target.value)})}
                    className="input-field"
                  />
                </div>
                <div>
                  <label className="block text-sm text-primary-600 mb-2">
                    Max Followers
                  </label>
                  <input
                    type="number"
                    value={filters.max_followers}
                    onChange={(e) => setFilters({...filters, max_followers: parseInt(e.target.value)})}
                    className="input-field"
                  />
                </div>
                <div>
                  <label className="block text-sm text-primary-600 mb-2">
                    Min Engagement Rate (%)
                  </label>
                  <input
                    type="number"
                    step="0.1"
                    value={filters.min_engagement_rate}
                    onChange={(e) => setFilters({...filters, min_engagement_rate: parseFloat(e.target.value)})}
                    className="input-field"
                  />
                </div>
                <div className="flex items-center pt-6">
                  <label className="flex items-center gap-2 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={filters.verified_only}
                      onChange={(e) => setFilters({...filters, verified_only: e.target.checked})}
                      className="w-4 h-4 text-primary-900 border-gray-300 rounded focus:ring-primary-900"
                    />
                    <span className="text-sm font-medium text-primary-900">Verified accounts only</span>
                  </label>
                </div>
              </div>
            </div>
            
            <button
              onClick={searchInfluencers}
              disabled={loading || !searchQuery.trim()}
              className="btn-primary w-full flex items-center justify-center gap-2"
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
      )}

      {/* Results Tab */}
      {activeTab === 'results' && (
        <div>
          <div className="flex justify-between items-center mb-8">
            <h2 className="text-2xl font-semibold text-primary-900">
              Search Results
              {influencers.length > 0 && (
                <span className="text-primary-600 font-normal ml-2">({influencers.length})</span>
              )}
            </h2>
            {selectedInfluencers.length > 0 && (
              <button
                onClick={() => setActiveTab('campaign')}
                className="btn-primary flex items-center gap-2"
              >
                <MessageSquare className="w-4 h-4" />
                <span>Create Campaign ({selectedInfluencers.length})</span>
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
        <div>
          <h2 className="text-2xl font-semibold text-primary-900 mb-8">Campaign Setup</h2>
          
          <div className="card max-w-4xl">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Brand Name <span className="text-red-500">*</span>
                </label>
                <input
                  type="text"
                  value={campaignData.brand_name}
                  onChange={(e) => setCampaignData({...campaignData, brand_name: e.target.value})}
                  className="input-field"
                />
              </div>
              
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Product/Service <span className="text-red-500">*</span>
                </label>
                <input
                  type="text"
                  value={campaignData.product_service}
                  onChange={(e) => setCampaignData({...campaignData, product_service: e.target.value})}
                  className="input-field"
                />
              </div>
              
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Campaign Goal
                </label>
                <select
                  value={campaignData.campaign_goal}
                  onChange={(e) => setCampaignData({...campaignData, campaign_goal: e.target.value})}
                  className="input-field"
                >
                  <option value="brand_awareness">Brand Awareness</option>
                  <option value="lead_generation">Lead Generation</option>
                  <option value="product_launch">Product Launch</option>
                  <option value="engagement">Engagement</option>
                </select>
              </div>
              
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Campaign Type
                </label>
                <select
                  value={campaignData.campaign_type}
                  onChange={(e) => setCampaignData({...campaignData, campaign_type: e.target.value})}
                  className="input-field"
                >
                  <option value="collaboration">Collaboration</option>
                  <option value="sponsorship">Sponsorship</option>
                  <option value="product_review">Product Review</option>
                  <option value="partnership">Long-term Partnership</option>
                </select>
              </div>
              
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Budget Range
                </label>
                <input
                  type="text"
                  value={campaignData.budget_range}
                  onChange={(e) => setCampaignData({...campaignData, budget_range: e.target.value})}
                  placeholder="e.g., $1000-5000"
                  className="input-field"
                />
              </div>
              
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Timeline
                </label>
                <input
                  type="text"
                  value={campaignData.timeline}
                  onChange={(e) => setCampaignData({...campaignData, timeline: e.target.value})}
                  placeholder="e.g., 2 weeks, 1 month"
                  className="input-field"
                />
              </div>
            </div>
            
            <div className="mt-8 pt-6 border-t border-gray-200 flex justify-end">
              <button
                onClick={generateOutreach}
                disabled={loading || selectedInfluencers.length === 0 || !campaignData.brand_name || !campaignData.product_service}
                className="btn-primary flex items-center gap-2"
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
        <div>
          <div className="flex justify-between items-center mb-8">
            <h2 className="text-2xl font-semibold text-primary-900">
              Outreach Messages
              {outreachMessages.length > 0 && (
                <span className="text-primary-600 font-normal ml-2">({outreachMessages.length})</span>
              )}
            </h2>
            <button className="btn-secondary flex items-center gap-2">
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
    </DashboardLayout>
  )
}

export default InfluencerOutreach
