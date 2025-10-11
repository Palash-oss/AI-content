import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { templatesAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'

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

  return (
    <DashboardLayout>
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">Content Templates</h1>
        <p className="text-gray-600">Choose from 50+ professionally designed templates</p>
      </div>

      {/* Category Filter */}
      <div className="mb-8 flex flex-wrap gap-3">
        {categories.map((category) => (
          <button
            key={category}
            onClick={() => setSelectedCategory(category)}
            className={`px-6 py-2 rounded-lg font-semibold transition-all ${
              selectedCategory === category
                ? 'bg-primary-600 text-white shadow-lg'
                : 'bg-white text-gray-700 hover:bg-gray-50'
            }`}
          >
            {category === 'all' ? 'All Templates' : category}
          </button>
        ))}
      </div>

      {/* Templates Grid */}
      {loading ? (
        <div className="text-center py-12">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
        </div>
      ) : (
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {templates.map((template) => (
            <Link
              key={template.id}
              to={`/generate/${template.id}`}
              className="card hover:scale-105 transition-transform"
            >
              <div className="text-4xl mb-4">{template.icon}</div>
              <h3 className="font-bold text-xl mb-2">{template.name}</h3>
              <p className="text-gray-600 mb-4">{template.description}</p>
              <div className="inline-block px-3 py-1 bg-primary-50 text-primary-600 rounded-full text-sm font-semibold">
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
