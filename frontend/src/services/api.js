import axios from 'axios'
import { auth } from '../config/firebase'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Create axios instance with default config
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add auth token to requests
api.interceptors.request.use(async (config) => {
  try {
    // Get Firebase ID token
    const user = auth.currentUser
    if (user) {
      const token = await user.getIdToken()
      config.headers.Authorization = `Bearer ${token}`
    }
  } catch (error) {
    console.error('Error getting Firebase token:', error)
  }
  return config
})

// Add response interceptor to handle auth errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401 || error.response?.status === 403) {
      // Token might be expired or invalid
      console.error('Authentication failed. Please log in again.')
      // Firebase will handle the redirect via AuthContext
      auth.signOut()
    }
    return Promise.reject(error)
  }
)

// Auth API
export const authAPI = {
  getProfile: () => api.get('/api/auth/me'),
  verifyToken: () => api.get('/api/auth/verify'),
}

// Content API
export const contentAPI = {
  generate: (data) => api.post('/api/content/generate', data),
  getHistory: () => api.get('/api/content/history'),
  getById: (id) => api.get(`/api/content/${id}`),
  delete: (id) => api.delete(`/api/content/${id}`),
}

// Templates API
export const templatesAPI = {
  getAll: () => api.get('/api/templates'),
  getById: (id) => api.get(`/api/templates/${id}`),
}

// Brand Voice API
export const brandVoiceAPI = {
  get: () => api.get('/api/brand-voice'),
  create: (data) => api.post('/api/brand-voice', data),
  update: (data) => api.put('/api/brand-voice', data),
}

// Campaigns API
export const campaignsAPI = {
  generate: (data) => api.post('/api/campaigns/generate', data),
  getAll: () => api.get('/api/campaigns'),
  getById: (id) => api.get(`/api/campaigns/${id}`),
  delete: (id) => api.delete(`/api/campaigns/${id}`),
}

// Image Generation API
export const imageAPI = {
  generate: (data) => api.post('/api/images/generate', data),
  getHistory: () => api.get('/api/images/history'),
  getById: (id) => api.get(`/api/images/${id}`),
  delete: (id) => api.delete(`/api/images/${id}`),
}

// Add alias for consistency
export const imagesAPI = imageAPI

// Market Research API
export const marketResearchAPI = {
  analyze: (data) => api.post('/api/market-research/analyze', data),
  getHistory: () => api.get('/api/market-research/history'),
}

// Influencer Outreach API
export const influencerAPI = {
  search: (data) => api.post('/api/influencer/search', data),
  generate: (data) => api.post('/api/influencer/generate', data),
  getHistory: () => api.get('/api/influencer/history'),
}

// Add alias for consistency
export const influencerOutreachAPI = influencerAPI

// Sponsorship API (alias for events/sponsorship)
export const sponsorshipAPI = {
  analyze: (data) => api.post('/api/sponsorship/analyze', data),
  getHistory: () => api.get('/api/sponsorship/history'),
}

// Video Generator API
export const videoGeneratorAPI = {
  generate: (data) => api.post('/api/video-generator/generate-video', data),
  getById: (id) => api.get(`/api/video-generator/${id}`),
}

export default api
