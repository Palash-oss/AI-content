import { useAuth } from '../context/AuthContext'
import Sidebar from './Sidebar'
import Navbar from './Navbar'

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
    <div className="flex min-h-screen">
      <Sidebar />
      <div className="flex-1 flex flex-col">
        <Navbar />
        <main className="flex-1 bg-gray-50">
          <div className="max-w-6xl mx-auto px-12 py-12">
            {children}
          </div>
        </main>
      </div>
    </div>
  )
}

export default DashboardLayout
