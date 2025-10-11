import { useState, useEffect } from 'react'
import { brandAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'

const BrandVoice = () => {
  const [formData, setFormData] = useState({
    tone: '',
    style: '',
    messaging: '',
    audience: '',
    keywords: ''
  })
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetchBrandVoice()
  }, [])

  const fetchBrandVoice = async () => {
    try {
      const response = await brandAPI.getBrandVoice()
      if (response.data.brandVoice) {
        setFormData(response.data.brandVoice)
      }
    } catch (error) {
      // Brand voice not set yet
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      setLoading(true)
      await brandAPI.saveBrandVoice(formData)
      toast.success('Brand voice saved successfully!')
    } catch (error) {
      toast.error('Failed to save brand voice')
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e) => {
    setFormData(prev => ({ ...prev, [e.target.name]: e.target.value }))
  }

  return (
    <DashboardLayout>
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">Brand Voice</h1>
        <p className="text-gray-600">Define your brand's unique voice and tone</p>
      </div>

      <div className="grid lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2">
          <form onSubmit={handleSubmit} className="card">
            <div className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Brand Tone <span className="text-red-500">*</span>
                </label>
                <input
                  type="text"
                  name="tone"
                  value={formData.tone}
                  onChange={handleChange}
                  className="input-field"
                  placeholder="e.g., Professional, Friendly, Conversational"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Writing Style <span className="text-red-500">*</span>
                </label>
                <input
                  type="text"
                  name="style"
                  value={formData.style}
                  onChange={handleChange}
                  className="input-field"
                  placeholder="e.g., Clear and concise, Detailed and informative"
                  required
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Key Messaging
                </label>
                <textarea
                  name="messaging"
                  value={formData.messaging}
                  onChange={handleChange}
                  className="input-field"
                  rows={4}
                  placeholder="What key messages should your content convey?"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Target Audience
                </label>
                <input
                  type="text"
                  name="audience"
                  value={formData.audience}
                  onChange={handleChange}
                  className="input-field"
                  placeholder="e.g., B2B marketers, tech-savvy consumers"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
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
              </div>

              <button
                type="submit"
                disabled={loading}
                className="w-full btn-primary disabled:opacity-50"
              >
                {loading ? 'Saving...' : 'Save Brand Voice'}
              </button>
            </div>
          </form>
        </div>

        <div>
          <div className="card bg-primary-50">
            <h3 className="font-bold text-lg mb-4">💡 Tips</h3>
            <ul className="space-y-3 text-sm text-gray-700">
              <li className="flex items-start">
                <span className="mr-2">•</span>
                <span>Be specific about your brand's personality</span>
              </li>
              <li className="flex items-start">
                <span className="mr-2">•</span>
                <span>Include examples of how you want to sound</span>
              </li>
              <li className="flex items-start">
                <span className="mr-2">•</span>
                <span>Define your target audience clearly</span>
              </li>
              <li className="flex items-start">
                <span className="mr-2">•</span>
                <span>List keywords that represent your brand</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default BrandVoice
