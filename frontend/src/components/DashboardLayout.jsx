import { Link, useLocation } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { Home, Layers, FileText, MessageSquare, Clock, LogOut, Trophy, TrendingUp, Users } from 'lucide-react'

const DashboardLayout = ({ children }) => {
  const { user, logout } = useAuth()
  const location = useLocation()

  const navItems = [
    { path: '/dashboard', icon: <Home className="w-5 h-5" />, label: 'Dashboard' },
    { path: '/templates', icon: <Layers className="w-5 h-5" />, label: 'Templates' },
    { path: '/generate', icon: <FileText className="w-5 h-5" />, label: 'Generate' },
    { path: '/market-research', icon: <TrendingUp className="w-5 h-5" />, label: 'Market Research' },
    { path: '/influencer-outreach', icon: <Users className="w-5 h-5" />, label: 'Influencer Outreach' },
    { path: '/sponsorship', icon: <Trophy className="w-5 h-5" />, label: 'Sponsorship' },
    { path: '/brand-voice', icon: <MessageSquare className="w-5 h-5" />, label: 'Brand Voice' },
    { path: '/history', icon: <Clock className="w-5 h-5" />, label: 'History' },
  ]

  return (
    <div className="min-h-screen bg-primary-50">
      {/* Top Navigation */}
      <nav className="bg-white border-b border-primary-100 sticky top-0 z-40">
        <div className="max-w-8xl mx-auto px-8 py-4">
          <div className="flex justify-between items-center">
            <Link to="/dashboard" className="text-xl font-semibold tracking-tight text-primary-900">
              ContentAI
            </Link>
            <div className="flex items-center gap-6">
              <span className="text-sm text-primary-600">{user?.name}</span>
              <button
                onClick={logout}
                className="flex items-center gap-2 text-sm text-primary-600 hover:text-primary-900 transition-colors"
              >
                <LogOut className="w-4 h-4" />
                Sign out
              </button>
            </div>
          </div>
        </div>
      </nav>

      <div className="flex max-w-8xl mx-auto">
        {/* Sidebar */}
        <aside className="w-64 bg-white border-r border-primary-100 min-h-[calc(100vh-73px)] px-6 py-8">
          <nav className="space-y-1.5">
            {navItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                className={`flex items-center gap-3 px-4 py-3 rounded-md transition-all duration-150 ${
                  location.pathname === item.path
                    ? 'bg-primary-900 text-white'
                    : 'text-primary-600 hover:bg-primary-100 hover:text-primary-900'
                }`}
              >
                {item.icon}
                <span className="text-sm font-medium">{item.label}</span>
              </Link>
            ))}
          </nav>
        </aside>

        {/* Main Content */}
        <main className="flex-1 px-12 py-12">
          <div className="max-w-6xl mx-auto">
            {children}
          </div>
        </main>
      </div>
    </div>
  )
}

export default DashboardLayout
