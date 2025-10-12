import { useState, useEffect } from 'react'
import { toast } from 'react-hot-toast'
import DashboardLayout from '../components/DashboardLayout'
import { influencerOutreachAPI } from '../services/api'
import { Users, Mail, Instagram, Youtube, TrendingUp, ExternalLink } from 'lucide-react'
import { useCampaign } from '../contexts/CampaignContext'
import CampaignAutoFill from '../components/CampaignAutoFill'

const InfluencerOutreach = () => {
  const [brandName, setBrandName] = useState('')
  const [campaignDetails, setCampaignDetails] = useState('')
  const [niche, setNiche] = useState('')
  const [loading, setLoading] = useState(false)
  const [influencers, setInfluencers] = useState([])

  const { getAutoFillData, isAutoFillEnabled, activeCampaign } = useCampaign()

  useEffect(() => {
    if (isAutoFillEnabled && activeCampaign) {
      const autoFillData = getAutoFillData()
      if (autoFillData) {
        setBrandName(autoFillData.campaign_name || '')
        setCampaignDetails(autoFillData.campaign_details || '')
        setNiche(autoFillData.industry || '')
      }
    }
  }, [isAutoFillEnabled, activeCampaign])

  const handleApplyAutoFill = (data) => {
    setBrandName(data.campaign_name || '')
    setCampaignDetails(data.campaign_details || '')
    setNiche(data.industry || '')
    toast.success('Campaign data applied!')
  }

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!brandName.trim() || !campaignDetails.trim()) {
      toast.error('Please fill in all required fields')
      return
    }

    setLoading(true)
    try {
      const response = await influencerOutreachAPI.generateList({
        brand_name: brandName,
        campaign_details: campaignDetails,
        niche: niche
      })
      setInfluencers(response.data.influencers || [])
      toast.success('Influencer recommendations generated!')
    } catch (error) {
      console.error('Influencer outreach error:', error)
      toast.error(error.response?.data?.detail || 'Failed to generate recommendations')
    } finally {
      setLoading(false)
    }
  }

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-3xl font-light tracking-tight text-gray-900 mb-3">
            Influencer Outreach
          </h1>
          <p className="text-gray-500 text-sm font-light">
            Find and connect with the perfect influencers for your campaign
          </p>
        </div>

        <CampaignAutoFill onApplyAutoFill={handleApplyAutoFill} />

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Form */}
          <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
            <form onSubmit={handleGenerate} className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Brand Name
                </label>
                <input
                  type="text"
                  value={brandName}
                  onChange={(e) => setBrandName(e.target.value)}
                  placeholder="Enter your brand name..."
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Campaign Details
                </label>
                <textarea
                  value={campaignDetails}
                  onChange={(e) => setCampaignDetails(e.target.value)}
                  placeholder="Describe your campaign goals and requirements..."
                  rows={5}
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent resize-none text-sm"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Niche/Industry (Optional)
                </label>
                <input
                  type="text"
                  value={niche}
                  onChange={(e) => setNiche(e.target.value)}
                  placeholder="e.g., Fashion, Tech, Fitness..."
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                />
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full px-6 py-4 bg-gray-900 text-white rounded-xl hover:bg-gray-800 disabled:bg-gray-300 disabled:cursor-not-allowed transition-all text-sm font-medium tracking-wide"
              >
                {loading ? 'Finding Influencers...' : 'Find Influencers'}
              </button>
            </form>
          </div>

          {/* Results */}
          <div className="space-y-6">
            {loading && (
              <div className="bg-white rounded-2xl border border-gray-200 p-12 shadow-sm">
                <div className="flex flex-col items-center justify-center">
                  <Users className="w-12 h-12 text-gray-900 animate-pulse mb-4" />
                  <p className="text-sm text-gray-600">Searching for influencers...</p>
                </div>
              </div>
            )}

            {influencers.length > 0 && !loading && (
              <div className="space-y-4">
                {influencers.map((influencer, index) => (
                  <div key={index} className="bg-white rounded-2xl border border-gray-200 p-6 shadow-sm hover:shadow-md transition-shadow">
                    <div className="flex items-start gap-4">
                      <div className="w-12 h-12 rounded-full bg-gradient-to-br from-purple-400 to-pink-400 flex items-center justify-center flex-shrink-0">
                        <Users className="w-6 h-6 text-white" />
                      </div>
                      <div className="flex-1 min-w-0">
                        <h3 className="text-base font-semibold text-gray-900 mb-1">
                          {influencer.name}
                        </h3>
                        <p className="text-sm text-gray-600 mb-3">{influencer.niche}</p>
                        
                        <div className="flex flex-wrap items-center gap-3 mb-3">
                          {influencer.followers && (
                            <div className="flex items-center gap-1.5 text-xs text-gray-600">
                              <TrendingUp className="w-3.5 h-3.5" />
                              {influencer.followers}
                            </div>
                          )}
                          {influencer.platform && (
                            <div className="flex items-center gap-1.5 text-xs text-gray-600">
                              {influencer.platform.toLowerCase().includes('instagram') && (
                                <Instagram className="w-3.5 h-3.5" />
                              )}
                              {influencer.platform.toLowerCase().includes('youtube') && (
                                <Youtube className="w-3.5 h-3.5" />
                              )}
                              {influencer.platform}
                            </div>
                          )}
                        </div>

                        {influencer.why_suitable && (
                          <p className="text-sm text-gray-600 mb-3 leading-relaxed">
                            {influencer.why_suitable}
                          </p>
                        )}

                        {influencer.outreach_message && (
                          <div className="bg-gray-50 rounded-lg p-4 mb-3">
                            <div className="flex items-center gap-2 mb-2">
                              <Mail className="w-4 h-4 text-gray-600" />
                              <p className="text-xs font-medium text-gray-700">Suggested Outreach</p>
                            </div>
                            <p className="text-sm text-gray-600 leading-relaxed">
                              {influencer.outreach_message}
                            </p>
                          </div>
                        )}

                        {influencer.contact && (
                          <div className="flex items-center gap-2">
                            <a
                              href={influencer.contact}
                              target="_blank"
                              rel="noopener noreferrer"
                              className="inline-flex items-center gap-1.5 px-4 py-2 bg-gray-900 text-white rounded-lg hover:bg-gray-800 transition-colors text-sm font-medium"
                            >
                              Contact
                              <ExternalLink className="w-3.5 h-3.5" />
                            </a>
                          </div>
                        )}
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}

            {!loading && influencers.length === 0 && (
              <div className="bg-white rounded-2xl border border-gray-200 p-12 shadow-sm">
                <div className="text-center">
                  <Users className="w-12 h-12 text-gray-300 mx-auto mb-3" />
                  <p className="text-sm text-gray-500">
                    Fill in the form to find influencers
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default InfluencerOutreach
