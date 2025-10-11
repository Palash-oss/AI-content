import { useState, useEffect } from 'react'
import { contentAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import MarkdownRenderer from '../components/MarkdownRenderer'
import toast from 'react-hot-toast'
import { Copy, Trash2, FileText, Calendar, Tag } from 'lucide-react'
import { motion } from 'framer-motion'

const History = () => {
  const [content, setContent] = useState([])
  const [loading, setLoading] = useState(true)
  const [expandedId, setExpandedId] = useState(null)

  useEffect(() => {
    fetchHistory()
  }, [])

  const fetchHistory = async () => {
    try {
      setLoading(true)
      const response = await contentAPI.getHistory()
      setContent(response.data.content)
    } catch (error) {
      console.error('History fetch error:', error)
      toast.error('Failed to load history')
    } finally {
      setLoading(false)
    }
  }

  const copyContent = (text) => {
    navigator.clipboard.writeText(text)
    toast.success('Copied to clipboard!')
  }

  const deleteContent = async (id) => {
    if (!confirm('Are you sure you want to delete this content?')) return

    try {
      await contentAPI.delete(id)
      setContent(prev => prev.filter(c => c.id !== id))
      toast.success('Content deleted')
    } catch (error) {
      toast.error('Failed to delete content')
    }
  }

  const formatDate = (dateString) => {
    const date = new Date(dateString)
    return date.toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    })
  }

  return (
    <DashboardLayout>
      <motion.div
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
        className="mb-12"
      >
        <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900 mb-3">
          Content History
        </h1>
        <p className="text-lg text-primary-600">View and manage your generated content</p>
      </motion.div>

      {loading ? (
        <div className="flex items-center justify-center py-20">
          <div className="animate-spin rounded-full h-12 w-12 border-2 border-primary-900 border-t-transparent"></div>
        </div>
      ) : content.length === 0 ? (
        <motion.div
          initial={{ opacity: 0, scale: 0.95 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.3 }}
          className="card text-center py-20"
        >
          <FileText className="w-16 h-16 text-primary-200 mx-auto mb-6" />
          <p className="text-xl font-medium text-primary-900 mb-2">No content generated yet</p>
          <p className="text-primary-600 mb-8">Start creating content to see it here</p>
          <a href="/generate" className="btn-primary inline-block">
            Generate Content
          </a>
        </motion.div>
      ) : (
        <div className="space-y-4">
          {content.map((item, index) => (
            <motion.div
              key={item.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.05 }}
              className="card"
            >
              <div className="flex justify-between items-start mb-6">
                <div className="flex-1">
                  <div className="flex items-center gap-3 mb-2">
                    <span className="inline-flex items-center px-3 py-1 rounded-full text-xs font-medium bg-primary-100 text-primary-900">
                      <Tag className="w-3 h-3 mr-1" />
                      {item.template}
                    </span>
                    <span className="inline-flex items-center text-xs text-primary-500">
                      <Calendar className="w-3 h-3 mr-1" />
                      {formatDate(item.created_at)}
                    </span>
                  </div>
                  <h3 className="font-semibold text-lg text-primary-900 mb-1">{item.topic}</h3>
                </div>
                <div className="flex gap-2">
                  <button
                    onClick={() => copyContent(item.content)}
                    className="p-2.5 text-primary-700 hover:bg-primary-50 rounded-lg transition-colors"
                    title="Copy content"
                  >
                    <Copy className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => deleteContent(item.id)}
                    className="p-2.5 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
                    title="Delete content"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>

              <div className="relative">
                <div
                  className={`bg-white border border-primary-100 rounded-lg p-6 overflow-hidden transition-all ${
                    expandedId === item.id ? 'max-h-none' : 'max-h-40'
                  }`}
                >
                  <MarkdownRenderer content={item.content} />
                </div>
                {expandedId !== item.id && (
                  <div className="absolute bottom-0 left-0 right-0 h-20 bg-gradient-to-t from-white to-transparent pointer-events-none" />
                )}
              </div>

              <button
                onClick={() => setExpandedId(expandedId === item.id ? null : item.id)}
                className="mt-4 text-sm font-medium text-primary-900 hover:text-primary-700 transition-colors"
              >
                {expandedId === item.id ? 'Show less' : 'Read more'}
              </button>
            </motion.div>
          ))}
        </div>
      )}
    </DashboardLayout>
  )
}

export default History
