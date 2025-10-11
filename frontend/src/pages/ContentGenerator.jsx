import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import DashboardLayout from '../components/DashboardLayout'
<<<<<<< Updated upstream
import { contentAPI } from '../services/api'
=======
import TrendingSongs from '../components/TrendingSongs'
>>>>>>> Stashed changes
import toast from 'react-hot-toast'
import MarkdownRenderer from '../components/MarkdownRenderer'
import { motion } from 'framer-motion'
import { FileText, MessageSquare, Mail, ShoppingBag, Megaphone, Video, FileCode, Globe, Copy, Download, Sparkles, ArrowLeft } from 'lucide-react'

const ContentGenerator = () => {
  const { templateId } = useParams()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
<<<<<<< Updated upstream
  const [generatedContent, setGeneratedContent] = useState('')
  const [formData, setFormData] = useState({
    template: templateId || 'blog',
    topic: '',
    tone: 'professional',
    target_audience: '',
    industry: '',
    platform: 'general',
    additional_context: '',
    // Template-specific fields
    keywords: '',
    word_count: '',
    cta_type: '',
    product_features: '',
    product_benefits: '',
    price_point: '',
    video_length: '',
    video_style: '',
    headline_style: '',
    pain_points: '',
    competitors: ''
  })

  const templateConfig = {
    blog: {
      name: 'Blog Post',
      icon: FileText,
      description: 'Create comprehensive, SEO-optimized blog posts that rank and engage',
      placeholder: 'e.g., The Ultimate Guide to Remote Team Management',
      fields: [
        { name: 'topic', label: 'Blog Topic', type: 'text', required: true, placeholder: 'What is your blog post about?' },
        { name: 'keywords', label: 'Target Keywords', type: 'text', required: false, placeholder: 'e.g., remote work, team productivity, collaboration tools' },
        { name: 'word_count', label: 'Target Word Count', type: 'select', required: false, options: ['800-1000', '1000-1500', '1500-2000', '2000-3000', '3000+'] },
        { name: 'tone', label: 'Writing Tone', type: 'select', required: false, options: ['professional', 'conversational', 'authoritative', 'friendly', 'educational', 'inspirational'] },
        { name: 'target_audience', label: 'Target Audience', type: 'text', required: false, placeholder: 'e.g., Tech startup founders, HR managers' },
        { name: 'industry', label: 'Industry/Niche', type: 'text', required: false, placeholder: 'e.g., SaaS, Marketing, Healthcare' },
        { name: 'additional_context', label: 'Additional Context', type: 'textarea', required: false, placeholder: 'Include specific points, statistics, or case studies you want covered...' }
      ]
    },
    
    social: {
      name: 'Social Media Post',
      icon: MessageSquare,
      description: 'Craft viral-worthy social media content optimized for each platform',
      placeholder: 'e.g., New product launch announcement',
      fields: [
        { name: 'topic', label: 'Post Topic', type: 'text', required: true, placeholder: 'What are you posting about?' },
        { name: 'platform', label: 'Social Platform', type: 'select', required: true, options: ['Instagram', 'Facebook', 'Twitter/X', 'LinkedIn', 'TikTok', 'Pinterest', 'Threads'] },
        { name: 'tone', label: 'Voice & Tone', type: 'select', required: false, options: ['casual', 'professional', 'humorous', 'inspirational', 'educational', 'promotional', 'conversational'] },
        { name: 'cta_type', label: 'Call-to-Action', type: 'select', required: false, options: ['Like & Share', 'Visit Link', 'Comment Below', 'Tag a Friend', 'Shop Now', 'Learn More', 'Sign Up'] },
        { name: 'target_audience', label: 'Target Audience', type: 'text', required: false, placeholder: 'e.g., Millennials interested in fitness' },
        { name: 'keywords', label: 'Hashtags/Keywords', type: 'text', required: false, placeholder: 'e.g., #fitness #wellness #healthylifestyle' },
        { name: 'additional_context', label: 'Additional Details', type: 'textarea', required: false, placeholder: 'Any specific angles, promotions, or key messages...' }
      ]
    },
    
    email: {
      name: 'Email Campaign',
      icon: Mail,
      description: 'Write high-converting email campaigns that get opened and clicked',
      placeholder: 'e.g., Welcome series email for new subscribers',
      fields: [
        { name: 'topic', label: 'Email Purpose', type: 'text', required: true, placeholder: 'e.g., Product launch, Newsletter, Welcome email' },
        { name: 'cta_type', label: 'Primary CTA', type: 'select', required: true, options: ['Shop Now', 'Learn More', 'Get Started', 'Download', 'Register', 'Book a Demo', 'Claim Offer'] },
        { name: 'tone', label: 'Email Tone', type: 'select', required: false, options: ['professional', 'friendly', 'urgent', 'exclusive', 'helpful', 'conversational'] },
        { name: 'target_audience', label: 'Recipient Segment', type: 'text', required: false, placeholder: 'e.g., New subscribers, loyal customers, trial users' },
        { name: 'pain_points', label: 'Customer Pain Points', type: 'text', required: false, placeholder: 'What problems does this email address?' },
        { name: 'additional_context', label: 'Key Details', type: 'textarea', required: false, placeholder: 'Promotion details, deadlines, special offers, or important information...' }
      ]
    },
    
    product: {
      name: 'Product Description',
      icon: ShoppingBag,
      description: 'Create compelling product descriptions that convert browsers into buyers',
      placeholder: 'e.g., Wireless Noise-Cancelling Headphones',
      fields: [
        { name: 'topic', label: 'Product Name', type: 'text', required: true, placeholder: 'What is the product called?' },
        { name: 'product_features', label: 'Key Features', type: 'textarea', required: true, placeholder: 'List main features (e.g., "40-hour battery, Active noise cancellation, Bluetooth 5.0")' },
        { name: 'product_benefits', label: 'Key Benefits', type: 'textarea', required: true, placeholder: 'How does this product improve the customer\'s life?' },
        { name: 'price_point', label: 'Price Range', type: 'select', required: false, options: ['Budget ($)', 'Mid-range ($$)', 'Premium ($$$)', 'Luxury ($$$$)'] },
        { name: 'target_audience', label: 'Target Customer', type: 'text', required: false, placeholder: 'e.g., Busy professionals, Fitness enthusiasts, Parents' },
        { name: 'tone', label: 'Brand Voice', type: 'select', required: false, options: ['professional', 'luxury', 'playful', 'technical', 'minimal', 'enthusiastic'] },
        { name: 'industry', label: 'Product Category', type: 'text', required: false, placeholder: 'e.g., Electronics, Fashion, Home & Garden' },
        { name: 'additional_context', label: 'Additional Details', type: 'textarea', required: false, placeholder: 'Unique selling points, awards, certifications, warranty info...' }
      ]
    },
    
    ad: {
      name: 'Ad Copy',
      icon: Megaphone,
      description: 'Generate high-ROI ad copy for paid advertising campaigns',
      placeholder: 'e.g., Black Friday sale campaign',
      fields: [
        { name: 'topic', label: 'Campaign Objective', type: 'text', required: true, placeholder: 'e.g., Drive sales, Generate leads, Build awareness' },
        { name: 'platform', label: 'Ad Platform', type: 'select', required: true, options: ['Google Ads', 'Facebook Ads', 'Instagram Ads', 'LinkedIn Ads', 'TikTok Ads', 'YouTube Ads', 'Twitter Ads'] },
        { name: 'cta_type', label: 'Call-to-Action', type: 'select', required: true, options: ['Shop Now', 'Learn More', 'Sign Up', 'Get Quote', 'Download', 'Book Now', 'Try Free'] },
        { name: 'target_audience', label: 'Target Audience', type: 'text', required: true, placeholder: 'e.g., Women 25-45 interested in fitness' },
        { name: 'pain_points', label: 'Pain Points to Address', type: 'text', required: false, placeholder: 'What problem does your offer solve?' },
        { name: 'tone', label: 'Ad Tone', type: 'select', required: false, options: ['urgent', 'promotional', 'educational', 'aspirational', 'problem-solving', 'exclusive'] },
        { name: 'additional_context', label: 'Offer Details', type: 'textarea', required: false, placeholder: 'Discount codes, limited-time offers, unique value propositions...' }
      ]
    },
    
    seo: {
      name: 'SEO Content',
      icon: Globe,
      description: 'Create search-optimized content that ranks on page 1 of Google',
      placeholder: 'e.g., Best CRM software for small businesses 2024',
      fields: [
        { name: 'topic', label: 'Target Topic/Query', type: 'text', required: true, placeholder: 'What search query should this rank for?' },
        { name: 'keywords', label: 'Primary & Secondary Keywords', type: 'textarea', required: true, placeholder: 'Primary: "CRM software"\nSecondary: "customer management, sales CRM, small business CRM"' },
        { name: 'word_count', label: 'Content Length', type: 'select', required: false, options: ['1000-1500', '1500-2000', '2000-3000', '3000+'] },
        { name: 'competitors', label: 'Competing URLs', type: 'textarea', required: false, placeholder: 'List URLs of top-ranking competitors (optional)' },
        { name: 'target_audience', label: 'Target Audience', type: 'text', required: false, placeholder: 'e.g., Small business owners, Marketing managers' },
        { name: 'tone', label: 'Content Tone', type: 'select', required: false, options: ['informative', 'authoritative', 'conversational', 'technical', 'beginner-friendly'] },
        { name: 'industry', label: 'Industry/Niche', type: 'text', required: false, placeholder: 'e.g., SaaS, E-commerce, Healthcare' },
        { name: 'additional_context', label: 'SEO Requirements', type: 'textarea', required: false, placeholder: 'Specific questions to answer, subtopics to cover, internal links to include...' }
      ]
    },
    
    video: {
      name: 'Video Script',
      icon: Video,
      description: 'Write engaging video scripts that keep viewers watching',
      placeholder: 'e.g., Product demo for YouTube',
      fields: [
        { name: 'topic', label: 'Video Topic', type: 'text', required: true, placeholder: 'What is the video about?' },
        { name: 'platform', label: 'Video Platform', type: 'select', required: true, options: ['YouTube', 'TikTok', 'Instagram Reels', 'YouTube Shorts', 'Facebook Video', 'LinkedIn Video'] },
        { name: 'video_length', label: 'Video Length', type: 'select', required: true, options: ['15-30 seconds', '30-60 seconds', '1-3 minutes', '3-5 minutes', '5-10 minutes', '10+ minutes'] },
        { name: 'video_style', label: 'Video Style', type: 'select', required: false, options: ['Tutorial/How-to', 'Product Demo', 'Testimonial', 'Educational', 'Entertainment', 'Documentary', 'Vlog'] },
        { name: 'tone', label: 'Script Tone', type: 'select', required: false, options: ['energetic', 'professional', 'casual', 'humorous', 'dramatic', 'educational', 'inspirational'] },
        { name: 'target_audience', label: 'Target Viewers', type: 'text', required: false, placeholder: 'e.g., Tech enthusiasts, DIY beginners' },
        { name: 'cta_type', label: 'Call-to-Action', type: 'select', required: false, options: ['Subscribe', 'Like & Comment', 'Visit Website', 'Download', 'Shop Now', 'Learn More'] },
        { name: 'additional_context', label: 'Script Notes', type: 'textarea', required: false, placeholder: 'Key points to cover, visual cues, specific scenes or shots...' }
      ]
    },
    
    landing: {
      name: 'Landing Page Copy',
      icon: FileCode,
      description: 'Create high-converting landing page copy that turns visitors into customers',
      placeholder: 'e.g., SaaS free trial landing page',
      fields: [
        { name: 'topic', label: 'Landing Page Goal', type: 'text', required: true, placeholder: 'e.g., Free trial signup, Product launch, Event registration' },
        { name: 'headline_style', label: 'Headline Approach', type: 'select', required: true, options: ['Benefit-driven', 'Problem-solving', 'Question-based', 'Bold statement', 'How-to', 'Number-based'] },
        { name: 'product_benefits', label: 'Core Value Propositions', type: 'textarea', required: true, placeholder: 'List 3-5 main benefits (e.g., "Save 10 hours/week, Increase conversions by 40%, No credit card required")' },
        { name: 'pain_points', label: 'Customer Pain Points', type: 'text', required: true, placeholder: 'What problems does your solution solve?' },
        { name: 'cta_type', label: 'Primary CTA', type: 'select', required: true, options: ['Start Free Trial', 'Get Started', 'Request Demo', 'Download Now', 'Sign Up Free', 'Book a Call', 'Get Quote'] },
        { name: 'target_audience', label: 'Target Visitor', type: 'text', required: false, placeholder: 'e.g., B2B marketers, E-commerce store owners' },
        { name: 'tone', label: 'Copy Tone', type: 'select', required: false, options: ['professional', 'conversational', 'urgent', 'trustworthy', 'innovative', 'results-focused'] },
        { name: 'additional_context', label: 'Additional Elements', type: 'textarea', required: false, placeholder: 'Social proof, testimonials, guarantees, pricing details, FAQ points...' }
      ]
    }
  }

  // Redirect to templates if no templateId
  useEffect(() => {
    if (!templateId) {
      navigate('/templates')
    }
  }, [templateId, navigate])

  const config = templateConfig[templateId] || templateConfig.blog
  const Icon = config.icon

  const tones = [
    'professional', 'casual', 'friendly', 'authoritative', 
    'enthusiastic', 'empathetic', 'humorous', 'inspirational'
  ]
=======
  const [showTrendingSongs, setShowTrendingSongs] = useState(false)
  const [selectedSongs, setSelectedSongs] = useState([])
>>>>>>> Stashed changes

  useEffect(() => {
    if (templateId) {
      setFormData(prev => ({ ...prev, template: templateId }))
    }
  }, [templateId])

<<<<<<< Updated upstream
  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!formData.topic) {
      toast.error('Please fill in all required fields')
      return
=======
  const fetchTemplate = async () => {
    try {
      const response = await templatesAPI.getById(templateId)
      setTemplate(response.data.template)
    } catch (error) {
      toast.error('Failed to load template')
    }
  }

  const handleInputChange = (fieldName, value) => {
    setFormData(prev => ({ ...prev, [fieldName]: value }))
    
    // Toggle trending songs visibility for social_media template
    if (fieldName === 'includeTrendingSongs' && templateId === 'social_media') {
      setShowTrendingSongs(value)
      if (!value) {
        setSelectedSongs([])
        setFormData(prev => ({ ...prev, selectedSongs: '' }))
      }
    }
  }

  const handleSongsSelected = (songs) => {
    setSelectedSongs(songs)
    setFormData(prev => ({ ...prev, selectedSongs: JSON.stringify(songs) }))
  }

  const generateContent = async () => {
    if (template) {
      const required = template.fields.filter(f => f.required)
      const missing = required.filter(f => !formData[f.name])
      if (missing.length > 0) {
        toast.error('Please fill in all required fields')
        return
      }
>>>>>>> Stashed changes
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

  const renderField = (field) => {
<<<<<<< Updated upstream
    const value = formData[field.name] || ''
    
    if (field.type === 'select') {
      return (
        <div key={field.name}>
          <label className="block text-sm font-medium text-primary-900 mb-2">
            {field.label}
            {field.required && <span className="text-red-500 ml-1">*</span>}
          </label>
          <select
            value={value}
            onChange={(e) => setFormData({ ...formData, [field.name]: e.target.value })}
            className="input-field"
            required={field.required}
          >
=======
    // Skip hidden and checkbox fields in the normal field rendering
    if (field.type === 'hidden' || field.type === 'checkbox') {
      return null
    }

    const commonProps = {
      value: formData[field.name] || '',
      onChange: (e) => handleInputChange(field.name, e.target.value),
      required: field.required,
      className: 'input-field'
    }

    switch (field.type) {
      case 'textarea':
        return <textarea {...commonProps} rows={4} placeholder={field.label} />
      case 'select':
        return (
          <select {...commonProps}>
>>>>>>> Stashed changes
            <option value="">Select {field.label}</option>
            {field.options.map((option) => (
              <option key={option} value={option}>
                {option}
              </option>
            ))}
          </select>
        </div>
      )
    }
    
    if (field.type === 'textarea') {
      return (
        <div key={field.name}>
          <label className="block text-sm font-medium text-primary-900 mb-2">
            {field.label}
            {field.required && <span className="text-red-500 ml-1">*</span>}
          </label>
          <textarea
            value={value}
            onChange={(e) => setFormData({ ...formData, [field.name]: e.target.value })}
            placeholder={field.placeholder}
            rows={4}
            className="input-field resize-none"
            required={field.required}
          />
        </div>
      )
    }
    
    return (
      <div key={field.name}>
        <label className="block text-sm font-medium text-primary-900 mb-2">
          {field.label}
          {field.required && <span className="text-red-500 ml-1">*</span>}
        </label>
        <input
          type="text"
          value={value}
          onChange={(e) => setFormData({ ...formData, [field.name]: e.target.value })}
          placeholder={field.placeholder}
          className="input-field"
          required={field.required}
        />
      </div>
    )
  }

  if (!templateId) {
    return null
  }

  return (
    <DashboardLayout>
<<<<<<< Updated upstream
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.3 }}
          className="mb-12"
        >
          <button
            onClick={() => navigate('/templates')}
            className="inline-flex items-center text-primary-600 hover:text-primary-900 mb-6 transition-colors"
          >
            <ArrowLeft className="w-4 h-4 mr-2" />
            Back to Templates
          </button>
=======
      <div className="mb-12">
        <h1 className="text-3xl font-semibold tracking-tight mb-2 text-primary-900">
          {template ? template.name : 'Generate Content'}
        </h1>
        <p className="text-primary-600">
          {template ? template.description : 'Create AI-powered content'}
        </p>
      </div>

      <div className="grid lg:grid-cols-2 gap-8">
        {/* Input Form */}
        <div className="card">
          <h3 className="font-semibold text-lg mb-6 text-primary-900">Input</h3>
          <div className="space-y-5">
            {template ? (
              <>
                {template.fields.map(field => {
                  // Handle checkbox fields separately
                  if (field.type === 'checkbox') {
                    return (
                      <div key={field.name} className="flex items-center gap-2">
                        <input
                          type="checkbox"
                          id={field.name}
                          checked={formData[field.name] || false}
                          onChange={(e) => handleInputChange(field.name, e.target.checked)}
                          className="w-4 h-4 text-primary-900 border-primary-300 rounded focus:ring-primary-500"
                        />
                        <label htmlFor={field.name} className="text-sm font-medium text-primary-900 cursor-pointer">
                          {field.label}
                        </label>
                      </div>
                    )
                  }

                  // Skip hidden fields
                  if (field.type === 'hidden') {
                    return null
                  }

                  return (
                    <div key={field.name}>
                      <label className="block text-sm font-medium text-primary-900 mb-2">
                        {field.label} {field.required && <span className="text-red-500">*</span>}
                      </label>
                      {renderField(field)}
                    </div>
                  )
                })}

                {/* Trending Songs Component for Social Media Template */}
                {templateId === 'social_media' && showTrendingSongs && (
                  <div className="mt-4 p-4 bg-gradient-to-br from-primary-50 to-primary-100 rounded-lg border border-primary-200">
                    <TrendingSongs 
                      onSongsSelected={handleSongsSelected}
                      selectedSongs={selectedSongs}
                    />
                  </div>
                )}
              </>
            ) : (
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Your Prompt
                </label>
                <textarea
                  value={formData.prompt || ''}
                  onChange={(e) => handleInputChange('prompt', e.target.value)}
                  className="input-field"
                  rows={6}
                  placeholder="Describe what content you want to generate..."
                />
              </div>
            )}

            <button
              onClick={generateContent}
              disabled={loading}
              className="w-full btn-primary disabled:opacity-50 flex items-center justify-center gap-2"
            >
              {loading ? (
                <>
                  <div className="animate-spin rounded-full h-4 w-4 border-2 border-white border-t-transparent"></div>
                  Generating...
                </>
              ) : (
                <>
                  <Sparkles className="w-4 h-4" />
                  Generate Content
                </>
              )}
            </button>
          </div>
        </div>

        {/* Output */}
        <div className="card">
          <div className="flex justify-between items-center mb-6">
            <h3 className="font-semibold text-lg text-primary-900">Generated Content</h3>
            {generatedContent && (
              <button
                onClick={copyToClipboard}
                className="flex items-center gap-2 px-4 py-2 text-primary-700 hover:text-primary-900 hover:bg-primary-50 rounded-md transition-colors"
              >
                <Copy className="w-4 h-4" />
                <span className="text-sm font-medium">Copy</span>
              </button>
            )}
          </div>
>>>>>>> Stashed changes
          
          <div className="flex items-center gap-4 mb-4">
            <div className="inline-flex items-center justify-center w-14 h-14 rounded-lg bg-primary-900 text-white">
              <Icon className="w-7 h-7" />
            </div>
            <div>
              <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900">
                {config.name}
              </h1>
              <p className="text-lg text-primary-600 mt-1">{config.description}</p>
            </div>
          </div>
        </motion.div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Form */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.4, delay: 0.1 }}
            className="card"
          >
            <form onSubmit={handleGenerate} className="space-y-6">
              {config.fields.map((field) => renderField(field))}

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
                    Generate {config.name}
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
                    <p className="text-primary-600 text-sm">Generating your {config.name.toLowerCase()}...</p>
                  </div>
                </div>
              ) : generatedContent ? (
                <MarkdownRenderer content={generatedContent} />
              ) : (
                <div className="flex items-center justify-center h-full">
                  <div className="text-center">
                    <Icon className="w-16 h-16 text-primary-200 mx-auto mb-4" />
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
