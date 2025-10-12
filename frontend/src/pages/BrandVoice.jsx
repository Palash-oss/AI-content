import { useState, useEffect } from 'react'
import { brandVoiceAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import { motion } from 'framer-motion'
import toast from 'react-hot-toast'
import { Lightbulb, Save, Sparkles, Target, MessageSquare, Type, Users, Tag } from 'lucide-react'

const BrandVoice = () => {
  const [formData, setFormData] = useState({
    tone: '',
    style: '',
    messaging: '',
    audience: '',
    keywords: '',
    industry: '',
    values: '',
    avoidWords: ''
  })
  const [loading, setLoading] = useState(false)
  const [isSaved, setIsSaved] = useState(false)

  // Preset examples for quick setup
  const tonePresets = [
    'Professional',
    'Friendly',
    'Conversational',
    'Authoritative',
    'Playful',
    'Empathetic',
    'Bold',
    'Sophisticated'
  ]

  const stylePresets = [
    'Clear and concise',
    'Detailed and informative',
    'Storytelling-focused',
    'Data-driven',
    'Casual and accessible',
    'Technical and precise',
    'Inspirational',
    'Educational'
  ]

  const industryPresets = [
    'Technology/SaaS',
    'E-commerce/Retail',
    'Healthcare',
    'Finance/Banking',
    'Education',
    'Marketing/Agency',
    'Hospitality',
    'Real Estate',
    'Non-profit',
    'Manufacturing'
  ]

  useEffect(() => {
    fetchBrandVoice()
  }, [])

  const fetchBrandVoice = async () => {
    try {
      const response = await brandVoiceAPI.getBrandVoice()
      if (response.data.brandVoice) {
        setFormData(response.data.brandVoice)
        setIsSaved(true)
      }
    } catch (error) {
      // Brand voice not set yet
      console.log('No brand voice found')
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      setLoading(true)
      await brandVoiceAPI.saveBrandVoice(formData)
      setIsSaved(true)
      toast.success('✅ Brand voice saved successfully!')
    } catch (error) {
      toast.error('Failed to save brand voice')
      console.error(error)
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e) => {
    setFormData(prev => ({ ...prev, [e.target.name]: e.target.value }))
    setIsSaved(false)
  }

  const applyPreset = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: prev[field] ? `${prev[field]}, ${value}` : value
    }))
    setIsSaved(false)
    toast.success(`Added: ${value}`)
  }

  const examplePrompts = {
    messaging: [
      'We help businesses grow through innovative solutions',
      'Quality and customer satisfaction are our top priorities',
      'Empowering teams to achieve their best work'
    ],
    audience: [
      'Small to medium-sized business owners',
      'Marketing professionals aged 25-45',
      'Tech-savvy millennials and Gen Z consumers'
    ],
    keywords: [
      'innovative, reliable, customer-focused, transparent',
      'affordable, user-friendly, efficient, modern',
      'sustainable, ethical, community-driven, authentic'
    ]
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
          <div className="flex items-center gap-4 mb-4">
            <div className="inline-flex items-center justify-center w-14 h-14 rounded-lg bg-primary-900 text-white">
              <MessageSquare className="w-7 h-7" />
            </div>
            <div>
              <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900">
                Brand Voice
              </h1>
              <p className="text-lg text-primary-600 mt-1">
                Define your brand's unique voice and personality for consistent content
              </p>
            </div>
          </div>

          {isSaved && (
            <motion.div
              initial={{ opacity: 0, y: -10 }}
              animate={{ opacity: 1, y: 0 }}
              className="inline-flex items-center gap-2 px-4 py-2 bg-green-50 text-green-700 rounded-lg text-sm"
            >
              <Sparkles className="w-4 h-4" />
              Your brand voice is active and will be used in all content generation
            </motion.div>
          )}
        </motion.div>

        <div className="grid lg:grid-cols-3 gap-8">
          {/* Main Form */}
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4, delay: 0.1 }}
            className="lg:col-span-2"
          >
            <form onSubmit={handleSubmit} className="card">
              <div className="space-y-8">
                {/* Industry */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2 flex items-center gap-2">
                    <Target className="w-4 h-4" />
                    Industry
                  </label>
                  <select
                    name="industry"
                    value={formData.industry}
                    onChange={handleChange}
                    className="input-field"
                  >
                    <option value="">Select your industry</option>
                    {industryPresets.map(industry => (
                      <option key={industry} value={industry}>{industry}</option>
                    ))}
                  </select>
                </div>

                {/* Brand Tone */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2 flex items-center gap-2">
                    <Type className="w-4 h-4" />
                    Brand Tone <span className="text-red-500">*</span>
                  </label>
                  <input
                    type="text"
                    name="tone"
                    value={formData.tone}
                    onChange={handleChange}
                    className="input-field mb-3"
                    placeholder="e.g., Professional, Friendly, Conversational"
                    required
                  />
                  <div className="flex flex-wrap gap-2">
                    {tonePresets.map(tone => (
                      <button
                        key={tone}
                        type="button"
                        onClick={() => applyPreset('tone', tone)}
                        className="px-3 py-1.5 text-xs bg-primary-50 hover:bg-primary-100 text-primary-700 rounded-full transition-colors"
                      >
                        {tone}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Writing Style */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2 flex items-center gap-2">
                    <MessageSquare className="w-4 h-4" />
                    Writing Style <span className="text-red-500">*</span>
                  </label>
                  <input
                    type="text"
                    name="style"
                    value={formData.style}
                    onChange={handleChange}
                    className="input-field mb-3"
                    placeholder="e.g., Clear and concise, Detailed and informative"
                    required
                  />
                  <div className="flex flex-wrap gap-2">
                    {stylePresets.map(style => (
                      <button
                        key={style}
                        type="button"
                        onClick={() => applyPreset('style', style)}
                        className="px-3 py-1.5 text-xs bg-primary-50 hover:bg-primary-100 text-primary-700 rounded-full transition-colors"
                      >
                        {style}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Key Messaging */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    Key Messaging
                  </label>
                  <textarea
                    name="messaging"
                    value={formData.messaging}
                    onChange={handleChange}
                    className="input-field resize-none"
                    rows={4}
                    placeholder="What key messages should your content convey? What makes your brand unique?"
                  />
                  <div className="mt-2 space-y-1">
                    <p className="text-xs text-primary-500">Examples:</p>
                    {examplePrompts.messaging.map((example, idx) => (
                      <button
                        key={idx}
                        type="button"
                        onClick={() => setFormData(prev => ({ ...prev, messaging: example }))}
                        className="block text-xs text-primary-600 hover:text-primary-900 hover:underline"
                      >
                        • {example}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Target Audience */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2 flex items-center gap-2">
                    <Users className="w-4 h-4" />
                    Target Audience
                  </label>
                  <input
                    type="text"
                    name="audience"
                    value={formData.audience}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="e.g., B2B marketers, tech-savvy consumers, small business owners"
                  />
                  <div className="mt-2 space-y-1">
                    <p className="text-xs text-primary-500">Examples:</p>
                    {examplePrompts.audience.map((example, idx) => (
                      <button
                        key={idx}
                        type="button"
                        onClick={() => setFormData(prev => ({ ...prev, audience: example }))}
                        className="block text-xs text-primary-600 hover:text-primary-900 hover:underline"
                      >
                        • {example}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Brand Keywords */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2 flex items-center gap-2">
                    <Tag className="w-4 h-4" />
                    Brand Keywords
                  </label>
                  <input
                    type="text"
                    name="keywords"
                    value={formData.keywords}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="e.g., innovative, reliable, customer-focused"
                  />
                  <p className="text-xs text-primary-500 mt-2">
                    Separate keywords with commas
                  </p>
                </div>

                {/* Brand Values */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    Core Values
                  </label>
                  <textarea
                    name="values"
                    value={formData.values}
                    onChange={handleChange}
                    className="input-field resize-none"
                    rows={3}
                    placeholder="What values does your brand stand for? e.g., Transparency, Innovation, Sustainability"
                  />
                </div>

                {/* Words to Avoid */}
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    Words/Phrases to Avoid
                  </label>
                  <input
                    type="text"
                    name="avoidWords"
                    value={formData.avoidWords}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="e.g., cheap, revolutionary, game-changer (optional)"
                  />
                  <p className="text-xs text-primary-500 mt-2">
                    Terms that don't align with your brand voice
                  </p>
                </div>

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
                      Saving...
                    </span>
                  ) : (
                    <span className="flex items-center justify-center">
                      <Save className="w-5 h-5 mr-2" />
                      Save Brand Voice
                    </span>
                  )}
                </button>
              </div>
            </form>
          </motion.div>

          {/* Sidebar */}
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4, delay: 0.2 }}
            className="space-y-6"
          >
            {/* Tips Card */}
            <div className="card bg-primary-50">
              <div className="flex items-center gap-2 mb-6">
                <Lightbulb className="w-5 h-5 text-primary-900" />
                <h3 className="font-semibold text-lg text-primary-900">Best Practices</h3>
              </div>
              <ul className="space-y-4 text-sm text-primary-700 leading-relaxed">
                <li className="flex items-start gap-3">
                  <span className="text-primary-400 mt-0.5 font-bold">•</span>
                  <span><strong>Be specific</strong> - Instead of "friendly", say "warm and approachable but professional"</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-primary-400 mt-0.5 font-bold">•</span>
                  <span><strong>Provide examples</strong> - Show how you want to sound with real phrases</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-primary-400 mt-0.5 font-bold">•</span>
                  <span><strong>Know your audience</strong> - Define demographics, pain points, and preferences</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-primary-400 mt-0.5 font-bold">•</span>
                  <span><strong>List do's and don'ts</strong> - Include words to use and avoid</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-primary-400 mt-0.5 font-bold">•</span>
                  <span><strong>Think long-term</strong> - This will guide all your AI-generated content</span>
                </li>
              </ul>
            </div>

            {/* Benefits Card */}
            <div className="card bg-gradient-to-br from-primary-900 to-primary-800 text-white">
              <Sparkles className="w-6 h-6 mb-4" />
              <h3 className="font-semibold text-lg mb-3">Why Brand Voice Matters</h3>
              <ul className="space-y-3 text-sm opacity-90 leading-relaxed">
                <li className="flex items-start gap-2">
                  <span>✓</span>
                  <span>Ensures consistent messaging across all content</span>
                </li>
                <li className="flex items-start gap-2">
                  <span>✓</span>
                  <span>Builds stronger brand recognition and trust</span>
                </li>
                <li className="flex items-start gap-2">
                  <span>✓</span>
                  <span>Creates more authentic connections with your audience</span>
                </li>
                <li className="flex items-start gap-2">
                  <span>✓</span>
                  <span>Improves AI-generated content quality and relevance</span>
                </li>
              </ul>
            </div>
          </motion.div>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default BrandVoice
