import { useCampaign } from '../contexts/CampaignContext'
import { motion } from 'framer-motion'
import { Sparkles, X, Edit2, CheckCircle2 } from 'lucide-react'

const CampaignAutoFill = ({ onApplyAutoFill }) => {
  const { activeCampaign, isAutoFillEnabled, toggleAutoFill, clearActiveCampaign, getAutoFillData } = useCampaign()

  if (!activeCampaign) return null

  const handleApply = () => {
    const data = getAutoFillData()
    if (data && onApplyAutoFill) {
      onApplyAutoFill(data)
    }
  }

  return (
    <motion.div
      initial={{ opacity: 0, y: -10 }}
      animate={{ opacity: 1, y: 0 }}
      className="card mb-6 border-2 border-primary-200 bg-gradient-to-r from-primary-50 to-blue-50"
    >
      <div className="flex items-start justify-between gap-4">
        <div className="flex items-start gap-3 flex-1">
          <div className="w-10 h-10 rounded-lg bg-primary-900 flex items-center justify-center flex-shrink-0">
            <Sparkles className="w-5 h-5 text-white" />
          </div>
          
          <div className="flex-1 min-w-0">
            <h3 className="text-sm font-semibold text-primary-900 mb-1">
              Active Campaign: {activeCampaign.campaign_name}
            </h3>
            <p className="text-xs text-primary-600 line-clamp-2 mb-3">
              {activeCampaign.overview}
            </p>

            <div className="flex flex-wrap items-center gap-2">
              <button
                onClick={toggleAutoFill}
                className={`inline-flex items-center gap-2 px-3 py-1.5 rounded-lg text-xs font-medium transition-colors ${
                  isAutoFillEnabled
                    ? 'bg-green-100 text-green-700 border border-green-300'
                    : 'bg-primary-100 text-primary-700 border border-primary-300'
                }`}
              >
                {isAutoFillEnabled ? (
                  <>
                    <CheckCircle2 className="w-3.5 h-3.5" />
                    Auto-fill ON
                  </>
                ) : (
                  <>
                    <Edit2 className="w-3.5 h-3.5" />
                    Auto-fill OFF
                  </>
                )}
              </button>

              {isAutoFillEnabled && onApplyAutoFill && (
                <button
                  onClick={handleApply}
                  className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg text-xs font-medium bg-primary-900 text-white hover:bg-primary-800 transition-colors"
                >
                  Apply Data
                </button>
              )}

              <button
                onClick={clearActiveCampaign}
                className="inline-flex items-center gap-1 px-3 py-1.5 rounded-lg text-xs font-medium bg-red-100 text-red-700 hover:bg-red-200 transition-colors"
              >
                <X className="w-3.5 h-3.5" />
                Clear
              </button>
            </div>
          </div>
        </div>
      </div>
    </motion.div>
  )
}

export default CampaignAutoFill