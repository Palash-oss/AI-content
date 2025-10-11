import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { FiFileText, FiLayers, FiMessageSquare, FiClock, FiLogOut } from 'react-icons/fi'
import DashboardLayout from '../components/DashboardLayout'

const Dashboard = () => {
  const { user } = useAuth()

  const quickActions = [
    {
      icon: <FiFileText className="w-8 h-8" />,
      title: 'Generate Content',
      description: 'Create new content with AI',
      link: '/generate',
      color: 'from-blue-500 to-blue-600'
    },
    {
      icon: <FiLayers className="w-8 h-8" />,
      title: 'Browse Templates',
      description: 'Choose from 50+ templates',
      link: '/templates',
      color: 'from-purple-500 to-purple-600'
    },
    {
      icon: <FiMessageSquare className="w-8 h-8" />,
      title: 'Brand Voice',
      description: 'Setup your brand identity',
      link: '/brand-voice',
      color: 'from-pink-500 to-pink-600'
    },
    {
      icon: <FiClock className="w-8 h-8" />,
      title: 'Content History',
      description: 'View past generations',
      link: '/history',
      color: 'from-green-500 to-green-600'
    }
  ]

  return (
    <DashboardLayout>
      <div className="mb-8">
        <h1 className="text-3xl font-bold mb-2">Welcome back, {user?.name}! 👋</h1>
        <p className="text-gray-600">Ready to create amazing content today?</p>
      </div>

      <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
        {quickActions.map((action, index) => (
          <Link
            key={index}
            to={action.link}
            className="card hover:scale-105 transition-transform"
          >
            <div className={`w-16 h-16 rounded-xl bg-gradient-to-br ${action.color} text-white flex items-center justify-center mb-4`}>
              {action.icon}
            </div>
            <h3 className="font-bold text-lg mb-2">{action.title}</h3>
            <p className="text-gray-600 text-sm">{action.description}</p>
          </Link>
        ))}
      </div>

      <div className="grid md:grid-cols-2 gap-6">
        <div className="card">
          <h3 className="font-bold text-xl mb-4">Getting Started</h3>
          <div className="space-y-3">
            <div className="flex items-start">
              <div className="w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center font-bold text-sm mr-3 flex-shrink-0">1</div>
              <div>
                <p className="font-semibold">Set up your brand voice</p>
                <p className="text-sm text-gray-600">Define your tone and style</p>
              </div>
            </div>
            <div className="flex items-start">
              <div className="w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center font-bold text-sm mr-3 flex-shrink-0">2</div>
              <div>
                <p className="font-semibold">Choose a template</p>
                <p className="text-sm text-gray-600">Select from 50+ content types</p>
              </div>
            </div>
            <div className="flex items-start">
              <div className="w-6 h-6 rounded-full bg-primary-100 text-primary-600 flex items-center justify-center font-bold text-sm mr-3 flex-shrink-0">3</div>
              <div>
                <p className="font-semibold">Generate & refine</p>
                <p className="text-sm text-gray-600">Create and improve your content</p>
              </div>
            </div>
          </div>
        </div>

        <div className="card bg-gradient-to-br from-primary-500 to-accent-500 text-white">
          <h3 className="font-bold text-xl mb-4">Pro Tips</h3>
          <ul className="space-y-3">
            <li className="flex items-start">
              <span className="mr-2">💡</span>
              <span>Be specific with your prompts for better results</span>
            </li>
            <li className="flex items-start">
              <span className="mr-2">🎯</span>
              <span>Use brand voice for consistent content</span>
            </li>
            <li className="flex items-start">
              <span className="mr-2">✨</span>
              <span>Try generating variations to find the perfect version</span>
            </li>
          </ul>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default Dashboard
