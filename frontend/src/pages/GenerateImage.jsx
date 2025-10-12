import { useState, useEffect } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'
import DashboardLayout from '../components/DashboardLayout'
import { motion } from 'framer-motion'
import { Image as ImageIcon, Sparkles, Download, Copy, RefreshCw, ArrowLeft } from 'lucide-react'
import toast from 'react-hot-toast'
import { imageAPI } from '../services/api'

const GenerateImage = () => {
  const location = useLocation()
  const navigate = useNavigate()
  const [prompt, setPrompt] = useState('')
  const [imageUrl, setImageUrl] = useState(null)
  const [loading, setLoading] = useState(false)
  const [selectedCategory, setSelectedCategory] = useState('')
  
  // Check if coming from campaign generator - use location.state directly
  const campaignData = location.state

  useEffect(() => {
    console.log('=== GenerateImage Component Mounted ===')
    console.log('Full location object:', location)
    console.log('Location state:', location.state)
    console.log('campaignData variable:', campaignData)
    
    // Check all the conditions
    console.log('fromCampaign?', location.state?.fromCampaign)
    console.log('suggestedPrompt?', location.state?.suggestedPrompt)
    console.log('campaignName?', location.state?.campaignName)
    
    // If coming from campaign generator, pre-fill the prompt
    if (location.state?.fromCampaign) {
      console.log('✅ Coming from campaign generator')
      
      if (location.state?.suggestedPrompt) {
        console.log('✅ Has suggested prompt, setting it now...')
        console.log('Prompt value:', location.state.suggestedPrompt)
        
        // Force set the prompt
        setPrompt(location.state.suggestedPrompt)
        
        // Verify it was set
        setTimeout(() => {
          console.log('Prompt state after setting:', prompt)
        }, 100)
        
        toast.success(`Visual prompt loaded for "${location.state.campaignName}"`, {
          duration: 4000
        })
      } else {
        console.log('❌ No suggested prompt found')
      }
    } else {
      console.log('❌ Not coming from campaign generator')
    }
  }, [location])

  console.log('Current prompt value in render:', prompt)

  const imageCategories = [
    'Social Media Post',
    'Blog Header',
    'Advertisement',
    'Product Photo',
    'Brand Identity',
    'Infographic',
    'Email Campaign',
    'Website Hero'
  ]

  const examplePrompts = [
    'Professional product photography of a modern smartwatch on a minimalist white desk with soft natural lighting, high-end commercial style',
    'Dynamic social media post featuring vibrant gradient background with geometric shapes, modern and eye-catching, perfect for Instagram',
    'Hero banner image for a tech startup website, futuristic digital workspace with holographic interfaces, professional and innovative',
    'Email marketing header with warm welcoming atmosphere, cozy coffee shop aesthetic with natural lighting and plants',
    'Brand identity mood board featuring elegant minimalist design, neutral color palette with gold accents, luxury aesthetic',
    'Blog article featured image showing creative workspace with laptop, notebook, and coffee, inspiring and professional atmosphere'
  ]

  const stylePresets = [
    { name: 'Professional', desc: 'Clean, polished, business-appropriate' },
    { name: 'Minimalist', desc: 'Simple, elegant, plenty of white space' },
    { name: 'Vibrant', desc: 'Bold colors, energetic, eye-catching' },
    { name: 'Natural', desc: 'Organic, earthy tones, authentic feel' },
    { name: 'Luxury', desc: 'Premium, sophisticated, high-end' },
    { name: 'Modern', desc: 'Contemporary, sleek, cutting-edge' }
  ]

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!prompt) {
      toast.error('Please enter a prompt')
      return
    }

    setLoading(true)
    try {
      const response = await imageAPI.generate({ prompt })
      setImageUrl(response.data.image_url)
      toast.success('Image generated successfully!')
    } catch (error) {
      console.error('Image generation error:', error)
      toast.error(error.response?.data?.detail || 'Failed to generate image')
    } finally {
      setLoading(false)
    }
  }

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(imageUrl)
      toast.success('Image URL copied to clipboard!')
    } catch (error) {
      toast.error('Failed to copy URL')
    }
  }

  const handleDownload = () => {
    const link = document.createElement('a')
    link.href = imageUrl
    link.download = `generated-image-${Date.now()}.png`
    link.click()
    toast.success('Image downloaded!')
  }

  const handleRegenerate = () => {
    handleGenerate({ preventDefault: () => {} })
  }

  const applyStylePreset = (style) => {
    const styleText = `, ${style.desc}`
    if (!prompt.includes(styleText)) {
      setPrompt(prompt + styleText)
    }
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
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center gap-4">
              <div className="inline-flex items-center justify-center w-14 h-14 rounded-lg bg-primary-900 text-white">
                <ImageIcon className="w-7 h-7" />
              </div>
              <div>
                <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900">
                  Generate Visuals
                </h1>
                <p className="text-lg text-primary-600 mt-1">
                  {location.state?.fromCampaign 
                    ? `Creating visuals for "${location.state.campaignName}"`
                    : 'Create AI-powered images for your content'
                  }
                </p>
              </div>
            </div>
            {location.state?.fromCampaign && (
              <button
                onClick={() => navigate('/campaign-generator')}
                className="inline-flex items-center px-4 py-2 text-sm font-medium bg-primary-50 hover:bg-primary-100 text-primary-900 rounded-lg transition-colors"
              >
                <ArrowLeft className="w-4 h-4 mr-2" />
                Back to Campaign
              </button>
            )}
          </div>

          {/* Campaign Context Card */}
          {location.state?.fromCampaign && (
            <motion.div
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.4, delay: 0.1 }}
              className="card bg-primary-50 border-primary-200"
            >
              <div className="flex items-start gap-4">
                <div className="flex-shrink-0 w-10 h-10 bg-primary-900 rounded-lg flex items-center justify-center">
                  <Sparkles className="w-5 h-5 text-white" />
                </div>
                <div className="flex-1">
                  <h3 className="font-semibold text-primary-900 mb-1">Campaign Context</h3>
                  <p className="text-sm text-primary-700 mb-2">{location.state.campaignOverview}</p>
                  <p className="text-xs text-primary-600">
                    A visual prompt has been automatically generated based on your campaign. You can edit it below.
                  </p>
                </div>
              </div>
            </motion.div>
          )}
        </motion.div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Left Column - Input */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.4, delay: 0.1 }}
            className="space-y-6"
          >
            {/* Main Form */}
            <div className="card">
              <form onSubmit={handleGenerate} className="space-y-6">
                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    Image Description <span className="text-red-500">*</span>
                  </label>
                  <textarea
                    value={prompt}
                    onChange={(e) => {
                      console.log('Textarea onChange:', e.target.value)
                      setPrompt(e.target.value)
                    }}
                    placeholder="Describe the image you want to create in detail..."
                    rows={10}
                    className="input-field resize-none"
                    required
                  />
                  <p className="text-xs text-primary-500 mt-2">
                    Be specific about style, colors, composition, and mood for best results
                  </p>
                </div>

                <div>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    Image Category (Optional)
                  </label>
                  <select
                    value={selectedCategory}
                    onChange={(e) => setSelectedCategory(e.target.value)}
                    className="input-field"
                  >
                    <option value="">Select a category...</option>
                    {imageCategories.map((category) => (
                      <option key={category} value={category}>
                        {category}
                      </option>
                    ))}
                  </select>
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
                      Generating Image...
                    </span>
                  ) : (
                    <span className="flex items-center justify-center">
                      <Sparkles className="w-5 h-5 mr-2" />
                      Generate Image
                    </span>
                  )}
                </button>
              </form>
            </div>

            {/* Style Presets */}
            <div className="card">
              <h3 className="text-sm font-semibold text-primary-900 mb-3">Style Presets</h3>
              <div className="grid grid-cols-2 gap-3">
                {stylePresets.map((style) => (
                  <button
                    key={style.name}
                    onClick={() => applyStylePreset(style)}
                    className="text-left px-4 py-3 bg-primary-50 hover:bg-primary-100 rounded-lg transition-colors"
                  >
                    <div className="font-medium text-sm text-primary-900">{style.name}</div>
                    <div className="text-xs text-primary-600 mt-1">{style.desc}</div>
                  </button>
                ))}
              </div>
            </div>

            {/* Example Prompts */}
            {!location.state?.fromCampaign && (
              <div className="card">
                <h3 className="text-sm font-semibold text-primary-900 mb-3">Example Prompts</h3>
                <div className="space-y-2">
                  {examplePrompts.slice(0, 3).map((example, index) => (
                    <button
                      key={index}
                      onClick={() => setPrompt(example)}
                      className="w-full text-left px-4 py-3 text-sm bg-primary-50 hover:bg-primary-100 text-primary-700 rounded-lg transition-colors"
                    >
                      {example.substring(0, 80)}...
                    </button>
                  ))}
                </div>
              </div>
            )}
          </motion.div>

          {/* Right Column - Output */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.4, delay: 0.2 }}
            className="card flex flex-col"
          >
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-lg font-semibold text-primary-900">Generated Image</h2>
              {imageUrl && (
                <div className="flex gap-2">
                  <button
                    onClick={handleRegenerate}
                    className="inline-flex items-center px-4 py-2 text-sm font-medium bg-primary-50 hover:bg-primary-100 text-primary-900 rounded-lg transition-colors"
                  >
                    <RefreshCw className="w-4 h-4 mr-2" />
                    Regenerate
                  </button>
                  <button
                    onClick={handleCopy}
                    className="inline-flex items-center px-4 py-2 text-sm font-medium bg-primary-50 hover:bg-primary-100 text-primary-900 rounded-lg transition-colors"
                  >
                    <Copy className="w-4 h-4 mr-2" />
                    Copy URL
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

            <div className="flex-1 min-h-[600px] flex items-center justify-center border-2 border-dashed border-primary-200 rounded-lg bg-primary-50/50">
              {loading ? (
                <div className="text-center">
                  <div className="animate-spin rounded-full h-12 w-12 border-2 border-primary-900 border-t-transparent mx-auto mb-6"></div>
                  <p className="text-primary-600 text-sm">Creating your image...</p>
                </div>
              ) : imageUrl ? (
                <div className="w-full h-full p-4">
                  <img
                    src={imageUrl}
                    alt="Generated visual"
                    className="w-full h-full object-contain rounded-lg"
                  />
                </div>
              ) : (
                <div className="text-center">
                  <ImageIcon className="w-16 h-16 text-primary-200 mx-auto mb-4" />
                  <p className="text-primary-400 text-sm">Your generated image will appear here</p>
                  {location.state?.fromCampaign && (
                    <p className="text-primary-400 text-xs mt-2">
                      Ready to create visuals for your campaign
                    </p>
                  )}
                </div>
              )}
            </div>
          </motion.div>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default GenerateImage