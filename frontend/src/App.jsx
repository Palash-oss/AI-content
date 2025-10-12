import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'
import { AuthProvider, useAuth } from './context/AuthContext'
import { CampaignProvider } from './contexts/CampaignContext'

// Pages
import LandingPage from './pages/LandingPage'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import Templates from './pages/Templates'
import ContentGenerator from './pages/ContentGenerator'
import BrandVoice from './pages/BrandVoice'
import History from './pages/History'
import CampaignGenerator from './pages/CampaignGenerator'
import GenerateImage from './pages/GenerateImage'
import EventsSponsorship from './pages/EventsSponsorship'
import MarketResearch from './pages/MarketResearch'
import InfluencerOutreach from './pages/InfluencerOutreach'
import VideoGenerator from './pages/VideoGenerator'

// Protected Route Component
const ProtectedRoute = ({ children }) => {
  const { user, loading } = useAuth()
  
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-primary-50">
        <div className="animate-spin rounded-full h-10 w-10 border-2 border-primary-900 border-t-transparent"></div>
      </div>
    )
  }
  
  return user ? children : <Navigate to="/login" />
}

function App() {
  return (
    <AuthProvider>
      <CampaignProvider>
        <Router>
          <Toaster 
            position="top-right"
            toastOptions={{
              duration: 3000,
              style: {
                background: '#1a1a1a',
                color: '#fff',
              },
            }}
          />
          <Routes>
            <Route path="/" element={<LandingPage />} />
            <Route path="/login" element={<Login />} />
            <Route path="/register" element={<Register />} />
            
            <Route path="/dashboard" element={
              <ProtectedRoute>
                <Dashboard />
              </ProtectedRoute>
            } />
            
            <Route path="/templates" element={
              <ProtectedRoute>
                <Templates />
              </ProtectedRoute>
            } />
            
            <Route path="/generate" element={
              <ProtectedRoute>
                <CampaignGenerator />
              </ProtectedRoute>
            } />
            
            <Route path="/generate/:templateId" element={
              <ProtectedRoute>
                <ContentGenerator />
              </ProtectedRoute>
            } />
            
            <Route path="/brand-voice" element={
              <ProtectedRoute>
                <BrandVoice />
              </ProtectedRoute>
            } />
            
            <Route path="/history" element={
              <ProtectedRoute>
                <History />
              </ProtectedRoute>
            } />
            
            <Route path="/sponsorship" element={
              <ProtectedRoute>
                <EventsSponsorship />
              </ProtectedRoute>
            } />
            
            <Route path="/market-research" element={
              <ProtectedRoute>
                <MarketResearch />
              </ProtectedRoute>
            } />
            
            <Route path="/influencer-outreach" element={
              <ProtectedRoute>
                <InfluencerOutreach />
              </ProtectedRoute>
            } />
            
            <Route path="/generate-image" element={
              <ProtectedRoute>
                <GenerateImage />
              </ProtectedRoute>
            } />
            <Route path="/video-generator" element={
              <ProtectedRoute>
                <VideoGenerator />
              </ProtectedRoute>
            } />
          </Routes>
        </Router>
      </CampaignProvider>
    </AuthProvider>
  )
}

export default App
