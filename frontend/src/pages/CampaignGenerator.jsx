import { useState, useEffect, useRef } from 'react'
import DashboardLayout from '../components/DashboardLayout'
import { motion } from 'framer-motion'
import { Sparkles, Copy, Download, Workflow, ZoomIn, ZoomOut, Save, Image as ImageIcon, RefreshCw } from 'lucide-react'
import toast from 'react-hot-toast'
import api from '../services/api'
import mermaid from 'mermaid'
import MarkdownRenderer from '../components/MarkdownRenderer'

// Initialize Mermaid with better styling
mermaid.initialize({
  startOnLoad: false,
  theme: 'base',
  themeVariables: {
    primaryColor: '#1a1a1a',
    primaryTextColor: '#fff',
    primaryBorderColor: '#1a1a1a',
    lineColor: '#94a3b8',
    secondaryColor: '#f1f5f9',
    tertiaryColor: '#e2e8f0',
    fontSize: '16px'
  },
  securityLevel: 'loose',
  fontFamily: 'Inter, system-ui, sans-serif',
  flowchart: {
    htmlLabels: true,
    curve: 'basis',
    padding: 30,
    nodeSpacing: 100,
    rankSpacing: 120,
    diagramPadding: 40
  }
})

const CampaignGenerator = () => {
  const [loading, setLoading] = useState(false)
  const [visualsLoading, setVisualsLoading] = useState(false)
  const [saving, setSaving] = useState(false)
  const [campaignData, setCampaignData] = useState(null)
  const [visualAssets, setVisualAssets] = useState(null)
  const [prompt, setPrompt] = useState('')
  const [zoomLevel, setZoomLevel] = useState(1)
  const [isSaved, setIsSaved] = useState(false)
  const mermaidRef = useRef(null)
  const containerRef = useRef(null)

  const campaignTypes = [
    'Product Launch',
    'Brand Awareness',
    'Lead Generation',
    'Sales Campaign',
    'Content Marketing',
    'Social Media Campaign',
    'Email Marketing Series',
    'Seasonal/Holiday Campaign',
    'Rebranding Campaign',
    'Event Promotion'
  ]

  const examplePrompts = [
    'Launch a new SaaS product for project management targeting small businesses',
    'Build brand awareness for an eco-friendly fashion brand targeting millennials',
    'Generate leads for a B2B consulting service in the healthcare industry',
    'Create a Black Friday sale campaign for an e-commerce electronics store',
    'Promote a new fitness app with a 30-day challenge campaign'
  ]

  useEffect(() => {
    if (campaignData?.flowchart && mermaidRef.current) {
      const renderDiagram = async () => {
        try {
          // Extract the mermaid code from the flowchart
          let mermaidCode = campaignData.flowchart
            .replace(/```mermaid\n?/g, '')
            .replace(/```/g, '')
            .trim()
          
          // Make graph horizontal (LR = Left to Right)
          if (mermaidCode.includes('graph TD')) {
            mermaidCode = mermaidCode.replace('graph TD', 'graph LR')
          } else if (mermaidCode.includes('graph TB')) {
            mermaidCode = mermaidCode.replace('graph TB', 'graph LR')
          } else if (!mermaidCode.includes('graph LR')) {
            mermaidCode = 'graph LR\n' + mermaidCode.split('\n').slice(1).join('\n')
          }
          
          // Clear previous diagram
          mermaidRef.current.innerHTML = ''
          
          // Generate unique ID
          const id = `mermaid-${Date.now()}`
          
          // Render the diagram
          const { svg } = await mermaid.render(id, mermaidCode)
          mermaidRef.current.innerHTML = svg
          
          // Apply initial zoom
          const svgElement = mermaidRef.current.querySelector('svg')
          if (svgElement) {
            svgElement.style.maxWidth = 'none'
            svgElement.style.height = 'auto'
          }
        } catch (error) {
          console.error('Mermaid rendering error:', error)
          mermaidRef.current.innerHTML = '<p class="text-red-500 text-sm">Error rendering diagram</p>'
        }
      }
      
      renderDiagram()
    }
  }, [campaignData])

  // Apply zoom to SVG
  useEffect(() => {
    if (mermaidRef.current) {
      const svgElement = mermaidRef.current.querySelector('svg')
      if (svgElement) {
        svgElement.style.transform = `scale(${zoomLevel})`
        svgElement.style.transformOrigin = 'top left'
      }
    }
  }, [zoomLevel])

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!prompt) {
      toast.error('Please describe your campaign')
      return
    }

    setLoading(true)
    setIsSaved(false)
    try {
      const response = await api.post('/api/campaigns/generate', { prompt })
      setCampaignData(response.data)
      toast.success('Campaign generated successfully!')
      setZoomLevel(0.8)
      setIsSaved(true)
    } catch (error) {
      console.error('Campaign generation error:', error)
      toast.error(error.response?.data?.detail || 'Failed to generate campaign')
    } finally {
      setLoading(false)
    }
  }

  const handleGenerateVisuals = async () => {
    if (!campaignData) {
      toast.error('Generate campaign first')
      return
    }

    setVisualsLoading(true)
    try {
      const response = await api.post('/api/images/generate-campaign-visuals', {
        campaign_brief: prompt,
        campaign_name: campaignData.campaign_name,
        brand_tone: 'professional',
        target_audience: 'general audience',
        num_images: 9,
        aspect_ratio: '1:1'
      })
      
      setVisualAssets(response.data)
      toast.success(`Generated ${response.data.total_images} visual assets!`)
    } catch (error) {
      console.error('Visual generation error:', error)
      toast.error('Failed to generate visual assets')
    } finally {
      setVisualsLoading(false)
    }
  }

  const handleRegenerateAsset = async (assetType, index) => {
    toast.info('Regenerating asset...')
    // Implement regeneration logic
  }

  const handleSave = async () => {
    if (!campaignData) {
      toast.error('No campaign to save')
      return
    }

    if (isSaved) {
      toast.info('Campaign already saved!')
      return
    }

    setSaving(true)
    try {
      // The campaign is already saved in the backend when generated
      // This is just for manual re-save if needed
      await api.post('/api/campaigns/generate', { prompt })
      setIsSaved(true)
      toast.success('Campaign saved to history!')
    } catch (error) {
      console.error('Failed to save campaign:', error)
      toast.error('Failed to save campaign')
    } finally {
      setSaving(false)
    }
  }

  const handleCopy = (content) => {
    navigator.clipboard.writeText(content)
    toast.success('Content copied to clipboard!')
  }

  const handleDownload = () => {
    if (!campaignData) return
    
    const content = `# ${campaignData.campaign_name}

${campaignData.overview}

## Strategy
${campaignData.strategy}

## Campaign Timeline
${campaignData.timeline}

## Key Touchpoints
${campaignData.touchpoints}

## Content Assets
${campaignData.content_assets}

## Success Metrics
${campaignData.metrics}
`
    const blob = new Blob([content], { type: 'text/markdown' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `campaign-${Date.now()}.md`
    a.click()
    toast.success('Campaign downloaded!')
  }

  const handleZoomIn = () => {
    setZoomLevel(prev => Math.min(prev + 0.2, 2))
  }

  const handleZoomOut = () => {
    setZoomLevel(prev => Math.max(prev - 0.2, 0.4))
  }

  const handleResetZoom = () => {
    setZoomLevel(0.8)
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
              <Workflow className="w-7 h-7" />
            </div>
            <div>
              <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900">
                Generate Content
              </h1>
              <p className="text-lg text-primary-600 mt-1">
                Create AI-powered content
              </p>
            </div>
          </div>
        </motion.div>

        {/* Input Section - Centered */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.4, delay: 0.1 }}
          className="max-w-4xl mx-auto mb-12"
        >
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            {/* Example Prompts */}
            <div className="card">
              <h3 className="text-sm font-semibold text-primary-900 mb-3">Example Prompts</h3>
              <div className="space-y-2">
                {examplePrompts.slice(0, 3).map((example, index) => (
                  <button
                    key={index}
                    onClick={() => setPrompt(example)}
                    className="w-full text-left px-4 py-3 text-sm bg-primary-50 hover:bg-primary-100 text-primary-700 rounded-lg transition-colors"
                  >
                    {example}
                  </button>
                ))}
              </div>
            </div>

            {/* Campaign Types */}
            <div className="card">
              <h3 className="text-sm font-semibold text-primary-900 mb-3">Campaign Types</h3>
              <div className="flex flex-wrap gap-2">
                {campaignTypes.map((type) => (
                  <button
                    key={type}
                    onClick={() => setPrompt(`Create a ${type} campaign for `)}
                    className="px-3 py-1.5 text-xs bg-primary-50 hover:bg-primary-100 text-primary-700 rounded-full transition-colors"
                  >
                    {type}
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Input Form */}
          <div className="card">
            <form onSubmit={handleGenerate} className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-primary-900 mb-2">
                  Your Prompt
                </label>
                <textarea
                  value={prompt}
                  onChange={(e) => setPrompt(e.target.value)}
                  placeholder="Describe what content you want to generate..."
                  rows={6}
                  className="input-field resize-none"
                  required
                />
                <p className="text-xs text-primary-500 mt-2">
                  Be specific about your goals, target audience, industry, and desired outcomes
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
                    Generating Campaign...
                  </span>
                ) : (
                  <span className="flex items-center justify-center">
                    <Sparkles className="w-5 h-5 mr-2" />
                    Generate Content
                  </span>
                )}
              </button>
            </form>
          </div>
        </motion.div>

        {/* Output Section */}
        {loading ? (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="card py-32"
          >
            <div className="text-center">
              <div className="animate-spin rounded-full h-16 w-16 border-2 border-primary-900 border-t-transparent mx-auto mb-8"></div>
              <p className="text-primary-600 text-lg font-medium">Creating your campaign strategy...</p>
              <p className="text-primary-500 text-sm mt-2">This may take a moment</p>
            </div>
          </motion.div>
        ) : campaignData ? (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="space-y-8"
          >
            {/* Action Buttons */}
            <div className="flex justify-between items-center">
              <button
                onClick={handleGenerateVisuals}
                disabled={visualsLoading}
                className="inline-flex items-center px-6 py-3 text-sm font-medium bg-gradient-to-r from-purple-600 to-pink-600 hover:from-purple-700 hover:to-pink-700 text-white rounded-lg transition-all shadow-lg disabled:opacity-50"
              >
                {visualsLoading ? (
                  <>
                    <div className="animate-spin rounded-full h-4 w-4 border-2 border-white border-t-transparent mr-2"></div>
                    Generating Visuals...
                  </>
                ) : (
                  <>
                    <ImageIcon className="w-4 h-4 mr-2" />
                    Generate Visual Assets
                  </>
                )}
              </button>

              <div className="flex gap-3">
                <button
                  onClick={handleSave}
                  disabled={saving || isSaved}
                  className={`inline-flex items-center px-6 py-3 text-sm font-medium rounded-lg transition-colors shadow-sm ${
                    isSaved 
                      ? 'bg-green-50 text-green-700 border border-green-200'
                      : 'bg-primary-900 hover:bg-primary-800 text-white'
                  }`}
                >
                  <Save className="w-4 h-4 mr-2" />
                  {saving ? 'Saving...' : isSaved ? 'Saved ✓' : 'Save'}
                </button>
                <button onClick={() => handleCopy(JSON.stringify(campaignData, null, 2))} className="btn-secondary">
                  <Copy className="w-4 h-4 mr-2" />
                  Copy
                </button>
                <button onClick={handleDownload} className="btn-secondary">
                  <Download className="w-4 h-4 mr-2" />
                  Download
                </button>
              </div>
            </div>

            {/* Visual Assets Section */}
            {visualAssets && (
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                className="card p-8"
              >
                <h3 className="text-2xl font-semibold text-primary-900 mb-6">Visual Identity</h3>
                
                {/* Mood Board */}
                <div className="mb-8">
                  <h4 className="text-lg font-semibold text-primary-900 mb-4">Mood Board</h4>
                  <div className="grid grid-cols-2 gap-4">
                    {visualAssets.mood_board.map((asset, index) => (
                      <div key={index} className="relative group">
                        <div className="aspect-square bg-gradient-to-br from-purple-100 to-pink-100 rounded-lg flex items-center justify-center">
                          <ImageIcon className="w-16 h-16 text-primary-400" />
                        </div>
                        <button
                          onClick={() => handleRegenerateAsset('mood_board', index)}
                          className="absolute top-2 right-2 p-2 bg-white rounded-lg shadow-lg opacity-0 group-hover:opacity-100 transition-opacity"
                        >
                          <RefreshCw className="w-4 h-4" />
                        </button>
                        <p className="text-xs text-primary-500 mt-2 line-clamp-2">{asset.prompt.substring(0, 100)}...</p>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Hero Images */}
                <div className="mb-8">
                  <h4 className="text-lg font-semibold text-primary-900 mb-4">Hero Images</h4>
                  <div className="grid grid-cols-2 gap-4">
                    {visualAssets.hero_images.map((asset, index) => (
                      <div key={index} className="relative group">
                        <div className="aspect-video bg-gradient-to-br from-blue-100 to-indigo-100 rounded-lg flex items-center justify-center">
                          <ImageIcon className="w-16 h-16 text-primary-400" />
                        </div>
                        <button
                          onClick={() => handleRegenerateAsset('hero', index)}
                          className="absolute top-2 right-2 p-2 bg-white rounded-lg shadow-lg opacity-0 group-hover:opacity-100 transition-opacity"
                        >
                          <RefreshCw className="w-4 h-4" />
                        </button>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Social Assets */}
                <div className="mb-8">
                  <h4 className="text-lg font-semibold text-primary-900 mb-4">Social Media Posts</h4>
                  <div className="grid grid-cols-3 gap-4">
                    {visualAssets.social_assets.map((asset, index) => (
                      <div key={index} className="relative group">
                        <div className="aspect-square bg-gradient-to-br from-green-100 to-teal-100 rounded-lg flex items-center justify-center">
                          <ImageIcon className="w-12 h-12 text-primary-400" />
                        </div>
                        <button
                          onClick={() => handleRegenerateAsset('social', index)}
                          className="absolute top-2 right-2 p-2 bg-white rounded-lg shadow-lg opacity-0 group-hover:opacity-100 transition-opacity"
                        >
                          <RefreshCw className="w-4 h-4" />
                        </button>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Story Assets */}
                <div>
                  <h4 className="text-lg font-semibold text-primary-900 mb-4">Story Format</h4>
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                    {visualAssets.story_assets.map((asset, index) => (
                      <div key={index} className="relative group">
                        <div className="aspect-[9/16] bg-gradient-to-br from-orange-100 to-red-100 rounded-lg flex items-center justify-center">
                          <ImageIcon className="w-10 h-10 text-primary-400" />
                        </div>
                        <button
                          onClick={() => handleRegenerateAsset('story', index)}
                          className="absolute top-2 right-2 p-2 bg-white rounded-lg shadow-lg opacity-0 group-hover:opacity-100 transition-opacity"
                        >
                          <RefreshCw className="w-4 h-4" />
                        </button>
                      </div>
                    ))}
                  </div>
                </div>
              </motion.div>
            )}

            {/* Campaign Overview - Hero Section */}
            <div className="relative overflow-hidden rounded-2xl bg-gradient-to-br from-primary-900 via-primary-800 to-primary-900 p-12 text-white shadow-xl">
              <div className="absolute inset-0 bg-grid-white/[0.05] bg-[size:20px_20px]"></div>
              <div className="relative">
                <h2 className="text-4xl md:text-5xl font-bold mb-6">
                  {campaignData.campaign_name}
                </h2>
                <p className="text-xl text-white/90 leading-relaxed max-w-4xl">
                  {campaignData.overview}
                </p>
              </div>
            </div>

            {/* Campaign Flow Diagram - Full Width with Zoom Controls */}
            {campaignData.flowchart && (
              <div className="card p-12">
                <div className="flex items-center justify-between mb-8">
                  <h3 className="text-3xl font-semibold text-primary-900">Campaign Flow</h3>
                  <div className="flex items-center gap-3">
                    <span className="text-sm text-primary-600">
                      Zoom: {Math.round(zoomLevel * 100)}%
                    </span>
                    <div className="flex gap-2">
                      <button
                        onClick={handleZoomOut}
                        className="p-2 bg-primary-50 hover:bg-primary-100 rounded-lg transition-colors"
                        title="Zoom Out"
                      >
                        <ZoomOut className="w-4 h-4 text-primary-900" />
                      </button>
                      <button
                        onClick={handleResetZoom}
                        className="px-3 py-2 bg-primary-50 hover:bg-primary-100 rounded-lg transition-colors text-xs font-medium text-primary-900"
                      >
                        Reset
                      </button>
                      <button
                        onClick={handleZoomIn}
                        className="p-2 bg-primary-50 hover:bg-primary-100 rounded-lg transition-colors"
                        title="Zoom In"
                      >
                        <ZoomIn className="w-4 h-4 text-primary-900" />
                      </button>
                    </div>
                  </div>
                </div>
                <div 
                  ref={containerRef}
                  className="bg-gradient-to-br from-primary-50/50 to-primary-100/30 rounded-xl p-10 overflow-auto border border-primary-100"
                  style={{ maxHeight: '600px' }}
                >
                  <div 
                    ref={mermaidRef}
                    className="inline-block min-w-full"
                    style={{ 
                      transition: 'transform 0.2s ease-in-out',
                      minHeight: '400px'
                    }}
                  />
                </div>
                <p className="text-xs text-primary-500 mt-4 text-center">
                  Use zoom controls to adjust diagram size • Scroll to pan
                </p>
              </div>
            )}

            {/* Content Grid - 2 Columns with better spacing */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              {/* Strategy */}
              <div className="card p-10 hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-3 mb-6">
                  <div className="w-2 h-8 bg-primary-900 rounded-full"></div>
                  <h3 className="text-2xl font-semibold text-primary-900">Strategy</h3>
                </div>
                <div className="prose prose-sm max-w-none text-primary-700 leading-relaxed">
                  <MarkdownRenderer content={campaignData.strategy} />
                </div>
              </div>

              {/* Timeline */}
              <div className="card p-10 hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-3 mb-6">
                  <div className="w-2 h-8 bg-primary-900 rounded-full"></div>
                  <h3 className="text-2xl font-semibold text-primary-900">Timeline</h3>
                </div>
                <div className="prose prose-sm max-w-none text-primary-700 leading-relaxed">
                  <MarkdownRenderer content={campaignData.timeline} />
                </div>
              </div>

              {/* Touchpoints */}
              <div className="card p-10 hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-3 mb-6">
                  <div className="w-2 h-8 bg-primary-900 rounded-full"></div>
                  <h3 className="text-2xl font-semibold text-primary-900">Key Touchpoints</h3>
                </div>
                <div className="prose prose-sm max-w-none text-primary-700 leading-relaxed">
                  <MarkdownRenderer content={campaignData.touchpoints} />
                </div>
              </div>

              {/* Content Assets */}
              <div className="card p-10 hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-3 mb-6">
                  <div className="w-2 h-8 bg-primary-900 rounded-full"></div>
                  <h3 className="text-2xl font-semibold text-primary-900">Content Assets</h3>
                </div>
                <div className="prose prose-sm max-w-none text-primary-700 leading-relaxed">
                  <MarkdownRenderer content={campaignData.content_assets} />
                </div>
              </div>
            </div>

            {/* Success Metrics - Full Width */}
            <div className="card p-12 hover:shadow-lg transition-shadow">
              <div className="flex items-center gap-3 mb-8">
                <div className="w-2 h-10 bg-primary-900 rounded-full"></div>
                <h3 className="text-3xl font-semibold text-primary-900">Success Metrics</h3>
              </div>
              <div className="prose prose-base max-w-none text-primary-700 leading-relaxed">
                <MarkdownRenderer content={campaignData.metrics} />
              </div>
            </div>
          </motion.div>
        ) : (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="card py-32"
          >
            <div className="text-center">
              <Sparkles className="w-20 h-20 text-primary-200 mx-auto mb-6" />
              <p className="text-primary-400 text-lg">Generated content will appear here...</p>
              <p className="text-primary-400 text-sm mt-2">Fill in your prompt above and click Generate Content</p>
            </div>
          </motion.div>
        )}
      </div>
    </DashboardLayout>
  )
}

export default CampaignGenerator