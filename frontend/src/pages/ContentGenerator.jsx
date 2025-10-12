import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { toast } from 'react-hot-toast'
import DashboardLayout from '../components/DashboardLayout'
import { contentAPI } from '../services/api'
import { Sparkles, Copy, Download, ArrowLeft } from 'lucide-react'
import ReactMarkdown from 'react-markdown'
import { useCampaign } from '../contexts/CampaignContext'
import CampaignAutoFill from '../components/CampaignAutoFill'

const ContentGenerator = () => {
  const { templateId } = useParams()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [generatedContent, setGeneratedContent] = useState(null)
  const [formData, setFormData] = useState({
    topic: '',
    tone: 'professional',
    target_audience: '',
    industry: '',
    additional_context: ''
  })

  const { getAutoFillData, isAutoFillEnabled, activeCampaign } = useCampaign()

  useEffect(() => {
    if (isAutoFillEnabled && activeCampaign) {
      const autoFillData = getAutoFillData()
      if (autoFillData) {
        setFormData(prev => ({
          ...prev,
          topic: autoFillData.topic || prev.topic,
          target_audience: autoFillData.target_audience || prev.target_audience,
          industry: autoFillData.industry || prev.industry,
          additional_context: autoFillData.additional_context || prev.additional_context
        }))
      }
    }
  }, [isAutoFillEnabled, activeCampaign])

  const handleApplyAutoFill = (data) => {
    setFormData(prev => ({
      ...prev,
      topic: data.topic || prev.topic,
      target_audience: data.target_audience || prev.target_audience,
      industry: data.industry || prev.industry,
      additional_context: data.additional_context || prev.additional_context
    }))
    toast.success('Campaign data applied!')
  }

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!formData.topic.trim()) {
      toast.error('Please enter a topic')
      return
    }

    setLoading(true)
    try {
      const response = await contentAPI.generate({
        template_id: templateId,
        ...formData
      })
      setGeneratedContent(response.data.content)
      toast.success('Content generated successfully!')
    } catch (error) {
      console.error('Content generation error:', error)
      toast.error(error.response?.data?.detail || 'Failed to generate content')
    } finally {
      setLoading(false)
    }
  }

  const handleCopy = () => {
    if (generatedContent) {
      navigator.clipboard.writeText(generatedContent)
      toast.success('Content copied to clipboard!')
    }
  }

  const handleDownload = () => {
    if (generatedContent) {
      const blob = new Blob([generatedContent], { type: 'text/markdown' })
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `content-${Date.now()}.md`
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
      toast.success('Content downloaded!')
    }
  }

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-8">
          <button
            onClick={() => navigate('/templates')}
            className="inline-flex items-center gap-2 text-sm text-gray-600 hover:text-gray-900 mb-4"
          >
            <ArrowLeft className="w-4 h-4" />
            Back to Templates
          </button>
          <h1 className="text-3xl font-light tracking-tight text-gray-900 mb-3">
            Generate Content
          </h1>
          <p className="text-gray-500 text-sm font-light">
            Fill in the details to generate your content
          </p>
        </div>

        <CampaignAutoFill onApplyAutoFill={handleApplyAutoFill} />

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Form */}
          <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
            <form onSubmit={handleGenerate} className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Topic / Title
                </label>
                <input
                  type="text"
                  name="topic"
                  value={formData.topic}
                  onChange={handleChange}
                  placeholder="Enter your topic..."
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Tone
                </label>
                <select
                  name="tone"
                  value={formData.tone}
                  onChange={handleChange}
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                >
                  <option value="professional">Professional</option>
                  <option value="casual">Casual</option>
                  <option value="friendly">Friendly</option>
                  <option value="formal">Formal</option>
                  <option value="humorous">Humorous</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Target Audience
                </label>
                <input
                  type="text"
                  name="target_audience"
                  value={formData.target_audience}
                  onChange={handleChange}
                  placeholder="e.g., Young professionals, Tech enthusiasts..."
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Industry
                </label>
                <input
                  type="text"
                  name="industry"
                  value={formData.industry}
                  onChange={handleChange}
                  placeholder="e.g., Technology, Healthcare, Finance..."
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent text-sm"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Additional Context
                </label>
                <textarea
                  name="additional_context"
                  value={formData.additional_context}
                  onChange={handleChange}
                  placeholder="Any additional information or requirements..."
                  rows={4}
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent resize-none text-sm"
                />
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full px-6 py-4 bg-gray-900 text-white rounded-xl hover:bg-gray-800 disabled:bg-gray-300 disabled:cursor-not-allowed transition-all text-sm font-medium tracking-wide flex items-center justify-center gap-2"
              >
                {loading ? (
                  <>Generating...</>
                ) : (
                  <>
                    <Sparkles className="w-4 h-4" />
                    Generate Content
                  </>
                )}
              </button>
            </form>
          </div>

          {/* Output */}
          <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
            {generatedContent ? (
              <div className="space-y-4">
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-sm font-medium text-gray-900">Generated Content</h3>
                  <div className="flex gap-2">
                    <button
                      onClick={handleCopy}
                      className="p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-lg transition-colors"
                      title="Copy to clipboard"
                    >
                      <Copy className="w-4 h-4" />
                    </button>
                    <button
                      onClick={handleDownload}
                      className="p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-lg transition-colors"
                      title="Download"
                    >
                      <Download className="w-4 h-4" />
                    </button>
                  </div>
                </div>
                <div className="prose prose-sm max-w-none">
                  <ReactMarkdown>{generatedContent}</ReactMarkdown>
                </div>
              </div>
            ) : (
              <div className="flex items-center justify-center h-full text-center">
                <div>
                  <Sparkles className="w-12 h-12 text-gray-300 mx-auto mb-3" />
                  <p className="text-sm text-gray-500">
                    Your generated content will appear here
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

export default ContentGenerator