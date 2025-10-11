import axios from 'axios';
import { auth } from '../config/firebase';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add Firebase auth token to requests
api.interceptors.request.use(async (config) => {
  const user = auth.currentUser;
  if (user) {
    const token = await user.getIdToken();
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle response errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401 || error.response?.status === 403) {
      console.error('Authentication error:', error.response?.data);
    }
    return Promise.reject(error);
  }
);

export default api;

// API endpoints
export const contentAPI = {
  generate: (data) => api.post('/api/content/generate', data),
  getHistory: () => api.get('/api/content/history'),
  delete: (id) => api.delete(`/api/content/history/${id}`),
};

export const templatesAPI = {
  getAll: () => api.get('/api/templates'),
  getById: (id) => api.get(`/api/templates/${id}`),
};

export const brandAPI = {
  save: (data) => api.post('/api/brand', data),
  get: () => api.get('/api/brand'),
};

export const trendingSongsAPI = {
  getAll: (limit = 50) => api.get(`/api/trending-songs?limit=${limit}`),
  getById: (id) => api.get(`/api/trending-songs/${id}`),
  search: (query = '', limit = 50) => api.get(`/api/trending-songs/search?query=${encodeURIComponent(query)}&limit=${limit}`),
  getAllGenres: () => api.get('/api/trending-songs/genres'),
  getByGenre: (genre, limit = 30) => api.get(`/api/trending-songs/genre/${encodeURIComponent(genre)}?limit=${limit}`),
  getRecommendations: (songIds, limit = 10) => api.post('/api/trending-songs/recommendations', songIds, { params: { limit } }),
};

export const sponsorshipAPI = {
  // Events
  getEvents: (params = {}) => api.get('/api/sponsorship/events', { params }),
  searchEvents: (query) => api.get(`/api/sponsorship/events/search?query=${encodeURIComponent(query)}`),
  getEvent: (id) => api.get(`/api/sponsorship/events/${id}`),
  getEventCities: () => api.get('/api/sponsorship/events/cities'),
  getEventCategories: () => api.get('/api/sponsorship/events/categories'),
  getUpcomingEvents: (days = 90) => api.get(`/api/sponsorship/events/upcoming?days=${days}`),
  getPremierEvents: () => api.get('/api/sponsorship/events/premier'),
  
  // Influencers (was Athletes)
  getInfluencers: (params = {}) => api.get('/api/sponsorship/influencers', { params }),
  searchInfluencers: (query) => api.get(`/api/sponsorship/influencers/search?query=${encodeURIComponent(query)}`),
  getInfluencer: (id) => api.get(`/api/sponsorship/influencers/${id}`),
  getInfluencerCities: () => api.get('/api/sponsorship/influencers/cities'),
  getInfluencerCategories: () => api.get('/api/sponsorship/influencers/categories'),
  getEliteInfluencers: () => api.get('/api/sponsorship/influencers/elite'),
  
  // Backwards compatibility (will be removed)
  getAthletes: (params = {}) => api.get('/api/sponsorship/influencers', { params }),
  searchAthletes: (query) => api.get(`/api/sponsorship/influencers/search?query=${encodeURIComponent(query)}`),
  getAthlete: (id) => api.get(`/api/sponsorship/influencers/${id}`),
  getAthleteCities: () => api.get('/api/sponsorship/influencers/cities'),
  getAthleteSports: () => api.get('/api/sponsorship/influencers/categories'),
  getEliteAthletes: () => api.get('/api/sponsorship/influencers/elite'),
};
