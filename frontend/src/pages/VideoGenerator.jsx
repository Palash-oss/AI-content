import { useState, useEffect } from 'react'
import { toast } from 'react-hot-toast'
import DashboardLayout from '../components/DashboardLayout'
import { videoGeneratorAPI } from '../services/api'
import { Film, Clock, Globe, Palette, Download, CheckCircle2, Circle, Mic } from 'lucide-react'
import { useCampaign } from '../contexts/CampaignContext'
import CampaignAutoFill from '../components/CampaignAutoFill'

const VideoGenerator = () => {
  const [prompt, setPrompt] = useState('')
  const [duration, setDuration] = useState(30)
  const [voiceLanguage, setVoiceLanguage] = useState('en')
  const [voiceAccent, setVoiceAccent] = useState('com')
  const [style, setStyle] = useState('professional')
  const [loading, setLoading] = useState(false)
  const [generatedVideo, setGeneratedVideo] = useState(null)
  const [progress, setProgress] = useState(0)
  const [currentStep, setCurrentStep] = useState('')

  const { getAutoFillData, isAutoFillEnabled, activeCampaign } = useCampaign()

  const steps = [
    { label: 'Analyzing campaign', duration: 3000 },
    { label: 'Creating script', duration: 5000 },
    { label: 'Sourcing visuals', duration: 8000 },
    { label: 'Generating narration', duration: 6000 },
    { label: 'Assembling video', duration: 10000 },
    { label: 'Finalizing', duration: 3000 }
  ]

  const accentOptions = [
    { value: 'com', label: 'US English' },
    { value: 'co.uk', label: 'UK English' },
    { value: 'co.in', label: 'Indian English' },
    { value: 'com.au', label: 'Australian English' },
    { value: 'ca', label: 'Canadian English' }
  ]

  useEffect(() => {
    if (isAutoFillEnabled && activeCampaign) {
      const autoFillData = getAutoFillData()
      if (autoFillData) {
        setPrompt(autoFillData.campaignContext || '')
      }
    }
  }, [isAutoFillEnabled, activeCampaign])

  const handleApplyAutoFill = (data) => {
    setPrompt(data.campaignContext || '')
    toast.success('Campaign data applied!')
  }

  const handleGenerate = async () => {
    if (!prompt.trim()) {
      toast.error('Please enter a campaign description')
      return
    }

    setLoading(true)
    setGeneratedVideo(null)
    setProgress(0)
    setCurrentStep(steps[0].label)

    let currentProgress = 0
    const totalDuration = steps.reduce((sum, step) => sum + step.duration, 0)
    
    steps.forEach((step, index) => {
      setTimeout(() => {
        setCurrentStep(step.label)
        currentProgress += (step.duration / totalDuration) * 100
        setProgress(Math.min(currentProgress, 95))
      }, steps.slice(0, index).reduce((sum, s) => sum + s.duration, 0))
    })
    
    try {
      const response = await videoGeneratorAPI.generate({
        prompt,
        duration,
        voice_language: voiceLanguage,
        voice_accent: voiceAccent,
        style
      })

      console.log('Video generation response:', response)

      // Check if response has data property (axios wraps responses in data)
      const videoData = response.data || response
      
      if (videoData && videoData.video_id && videoData.video_url) {
        setProgress(100)
        setCurrentStep('Complete')
        setGeneratedVideo(videoData)
        toast.success('Video generated successfully')
      } else {
        console.error('Invalid response structure:', response)
        console.error('Video data:', videoData)
        throw new Error('Invalid response from server')
      }
    } catch (error) {
      console.error('Error generating video:', error)
      const errorMessage = error.response?.data?.detail || error.message || 'Failed to generate video'
      toast.error(errorMessage)
      setGeneratedVideo(null)
    } finally {
      setLoading(false)
      setTimeout(() => {
        setProgress(0)
        setCurrentStep('')
      }, 1000)
    }
  }

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-12">
          <h1 className="text-3xl font-light tracking-tight text-gray-900 mb-3">
            Video Generator
          </h1>
          <p className="text-gray-500 text-sm font-light">
            Create professional marketing videos with AI-powered narration and visuals
          </p>
        </div>

        <CampaignAutoFill onApplyAutoFill={handleApplyAutoFill} />

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Input Section */}
          <div className="space-y-6">
            <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
              <div className="space-y-6">
                {/* Campaign Description */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-3">
                    Campaign Description
                  </label>
                  <textarea
                    value={prompt}
                    onChange={(e) => setPrompt(e.target.value)}
                    placeholder="Describe your marketing campaign in detail..."
                    className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent resize-none transition-all text-sm font-light placeholder:text-gray-400"
                    rows={6}
                    disabled={loading}
                  />
                </div>

                {/* Duration */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-3 flex items-center gap-2">
                    <Clock className="w-4 h-4" />
                    Duration
                  </label>
                  <div className="relative">
                    <input
                      type="number"
                      value={duration}
                      onChange={(e) => setDuration(Number(e.target.value))}
                      min="15"
                      max="60"
                      className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent transition-all text-sm font-light"
                      disabled={loading}
                    />
                    <span className="absolute right-4 top-1/2 -translate-y-1/2 text-sm text-gray-400">
                      seconds
                    </span>
                  </div>
                </div>

                {/* Voice Language */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-3 flex items-center gap-2">
                    <Globe className="w-4 h-4" />
                    Voice Language
                  </label>
                  <select
                    value={voiceLanguage}
                    onChange={(e) => setVoiceLanguage(e.target.value)}
                    className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent transition-all text-sm font-light appearance-none bg-white"
                    disabled={loading}
                  >
                    <option value="en">English</option>
                    <option value="es">Spanish</option>
                    <option value="fr">French</option>
                    <option value="de">German</option>
                    <option value="it">Italian</option>
                  </select>
                </div>

                {/* Voice Accent */}
                {voiceLanguage === 'en' && (
                  <div>
                    <label className="block text-sm font-medium text-gray-700 mb-3 flex items-center gap-2">
                      <Mic className="w-4 h-4" />
                      Voice Accent
                    </label>
                    <select
                      value={voiceAccent}
                      onChange={(e) => setVoiceAccent(e.target.value)}
                      className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent transition-all text-sm font-light appearance-none bg-white"
                      disabled={loading}
                    >
                      {accentOptions.map(option => (
                        <option key={option.value} value={option.value}>
                          {option.label}
                        </option>
                      ))}
                    </select>
                  </div>
                )}

                {/* Style */}
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-3 flex items-center gap-2">
                    <Palette className="w-4 h-4" />
                    Style
                  </label>
                  <select
                    value={style}
                    onChange={(e) => setStyle(e.target.value)}
                    className="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-gray-900 focus:border-transparent transition-all text-sm font-light appearance-none bg-white"
                    disabled={loading}
                  >
                    <option value="professional">Professional</option>
                    <option value="casual">Casual</option>
                    <option value="energetic">Energetic</option>
                    <option value="minimal">Minimal</option>
                  </select>
                </div>

                {/* Generate Button */}
                <button
                  onClick={handleGenerate}
                  disabled={loading}
                  className="w-full px-6 py-4 bg-gray-900 text-white rounded-xl hover:bg-gray-800 disabled:bg-gray-300 disabled:cursor-not-allowed transition-all text-sm font-medium tracking-wide"
                >
                  {loading ? 'Generating...' : 'Generate Video'}
                </button>
              </div>
            </div>
          </div>

          {/* Preview Section */}
          <div className="space-y-6">
            {loading && (
              <div className="bg-white rounded-2xl border border-gray-200 p-8 shadow-sm">
                <div className="flex flex-col items-center justify-center space-y-8">
                  {/* Progress Circle */}
                  <div className="relative w-24 h-24">
                    <svg className="transform -rotate-90 w-24 h-24">
                      <circle
                        cx="48"
                        cy="48"
                        r="44"
                        stroke="currentColor"
                        strokeWidth="4"
                        fill="none"
                        className="text-gray-200"
                      />
                      <circle
                        cx="48"
                        cy="48"
                        r="44"
                        stroke="currentColor"
                        strokeWidth="4"
                        fill="none"
                        strokeDasharray={276.46}
                        strokeDashoffset={276.46 - (276.46 * progress) / 100}
                        className="text-gray-900 transition-all duration-500"
                      />
                    </svg>
                    <div className="absolute inset-0 flex items-center justify-center">
                      <span className="text-sm font-medium text-gray-900">
                        {Math.round(progress)}%
                      </span>
                    </div>
                  </div>
                  
                  {/* Current Step */}
                  <div className="text-center">
                    <p className="text-base font-medium text-gray-900 mb-2">
                      {currentStep}
                    </p>
                    <p className="text-sm text-gray-500 font-light">
                      This usually takes 30-60 seconds
                    </p>
                  </div>

                  {/* Step Indicators */}
                  <div className="w-full space-y-3 pt-4">
                    {steps.map((step, index) => {
                      const stepProgress = (index / steps.length) * 100
                      const isActive = progress >= stepProgress
                      const isComplete = progress > stepProgress + (100 / steps.length)
                      
                      return (
                        <div key={index} className="flex items-center gap-3">
                          {isComplete ? (
                            <CheckCircle2 className="w-5 h-5 text-gray-900 flex-shrink-0" />
                          ) : (
                            <Circle className={`w-5 h-5 flex-shrink-0 ${
                              isActive ? 'text-gray-900' : 'text-gray-300'
                            }`} />
                          )}
                          <span className={`text-sm font-light ${
                            isActive ? 'text-gray-900' : 'text-gray-400'
                          }`}>
                            {step.label}
                          </span>
                        </div>
                      )
                    })}
                  </div>
                </div>
              </div>
            )}

            {generatedVideo && !loading && (
              <div className="bg-white rounded-2xl border border-gray-200 overflow-hidden shadow-sm">
                {/* Video Player */}
                <div className="aspect-video bg-black">
                  <video
                    key={generatedVideo.video_id}
                    controls
                    className="w-full h-full"
                    src={generatedVideo.video_url.startsWith('http') 
                      ? generatedVideo.video_url 
                      : `${import.meta.env.VITE_API_URL || 'http://localhost:8000'}${generatedVideo.video_url}`
                    }
                    type="video/mp4"
                  >
                    Your browser does not support the video tag.
                  </video>
                </div>

                {/* Video Details */}
                <div className="p-8 space-y-6">
                  {/* Download Button */}
                  <a
                    href={generatedVideo.video_url.startsWith('http') 
                      ? generatedVideo.video_url 
                      : `${import.meta.env.VITE_API_URL || 'http://localhost:8000'}${generatedVideo.video_url}`
                    }
                    download={`video_${generatedVideo.video_id}.mp4`}
                    className="flex items-center justify-center gap-2 w-full px-6 py-3 bg-gray-900 text-white rounded-xl hover:bg-gray-800 transition-all text-sm font-medium tracking-wide"
                  >
                    <Download className="w-4 h-4" />
                    Download Video
                  </a>

                  {/* Script */}
                  {generatedVideo.script && (
                    <div>
                      <h3 className="text-sm font-medium text-gray-900 mb-4">
                        Script
                      </h3>
                      <div className="bg-gray-50 rounded-xl p-6 space-y-4 max-h-80 overflow-y-auto">
                        {generatedVideo.script.title && (
                          <p className="font-medium text-sm text-gray-900 pb-3 border-b border-gray-200">
                            {generatedVideo.script.title}
                          </p>
                        )}
                        {generatedVideo.script.scenes && generatedVideo.script.scenes.map((scene, index) => (
                          <div key={index} className="flex gap-4">
                            <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gray-900 text-white flex items-center justify-center text-xs font-medium">
                              {index + 1}
                            </div>
                            <div className="flex-1 pt-1">
                              <p className="text-xs text-gray-500 mb-1">
                                {scene.duration.toFixed(1)}s
                              </p>
                              <p className="text-sm text-gray-700 font-light leading-relaxed">
                                {scene.narration}
                              </p>
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}

            {!loading && !generatedVideo && (
              <div className="bg-white rounded-2xl border border-gray-200 p-12 shadow-sm">
                <div className="text-center">
                  <div className="inline-flex items-center justify-center w-16 h-16 rounded-full bg-gray-100 mb-4">
                    <Film className="w-8 h-8 text-gray-400" />
                  </div>
                  <p className="text-sm font-medium text-gray-900 mb-1">
                    No video yet
                  </p>
                  <p className="text-sm text-gray-500 font-light">
                    Configure settings and generate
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

export default VideoGenerator