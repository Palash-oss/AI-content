import { useState, useEffect } from 'react'
import { toast } from 'react-hot-toast'
import DashboardLayout from '../components/DashboardLayout'
import { imagesAPI } from '../services/api'
import { Image as ImageIcon, Download, Sparkles } from 'lucide-react'
import { useCampaign } from '../contexts/CampaignContext'
import CampaignAutoFill from '../components/CampaignAutoFill'

const GenerateImage = () => {
  const [prompt, setPrompt] = useState('')
  const [loading, setLoading] = useState(false)
  const [imageUrl, setImageUrl] = useState(null)

  const { getAutoFillData, isAutoFillEnabled, activeCampaign } = useCampaign()

  useEffect(() => {
    if (isAutoFillEnabled && activeCampaign) {
      const autoFillData = getAutoFillData()
      if (autoFillData) {
        setPrompt(autoFillData.campaignContext || autoFillData.overview || '')
      }
    }
  }, [isAutoFillEnabled, activeCampaign])

  const handleApplyAutoFill = (data) => {
    setPrompt(data.campaignContext || data.overview || '')
    toast.success('Campaign data applied!')
  }

  const handleGenerate = async (e) => {
    e.preventDefault()
    
    if (!prompt.trim()) {
      toast.error('Please enter an image description')
      return
    }

    setLoading(true)
    setImageUrl(null)
    
    try {
      const response = await imagesAPI.generate({ prompt })
      setImageUrl(response.data.image_url)
      toast.success('Image generated successfully!')
    } catch (error) {
      console.error('Image generation error:', error)
      toast.error(error.response?.data?.detail || 'Failed to generate image')
    } finally {
      setLoading(false)
    }
  }

  const handleDownload = () => {
    if (imageUrl) {
      const link = document.createElement('a')
      link.href = imageUrl
      link.download = `generated-image-${Date.now()}.png`
      document.body.appendChild(link)
      link.click()
      document.body.removeChild(link)
      toast.success('Image downloaded!')
    }
  }

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-3xl font-light tracking-tight text-gray-900 mb-3">
            Generate Images
          </h1>
          <p className="text-gray-500 text-sm font-light">
            Create stunning AI-generated images for your campaigns
          </p>
        </div>

        <CampaignAutoFill onApplyAutoFill={handleApplyAutoFill} />

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Section */}
          <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
            <form onSubmit={handleGenerate} className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Image Description
                </label>
                <textarea
                  value={prompt}
                  onChange={(e) => setPrompt(e.target.value)}
                  placeholder="Describe the image you want to generate..."
                  rows={8}
                  className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent resize-none text-sm"
                  required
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
                    Generate Image
                  </>
                )}
              </button>
            </form>
          </div>

          {/* Preview Section */}
          <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
            {loading && (
              <div className="flex items-center justify-center h-96">
                <div className="text-center">
                  <ImageIcon className="w-12 h-12 text-gray-900 animate-pulse mx-auto mb-4" />
                  <p className="text-sm text-gray-600">Generating your image...</p>
                </div>
              </div>
            )}

            {imageUrl && !loading && (
              <div className="space-y-4">
                <img
                  src={imageUrl}
                  alt="Generated"
                  className="w-full rounded-xl"
                />
                <button
                  onClick={handleDownload}
                  className="w-full px-6 py-3 bg-gray-900 text-white rounded-xl hover:bg-gray-800 transition-all text-sm font-medium tracking-wide flex items-center justify-center gap-2"
                >
                  <Download className="w-4 h-4" />
                  Download Image
                </button>
              </div>
            )}

            {!loading && !imageUrl && (
              <div className="flex items-center justify-center h-96">
                <div className="text-center">
                  <ImageIcon className="w-12 h-12 text-gray-300 mx-auto mb-3" />
                  <p className="text-sm text-gray-500">
                    Your generated image will appear here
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

export default GenerateImage