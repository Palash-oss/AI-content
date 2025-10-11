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
