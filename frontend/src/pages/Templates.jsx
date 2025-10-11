import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { templatesAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'
import { FileText, Mail, MessageSquare, Package } from 'lucide-react'

const Templates = () => {
  const [templates, setTemplates] = useState([])
  const [categories, setCategories] = useState([])
  const [selectedCategory, setSelectedCategory] = useState('all')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTemplates()
  }, [selectedCategory])

  const fetchTemplates = async () => {
    try {
      setLoading(true)
      const response = await templatesAPI.getAll(selectedCategory === 'all' ? null : selectedCategory)
      setTemplates(response.data.templates)
      setCategories(['all', ...response.data.categories])
    } catch (error) {
      toast.error('Failed to load templates')
    } finally {
      setLoading(false)
    }
  }

  // Map icon strings to actual icon components
  const getIcon = (iconString) => {
    const iconMap = {
      '📝': <FileText className="w-5 h-5" />,
      '✉️': <Mail className="w-5 h-5" />,
      '💬': <MessageSquare className="w-5 h-5" />,
      '📦': <Package className="w-5 h-5" />,
    }
    return iconMap[iconString] || <FileText className="w-5 h-5" />
  }

  return (
    <DashboardLayout>
      <div className="mb-12">
        <h1 className="text-3xl font-semibold tracking-tight mb-2 text-primary-900">Content Templates</h1>
        <p className="text-primary-600">Choose from 50+ professionally designed templates</p>
      </div>

      {/* Category Filter */}
      <div className="mb-10 flex flex-wrap gap-2">
        {categories.map((category) => (
          <button
            key={category}
            onClick={() => setSelectedCategory(category)}
            className={`px-5 py-2.5 rounded-md font-medium text-sm transition-all ${
              selectedCategory === category
                ? 'bg-primary-900 text-white'
                : 'bg-white text-primary-700 border border-primary-200 hover:bg-primary-50'
            }`}
          >
            {category === 'all' ? 'All Templates' : category}
          </button>
        ))}
      </div>

      {/* Templates Grid */}
      {loading ? (
        <div className="text-center py-20">
          <div className="animate-spin rounded-full h-10 w-10 border-2 border-primary-900 border-t-transparent mx-auto"></div>
        </div>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {templates.map((template) => (
            <Link
              key={template.id}
              to={`/generate/${template.id}`}
              className="card-hover group"
            >
              <div className="inline-flex items-center justify-center w-10 h-10 rounded-md bg-primary-900 text-white mb-6 group-hover:bg-primary-800 transition-colors">
                {getIcon(template.icon)}
              </div>
              <h3 className="font-semibold text-lg mb-2 text-primary-900">{template.name}</h3>
              <p className="text-primary-600 text-sm mb-6 leading-relaxed">{template.description}</p>
              <div className="inline-block px-3 py-1 bg-primary-100 text-primary-900 rounded-md text-xs font-medium">
                {template.category}
              </div>
            </Link>
          ))}
        </div>
      )}
    </DashboardLayout>
  )
}

export default Templates
