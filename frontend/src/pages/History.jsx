import { useState, useEffect, useRef } from 'react'
import DashboardLayout from '../components/DashboardLayout'
import { motion } from 'framer-motion'
import { Clock, FileText, Trash2, Copy, Download, Search, Filter, Workflow, ChevronDown, ChevronUp } from 'lucide-react'
import toast from 'react-hot-toast'
import api from '../services/api'
import MarkdownRenderer from '../components/MarkdownRenderer'
import mermaid from 'mermaid'

// Initialize Mermaid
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
    fontSize: '14px'
  },
  securityLevel: 'loose',
  fontFamily: 'Inter, system-ui, sans-serif',
  flowchart: {
    htmlLabels: true,
    curve: 'basis',
    padding: 20,
    nodeSpacing: 80,
    rankSpacing: 100
  }
})

const History = () => {
  const [history, setHistory] = useState([])
  const [loading, setLoading] = useState(true)
  const [searchTerm, setSearchTerm] = useState('')
  const [filterType, setFilterType] = useState('all')
  const [expandedItems, setExpandedItems] = useState({})
  const mermaidRefs = useRef({})

  useEffect(() => {
    fetchHistory()
  }, [])

  useEffect(() => {
    // Render all visible Mermaid diagrams
    Object.keys(expandedItems).forEach(itemId => {
      if (expandedItems[itemId] && mermaidRefs.current[itemId]) {
        renderMermaid(itemId)
      }
    })
  }, [expandedItems, history])

  const renderMermaid = async (itemId) => {
    const item = history.find(h => h._id === itemId)
    if (!item || !item.flowchart || !mermaidRefs.current[itemId]) return

    try {
      let mermaidCode = item.flowchart
        .replace(/```mermaid\n?/g, '')
        .replace(/```/g, '')
        .trim()

      if (mermaidCode.includes('graph TD')) {
        mermaidCode = mermaidCode.replace('graph TD', 'graph LR')
      }

      mermaidRefs.current[itemId].innerHTML = ''
      const id = `mermaid-${itemId}-${Date.now()}`
      const { svg } = await mermaid.render(id, mermaidCode)
      mermaidRefs.current[itemId].innerHTML = svg
    } catch (error) {
      console.error('Mermaid rendering error:', error)
    }
  }

  const fetchHistory = async () => {
    try {
      const response = await api.get('/api/content/history')
      console.log('History response:', response.data)
      
      const historyData = Array.isArray(response.data) 
        ? response.data 
        : Array.isArray(response.data.content)
        ? response.data.content
        : response.data.history || []
      
      console.log('Parsed history data:', historyData)
      
      if (historyData.length > 0) {
        console.log('First history item:', historyData[0])
        console.log('Item keys:', Object.keys(historyData[0]))
      }
      
      setHistory(historyData)
    } catch (error) {
      console.error('Failed to fetch history:', error)
      toast.error('Failed to load history')
      setHistory([])
    } finally {
      setLoading(false)
    }
  }

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this item?')) return

    try {
      console.log('Deleting content with ID:', id)
      await api.delete(`/api/content/${id}`)
      setHistory(history.filter(item => item._id !== id))
      toast.success('Deleted successfully')
    } catch (error) {
      console.error('Failed to delete:', error)
      toast.error(error.response?.data?.detail || 'Failed to delete item')
    }
  }

  const handleCopy = (content) => {
    navigator.clipboard.writeText(content)
    toast.success('Copied to clipboard!')
  }

  const handleDownload = (item) => {
    let content = ''
    let filename = ''

    if (item.type === 'campaign') {
      content = `# ${item.campaign_name}

${item.overview}

## Strategy
${item.strategy}

## Timeline
${item.timeline}

## Key Touchpoints
${item.touchpoints}

## Content Assets
${item.content_assets}

## Success Metrics
${item.metrics}
`
      filename = `campaign-${item.campaign_name.replace(/\s+/g, '-').toLowerCase()}-${Date.now()}.md`
    } else {
      content = item.content
      filename = `content-${item.template}-${Date.now()}.md`
    }

    const blob = new Blob([content], { type: 'text/markdown' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = filename
    a.click()
    toast.success('Downloaded!')
  }

  const toggleExpand = (itemId) => {
    setExpandedItems(prev => ({
      ...prev,
      [itemId]: !prev[itemId]
    }))
  }

  const filteredHistory = Array.isArray(history) ? history.filter(item => {
    const isCampaign = item.campaign_name || item.flowchart || item.strategy
    const itemType = isCampaign ? 'campaign' : 'content'
    
    const matchesSearch = isCampaign
      ? (item.campaign_name?.toLowerCase().includes(searchTerm.toLowerCase()) ||
         item.prompt?.toLowerCase().includes(searchTerm.toLowerCase()))
      : (item.topic?.toLowerCase().includes(searchTerm.toLowerCase()) ||
         item.template?.toLowerCase().includes(searchTerm.toLowerCase()))
    
    const matchesFilter = filterType === 'all' || 
      (filterType === 'campaign' && isCampaign) ||
      (filterType === 'content' && !isCampaign)
    
    return matchesSearch && matchesFilter
  }) : []

  const getItemIcon = (item) => {
    const isCampaign = item.type === 'campaign' || item.campaign_name || item.flowchart
    return isCampaign ? Workflow : FileText
  }

  const getItemTitle = (item) => {
    const isCampaign = item.type === 'campaign' || item.campaign_name || item.flowchart
    
    if (isCampaign) {
      return item.campaign_name || item.prompt?.substring(0, 50) + '...' || 'Untitled Campaign'
    }
    return item.topic || 'Untitled Content'
  }

  const getItemSubtitle = (item) => {
    const isCampaign = item.type === 'campaign' || item.campaign_name || item.flowchart
    
    if (isCampaign) {
      return item.prompt || 'Campaign generation'
    }
    return `${item.template || 'Content'} • ${item.tone || 'professional'} tone`
  }

  return (
    <DashboardLayout>
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.3 }}
          className="mb-8"
        >
          <div className="flex items-center gap-4 mb-6">
            <div className="inline-flex items-center justify-center w-14 h-14 rounded-lg bg-primary-900 text-white">
              <Clock className="w-7 h-7" />
            </div>
            <div>
              <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900">
                History
              </h1>
              <p className="text-lg text-primary-600 mt-1">
                View and manage your generated content
              </p>
            </div>
          </div>

          {/* Search and Filter */}
          <div className="flex flex-col sm:flex-row gap-4">
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-primary-400" />
              <input
                type="text"
                placeholder="Search history..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-3 border border-primary-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-900 focus:border-transparent"
              />
            </div>
            <div className="relative">
              <Filter className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-primary-400" />
              <select
                value={filterType}
                onChange={(e) => setFilterType(e.target.value)}
                className="pl-10 pr-10 py-3 border border-primary-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-900 focus:border-transparent bg-white appearance-none cursor-pointer"
              >
                <option value="all">All Types</option>
                <option value="campaign">Campaigns</option>
                <option value="content">Content</option>
              </select>
            </div>
          </div>
        </motion.div>

        {/* History List */}
        {filteredHistory.length === 0 ? (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="card py-20 text-center"
          >
            <Clock className="w-16 h-16 text-primary-200 mx-auto mb-4" />
            <p className="text-primary-600 text-lg">
              {searchTerm || filterType !== 'all' ? 'No results found' : 'No history yet'}
            </p>
            <p className="text-primary-400 text-sm mt-2">
              {searchTerm || filterType !== 'all' ? 'Try different filters' : 'Start generating content to see it here'}
            </p>
          </motion.div>
        ) : (
          <div className="space-y-4">
            {filteredHistory.map((item, index) => {
              const Icon = getItemIcon(item)
              const isExpanded = expandedItems[item._id]
              const isCampaign = item.type === 'campaign' || item.campaign_name || item.flowchart

              return (
                <motion.div
                  key={item._id}
                  initial={{ opacity: 0, y: 20 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.3, delay: index * 0.05 }}
                  className="card hover:shadow-lg transition-shadow"
                >
                  {/* Header */}
                  <div className="flex items-start justify-between gap-4 mb-4">
                    <div className="flex items-start gap-4 flex-1 min-w-0">
                      <div className="inline-flex items-center justify-center w-10 h-10 rounded-lg bg-primary-50 text-primary-900 flex-shrink-0">
                        <Icon className="w-5 h-5" />
                      </div>
                      <div className="flex-1 min-w-0">
                        <h3 className="text-lg font-semibold text-primary-900 mb-1 truncate">
                          {getItemTitle(item)}
                        </h3>
                        <p className="text-sm text-primary-600 mb-2 line-clamp-2 break-words">
                          {getItemSubtitle(item)}
                        </p>
                        <div className="flex items-center gap-3 flex-wrap">
                          <span className="inline-flex items-center px-2 py-1 text-xs font-medium bg-primary-100 text-primary-700 rounded-full">
                            {isCampaign ? '📊 Campaign' : '📝 Content'}
                          </span>
                          <p className="text-xs text-primary-400">
                            {new Date(item.created_at).toLocaleString()}
                          </p>
                        </div>
                      </div>
                    </div>

                    {/* Actions */}
                    <div className="flex items-center gap-2 flex-shrink-0">
                      <button
                        onClick={() => toggleExpand(item._id)}
                        className="p-2 text-primary-600 hover:bg-primary-50 rounded-lg transition-colors"
                        title={isExpanded ? "Collapse" : "Expand"}
                      >
                        {isExpanded ? <ChevronUp className="w-5 h-5" /> : <ChevronDown className="w-5 h-5" />}
                      </button>
                      <button
                        onClick={() => handleCopy(isCampaign ? (item.full_content || JSON.stringify(item, null, 2)) : item.content)}
                        className="p-2 text-primary-600 hover:bg-primary-50 rounded-lg transition-colors"
                        title="Copy"
                      >
                        <Copy className="w-5 h-5" />
                      </button>
                      <button
                        onClick={() => handleDownload(item)}
                        className="p-2 text-primary-600 hover:bg-primary-50 rounded-lg transition-colors"
                        title="Download"
                      >
                        <Download className="w-5 h-5" />
                      </button>
                      <button
                        onClick={() => handleDelete(item._id)}
                        className="p-2 text-red-600 hover:bg-red-50 rounded-lg transition-colors"
                        title="Delete"
                      >
                        <Trash2 className="w-5 h-5" />
                      </button>
                    </div>
                  </div>

                  {/* Expanded Content */}
                  {isExpanded && (
                    <motion.div
                      initial={{ opacity: 0, height: 0 }}
                      animate={{ opacity: 1, height: 'auto' }}
                      exit={{ opacity: 0, height: 0 }}
                      className="pt-4 border-t border-primary-100"
                    >
                      {isCampaign ? (
                        <div className="space-y-6">
                          {/* Overview */}
                          {item.overview && (
                            <div className="overflow-hidden">
                              <h4 className="font-semibold text-primary-900 mb-2">Overview</h4>
                              <p className="text-sm text-primary-700 break-words">{item.overview}</p>
                            </div>
                          )}

                          {/* Flowchart */}
                          {item.flowchart && (
                            <div className="overflow-hidden">
                              <h4 className="font-semibold text-primary-900 mb-3">Campaign Flow</h4>
                              <div className="bg-primary-50/50 rounded-lg p-4 sm:p-6 overflow-x-auto">
                                <div 
                                  ref={el => {
                                    if (el) mermaidRefs.current[item._id] = el
                                  }}
                                  className="flex justify-center min-w-max"
                                  style={{ minHeight: '200px' }}
                                />
                              </div>
                            </div>
                          )}

                          {/* Strategy & Timeline in Grid */}
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                            {item.strategy && (
                              <div className="overflow-hidden">
                                <h4 className="font-semibold text-primary-900 mb-2">Strategy</h4>
                                <div className="prose prose-sm max-w-none overflow-x-auto">
                                  <MarkdownRenderer content={item.strategy} />
                                </div>
                              </div>
                            )}
                            {item.timeline && (
                              <div className="overflow-hidden">
                                <h4 className="font-semibold text-primary-900 mb-2">Timeline</h4>
                                <div className="prose prose-sm max-w-none overflow-x-auto">
                                  <MarkdownRenderer content={item.timeline} />
                                </div>
                              </div>
                            )}
                          </div>

                          {/* Touchpoints & Assets */}
                          {(item.touchpoints || item.content_assets) && (
                            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                              {item.touchpoints && (
                                <div className="overflow-hidden">
                                  <h4 className="font-semibold text-primary-900 mb-2">Key Touchpoints</h4>
                                  <div className="prose prose-sm max-w-none overflow-x-auto">
                                    <MarkdownRenderer content={item.touchpoints} />
                                  </div>
                                </div>
                              )}
                              {item.content_assets && (
                                <div className="overflow-hidden">
                                  <h4 className="font-semibold text-primary-900 mb-2">Content Assets</h4>
                                  <div className="prose prose-sm max-w-none overflow-x-auto">
                                    <MarkdownRenderer content={item.content_assets} />
                                  </div>
                                </div>
                              )}
                            </div>
                          )}

                          {/* Metrics */}
                          {item.metrics && (
                            <div className="overflow-hidden">
                              <h4 className="font-semibold text-primary-900 mb-2">Success Metrics</h4>
                              <div className="prose prose-sm max-w-none overflow-x-auto">
                                <MarkdownRenderer content={item.metrics} />
                              </div>
                            </div>
                          )}
                        </div>
                      ) : (
                        <div className="prose prose-sm max-w-none overflow-x-auto">
                          <MarkdownRenderer content={item.content || 'No content available'} />
                        </div>
                      )}
                    </motion.div>
                  )}
                </motion.div>
              )
            })}
          </div>
        )}
      </div>
    </DashboardLayout>
  )
}

export default History
