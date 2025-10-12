import { useState, useEffect } from 'react'
import { toast } from 'react-hot-toast'
import DashboardLayout from '../components/DashboardLayout'
import { templatesAPI } from '../services/api'
import { FileText, Sparkles } from 'lucide-react'
import { useCampaign } from '../contexts/CampaignContext'
import CampaignAutoFill from '../components/CampaignAutoFill'

const TemplateGenerator = () => {
  const [templateName, setTemplateName] = useState('')
  const [description, setDescription] = useState('')
  const [category, setCategory] = useState('social_media')
  const [loading, setLoading] = useState(false)

  const { getAutoFillData, isAutoFillEnabled, activeCampaign } = useCampaign()

  useEffect(() => {
    if (isAutoFillEnabled && activeCampaign) {
      const autoFillData = getAutoFillData()
      if (autoFillData) {
        setTemplateName(`${autoFillData.campaign_name} Template` || '')
        setDescription(autoFillData.overview || '')
      }
    }
  }, [isAutoFillEnabled, activeCampaign])

  const handleApplyAutoFill = (data) => {
    setTemplateName(`${data.campaign_name} Template` || '')
    setDescription(data.overview || '')
    toast.success('Campaign data applied!')
  }

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!templateName.trim() || !description.trim()) {
      toast.error('Please fill in all fields')
      return
    }

    setLoading(true)
    try {
      await templatesAPI.create({
        name: templateName,
        description: description,
        category: category
      })
      toast.success('Template created successfully!')
      setTemplateName('')
      setDescription('')
    } catch (error) {
      console.error('Template creation error:', error)
      toast.error(error.response?.data?.detail || 'Failed to create template')
    } finally {
      setLoading(false)
    }
  }

  return (
    <DashboardLayout>
      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-3xl font-light tracking-tight text-gray-900 mb-3">
            Create Template
          </h1>
          <p className="text-gray-500 text-sm font-light">
            Design custom content templates for your campaigns
          </p>
        </div>

        <CampaignAutoFill onApplyAutoFill={handleApplyAutoFill} />

        <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
          <form onSubmit={handleGenerate} className="space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Template Name
              </label>
              <input
                type="text"
                value={templateName}
                onChange={(e) => setTemplateName(e.target.value)}
                placeholder="Enter template name..."
                className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Description
              </label>
              <textarea
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                placeholder="Describe what this template is for..."
                rows={6}
                className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent resize-none text-sm"
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Category
              </label>
              <select
                value={category}
                onChange={(e) => setCategory(e.target.value)}
                className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
              >
                <option value="social_media">Social Media</option>
                <option value="email">Email</option>
                <option value="blog">Blog</option>
                <option value="ad_copy">Ad Copy</option>
                <option value="other">Other</option>
              </select>
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full px-6 py-4 bg-gray-900 text-white rounded-xl hover:bg-gray-800 disabled:bg-gray-300 disabled:cursor-not-allowed transition-all text-sm font-medium tracking-wide flex items-center justify-center gap-2"
            >
              {loading ? (
                <>Creating...</>
              ) : (
                <>
                  <Sparkles className="w-4 h-4" />
                  Create Template
                </>
              )}
            </button>
          </form>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default TemplateGenerator