import { useState, useEffect } from 'react'
import { contentAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'
import { Copy, Trash2 } from 'lucide-react'

const History = () => {
  const [content, setContent] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchHistory()
  }, [])

  const fetchHistory = async () => {
    try {
      setLoading(true)
      const response = await contentAPI.getHistory()
      setContent(response.data.content)
    } catch (error) {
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

  return (
    <DashboardLayout>
      <div className="mb-12">
        <h1 className="text-3xl font-semibold tracking-tight mb-2 text-primary-900">Content History</h1>
        <p className="text-primary-600">View and manage your generated content</p>
      </div>

      {loading ? (
        <div className="text-center py-20">
          <div className="animate-spin rounded-full h-10 w-10 border-2 border-primary-900 border-t-transparent mx-auto"></div>
        </div>
      ) : content.length === 0 ? (
        <div className="card text-center py-16">
          <p className="text-primary-700 text-lg font-medium mb-2">No content generated yet</p>
          <p className="text-primary-500">Start creating content to see it here</p>
        </div>
      ) : (
        <div className="space-y-4">
          {content.map((item) => (
            <div key={item.id} className="card">
              <div className="flex justify-between items-start mb-6">
                <div>
                  <h3 className="font-semibold text-lg text-primary-900 mb-1">{item.prompt}</h3>
                  <p className="text-sm text-primary-500">
                    {new Date(item.createdAt).toLocaleString()}
                  </p>
                </div>
                <div className="flex gap-2">
                  <button
                    onClick={() => copyContent(item.content)}
                    className="p-2 text-primary-700 hover:bg-primary-50 rounded-md transition-colors"
                    title="Copy content"
                  >
                    <Copy className="w-4 h-4" />
                  </button>
                  <button
                    onClick={() => deleteContent(item.id)}
                    className="p-2 text-red-600 hover:bg-red-50 rounded-md transition-colors"
                    title="Delete content"
                  >
                    <Trash2 className="w-4 h-4" />
                  </button>
                </div>
              </div>
              <div className="bg-primary-50 border border-primary-100 rounded-md p-5 max-h-40 overflow-y-auto">
                <p className="text-primary-900 text-sm whitespace-pre-wrap leading-relaxed">{item.content}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </DashboardLayout>
  )
}

export default History
