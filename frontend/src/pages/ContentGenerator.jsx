import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { contentAPI, templatesAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'
import { Copy, Sparkles } from 'lucide-react'

const ContentGenerator = () => {
  const { templateId } = useParams()
  const [template, setTemplate] = useState(null)
  const [formData, setFormData] = useState({})
  const [generatedContent, setGeneratedContent] = useState('')
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    if (templateId) {
      fetchTemplate()
    }
  }, [templateId])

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
  }

  const generateContent = async () => {
    if (template) {
      const required = template.fields.filter(f => f.required)
      const missing = required.filter(f => !formData[f.name])
      if (missing.length > 0) {
        toast.error('Please fill in all required fields')
        return
      }
    }

    try {
      setLoading(true)
      const response = await contentAPI.generate({
        templateType: templateId,
        inputs: formData
      })
      console.log('API Response:', response.data)
      
      // Extract content from response
      const content = response.data.content || ''
      console.log('Extracted content length:', content.length)
      
      if (!content) {
        toast.error('No content was generated')
        console.error('Empty content in response:', response.data)
        return
      }
      
      setGeneratedContent(content)
      toast.success('Content generated successfully!')
    } catch (error) {
      console.error('Generation error:', error)
      console.error('Error response:', error.response?.data)
      toast.error(error.response?.data?.detail || error.response?.data?.error || 'Failed to generate content')
    } finally {
      setLoading(false)
    }
  }

  const copyToClipboard = () => {
    navigator.clipboard.writeText(generatedContent)
    toast.success('Copied to clipboard!')
  }

  const renderField = (field) => {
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
            <option value="">Select {field.label}</option>
            {field.options.map(opt => (
              <option key={opt} value={opt}>{opt}</option>
            ))}
          </select>
        )
      default:
        return <input {...commonProps} type={field.type || 'text'} placeholder={field.label} />
    }
  }

  return (
    <DashboardLayout>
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
              template.fields.map(field => (
                <div key={field.name}>
                  <label className="block text-sm font-medium text-primary-900 mb-2">
                    {field.label} {field.required && <span className="text-red-500">*</span>}
                  </label>
                  {renderField(field)}
                </div>
              ))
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
          
          {generatedContent ? (
            <div className="bg-primary-50 border border-primary-100 rounded-md p-6 min-h-[400px] whitespace-pre-wrap text-primary-900 text-sm leading-relaxed">
              {generatedContent}
            </div>
          ) : (
            <div className="bg-primary-50 border border-primary-100 rounded-md p-6 min-h-[400px] flex items-center justify-center text-primary-400">
              Generated content will appear here...
            </div>
          )}
        </div>
      </div>
    </DashboardLayout>
  )
}

export default ContentGenerator
