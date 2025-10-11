import { useState, useEffect } from 'react'
import { contentAPI } from '../services/api'
import DashboardLayout from '../components/DashboardLayout'
import toast from 'react-hot-toast'
import { FiCopy, FiTrash2 } from 'react-icons/fi'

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
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">Content History</h1>
        <p className="text-gray-600">View and manage your generated content</p>
      </div>

      {loading ? (
        <div className="text-center py-12">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
        </div>
      ) : content.length === 0 ? (
        <div className="card text-center py-12">
          <p className="text-gray-500 text-lg">No content generated yet</p>
          <p className="text-gray-400 mt-2">Start creating content to see it here</p>
        </div>
      ) : (
        <div className="space-y-6">
          {content.map((item) => (
            <div key={item.id} className="card">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="font-bold text-lg">{item.prompt}</h3>
                  <p className="text-sm text-gray-500">
                    {new Date(item.createdAt).toLocaleString()}
                  </p>
                </div>
                <div className="flex gap-2">
                  <button
                    onClick={() => copyContent(item.content)}
                    className="p-2 text-primary-600 hover:bg-primary-50 rounded-lg transition-colors"
                    title="Copy content"
                  >
                    <FiCopy />
                  </button>
                  <button
                    onClick={() => deleteContent(item.id)}
                    className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
                    title="Delete content"
                  >
                    <FiTrash2 />
                  </button>
                </div>
              </div>
              <div className="bg-gray-50 rounded-lg p-4 max-h-40 overflow-y-auto">
                <p className="text-gray-700 whitespace-pre-wrap">{item.content}</p>
              </div>
            </div>
          ))}
        </div>
      )}
    </DashboardLayout>
  )
}

export default History
