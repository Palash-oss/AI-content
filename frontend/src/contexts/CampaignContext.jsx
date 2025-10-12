import { createContext, useContext, useState, useEffect } from 'react'
import toast from 'react-hot-toast'

const CampaignContext = createContext(null)

export const useCampaign = () => {
  const context = useContext(CampaignContext)
  if (!context) {
    throw new Error('useCampaign must be used within CampaignProvider')
  }
  return context
}

export const CampaignProvider = ({ children }) => {
  const [activeCampaign, setActiveCampaign] = useState(null)
  const [isAutoFillEnabled, setIsAutoFillEnabled] = useState(false)

  // Load from localStorage on mount
  useEffect(() => {
    const savedCampaign = localStorage.getItem('activeCampaign')
    const savedAutoFill = localStorage.getItem('autoFillEnabled')
    
    if (savedCampaign) {
      setActiveCampaign(JSON.parse(savedCampaign))
    }
    if (savedAutoFill) {
      setIsAutoFillEnabled(JSON.parse(savedAutoFill))
    }
  }, [])

  // Save to localStorage when changed
  useEffect(() => {
    if (activeCampaign) {
      localStorage.setItem('activeCampaign', JSON.stringify(activeCampaign))
    } else {
      localStorage.removeItem('activeCampaign')
    }
  }, [activeCampaign])

  useEffect(() => {
    localStorage.setItem('autoFillEnabled', JSON.stringify(isAutoFillEnabled))
  }, [isAutoFillEnabled])

  const setActiveCampaignData = (data) => {
    setActiveCampaign(data)
    toast.success('Campaign set as active!')
  }

  const clearActiveCampaign = () => {
    setActiveCampaign(null)
    setIsAutoFillEnabled(false)
    localStorage.removeItem('activeCampaign')
    localStorage.removeItem('autoFillEnabled')
    toast.success('Active campaign cleared')
  }

  const toggleAutoFill = () => {
    setIsAutoFillEnabled(prev => !prev)
    toast.success(isAutoFillEnabled ? 'Auto-fill disabled' : 'Auto-fill enabled')
  }

  const getAutoFillData = () => {
    if (!activeCampaign || !isAutoFillEnabled) return null

    return {
      // Common fields that can auto-fill
      topic: activeCampaign.campaign_name,
      campaign_name: activeCampaign.campaign_name,
      overview: activeCampaign.overview,
      strategy: activeCampaign.strategy,
      target_audience: extractTargetAudience(activeCampaign.strategy),
      industry: extractIndustry(activeCampaign.overview),
      tone: 'professional',
      additional_context: `Campaign: ${activeCampaign.campaign_name}\n\nOverview: ${activeCampaign.overview}`,
      // For video generation
      campaignContext: activeCampaign.overview,
      // For influencer outreach
      campaign_details: `${activeCampaign.overview}\n\nStrategy: ${activeCampaign.strategy}`,
      // For market research
      brand_name: activeCampaign.campaign_name,
      product_description: activeCampaign.overview
    }
  }

  // Helper functions to extract data
  const extractTargetAudience = (text) => {
    const match = text?.match(/target audience:?\s*([^.\n]+)/i)
    return match ? match[1].trim() : ''
  }

  const extractIndustry = (text) => {
    const industries = ['technology', 'healthcare', 'finance', 'retail', 'education', 'entertainment']
    const lowerText = text?.toLowerCase() || ''
    return industries.find(ind => lowerText.includes(ind)) || ''
  }

  const value = {
    activeCampaign,
    isAutoFillEnabled,
    setActiveCampaignData,
    clearActiveCampaign,
    toggleAutoFill,
    getAutoFillData
  }

  return (
    <CampaignContext.Provider value={value}>
      {children}
    </CampaignContext.Provider>
  )
}