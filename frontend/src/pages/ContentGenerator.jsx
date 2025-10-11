import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import DashboardLayout from '../components/DashboardLayout'
import { contentAPI } from '../services/api'
import toast from 'react-hot-toast'
import MarkdownRenderer from '../components/MarkdownRenderer'
import { motion } from 'framer-motion'
import { FileText, MessageSquare, Mail, ShoppingBag, Megaphone, Video, Copy, Download, Sparkles } from 'lucide-react'

const ContentGenerator = () => {
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [generatedContent, setGeneratedContent] = useState('')
  const [formData, setFormData] = useState({
    template: 'blog',
    topic: '',
    tone: 'professional',
    target_audience: '',
    industry: '',
    platform: 'general',
    additional_context: ''
  })

  const templates = [
    { id: 'blog', name: 'Blog Post', icon: FileText, description: 'Long-form SEO articles' },
    { id: 'social', name: 'Social Media', icon: MessageSquare, description: 'Engaging posts' },
    { id: 'email', name: 'Email', icon: Mail, description: 'Conversion emails' },
    { id: 'product', name: 'Product Copy', icon: ShoppingBag, description: 'Compelling descriptions' },
    { id: 'ad', name: 'Ad Copy', icon: Megaphone, description: 'High-converting ads' },
    { id: 'video', name: 'Video Script', icon: Video, description: 'Engaging scripts' }
  ]

  const tones = [
    'professional', 'casual', 'friendly', 'authoritative', 
    'enthusiastic', 'empathetic', 'humorous', 'inspirational'
  ]

  const platforms = {
    social: ['Instagram', 'Facebook', 'Twitter', 'LinkedIn', 'TikTok'],
    ad: ['Google Ads', 'Facebook Ads', 'Instagram Ads', 'LinkedIn Ads'],
    video: ['YouTube', 'TikTok', 'Instagram Reels', 'YouTube Shorts']
  }

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!formData.topic) {
      toast.error('Please enter a topic')
      return
    }

    setLoading(true)
    try {
      const response = await contentAPI.generate(formData)
      setGeneratedContent(response.data.content)
      toast.success('Content generated successfully!')
    } catch (error) {
      console.error('Generation error:', error)
      toast.error(error.response?.data?.detail || 'Failed to generate content')
    } finally {
      setLoading(false)
    }
  }

  const handleCopy = () => {
    navigator.clipboard.writeText(generatedContent)
    toast.success('Content copied to clipboard!')
  }

  const handleDownload = () => {
    const blob = new Blob([generatedContent], { type: 'text/markdown' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `${formData.template}-${Date.now()}.md`
    a.click()
    toast.success('Content downloaded!')
  }

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.3 }}
          className="mb-12"
        >
          <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900 mb-3">
            AI Content Generator
          </h1>
          <p className="text-lg text-primary-600">
            Create high-quality, brand-specific content in seconds
          </p>
        </motion.div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Form */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.4, delay: 0.1 }}
            className="card"
          >
            <form onSubmit={handleGenerate} className="space-y-8">
              {/* Template Selection */}
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-4">
                  Content Type
                </label>
                <div className="grid grid-cols-2 gap-3">
                  {templates.map((template) => {
                    const Icon = template.icon
                    return (
                      <button
                        key={template.id}
                        type="button"
                        onClick={() => setFormData({ ...formData, template: template.id })}
                        className={`p-5 rounded-lg border transition-all text-left ${
                          formData.template === template.id
                            ? 'border-primary-900 bg-primary-50'
                            : 'border-primary-100 hover:border-primary-200 bg-white'
                        }`}
                      >
                        <Icon className={`w-5 h-5 mb-3 ${
                          formData.template === template.id ? 'text-primary-900' : 'text-primary-400'
                        }`} />
                        <div className="text-sm font-medium text-primary-900 mb-1">{template.name}</div>
                        <div className="text-xs text-primary-500">{template.description}</div>
                      </button>
                    )
                  })}
                </div>
              </div>

              {/* Topic */}
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Topic <span className="text-primary-400">*</span>
                </label>
                <input
                  type="text"
                  value={formData.topic}
                  onChange={(e) => setFormData({ ...formData, topic: e.target.value })}
                  placeholder="e.g., The Future of AI in Marketing"
                  className="input-field"
                  required
                />
              </div>

              {/* Tone */}
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Tone
                </label>
                <select
                  value={formData.tone}
                  onChange={(e) => setFormData({ ...formData, tone: e.target.value })}
                  className="input-field"
                >
                  {tones.map((tone) => (
                    <option key={tone} value={tone}>
                      {tone.charAt(0).toUpperCase() + tone.slice(1)}
                    </option>
                  ))}
                </select>
              </div>

              {/* Platform (conditional) */}
              {['social', 'ad', 'video'].includes(formData.template) && (
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    Platform
                  </label>
                  <select
                    value={formData.platform}
                    onChange={(e) => setFormData({ ...formData, platform: e.target.value })}
                    className="input-field"
                  >
                    {platforms[formData.template]?.map((platform) => (
                      <option key={platform} value={platform}>
                        {platform}
                      </option>
                    ))}
                  </select>
                </div>
              )}

              {/* Target Audience */}
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Target Audience
                </label>
                <input
                  type="text"
                  value={formData.target_audience}
                  onChange={(e) => setFormData({ ...formData, target_audience: e.target.value })}
                  placeholder="e.g., Marketing professionals, 25-40 years"
                  className="input-field"
                />
              </div>

              {/* Industry */}
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Industry
                </label>
                <input
                  type="text"
                  value={formData.industry}
                  onChange={(e) => setFormData({ ...formData, industry: e.target.value })}
                  placeholder="e.g., SaaS, E-commerce, Healthcare"
                  className="input-field"
                />
              </div>

              {/* Additional Context */}
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Additional Context
                </label>
                <textarea
                  value={formData.additional_context}
                  onChange={(e) => setFormData({ ...formData, additional_context: e.target.value })}
                  placeholder="Any specific requirements, keywords, or details..."
                  rows={4}
                  className="input-field resize-none"
                />
              </div>

              {/* Generate Button */}
              <button
                type="submit"
                disabled={loading}
                className="w-full btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {loading ? (
                  <span className="flex items-center justify-center">
                    <svg className="animate-spin h-5 w-5 mr-3" viewBox="0 0 24 24">
                      <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                      <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                    </svg>
                    Generating...
                  </span>
                ) : (
                  <span className="flex items-center justify-center">
                    <Sparkles className="w-5 h-5 mr-2" />
                    Generate Content
                  </span>
                )}
              </button>
            </form>
          </motion.div>

          {/* Output */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.4, delay: 0.2 }}
            className="card flex flex-col"
          >
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-lg font-semibold text-primary-900">Generated Content</h2>
              {generatedContent && (
                <div className="flex gap-2">
                  <button
                    onClick={handleCopy}
                    className="inline-flex items-center px-4 py-2 text-sm font-medium bg-primary-50 hover:bg-primary-100 text-primary-900 rounded-lg transition-colors"
                  >
                    <Copy className="w-4 h-4 mr-2" />
                    Copy
                  </button>
                  <button
                    onClick={handleDownload}
                    className="inline-flex items-center px-4 py-2 text-sm font-medium bg-primary-50 hover:bg-primary-100 text-primary-900 rounded-lg transition-colors"
                  >
                    <Download className="w-4 h-4 mr-2" />
                    Download
                  </button>
                </div>
              )}
            </div>

            <div className="flex-1 min-h-[600px] max-h-[800px] overflow-y-auto border border-primary-100 rounded-lg p-8 bg-white">
              {loading ? (
                <div className="flex items-center justify-center h-full">
                  <div className="text-center">
                    <div className="animate-spin rounded-full h-12 w-12 border-2 border-primary-900 border-t-transparent mx-auto mb-6"></div>
                    <p className="text-primary-600 text-sm">Generating your content...</p>
                  </div>
                </div>
              ) : generatedContent ? (
                <MarkdownRenderer content={generatedContent} />
              ) : (
                <div className="flex items-center justify-center h-full">
                  <div className="text-center">
                    <Sparkles className="w-16 h-16 text-primary-200 mx-auto mb-4" />
                    <p className="text-primary-400 text-sm">Your generated content will appear here</p>
                  </div>
                </div>
              )}
            </div>
          </motion.div>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default ContentGenerator
