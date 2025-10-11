import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { FileText, Layers, MessageSquare, Clock, Sparkles, Target, Zap, TrendingUp, Users } from 'lucide-react'
import DashboardLayout from '../components/DashboardLayout'

const Dashboard = () => {
  const { user } = useAuth()

  const quickActions = [
    {
      icon: <FileText className="w-5 h-5" />,
      title: 'Generate Content',
      description: 'Create new content with AI',
      link: '/generate',
    },
    {
      icon: <TrendingUp className="w-5 h-5" />,
      title: 'Market Research',
      description: 'Analyze trends & competitors',
      link: '/market-research'
    },
    {
      icon: <Users className="w-5 h-5" />,
      title: 'Influencer Outreach',
      description: 'Find & contact influencers',
      link: '/influencer-outreach'
    },
    {
      icon: <Layers className="w-5 h-5" />,
      title: 'Browse Templates',
      description: 'Choose from 50+ templates',
      link: '/templates',
    },
    {
      icon: <MessageSquare className="w-5 h-5" />,
      title: 'Brand Voice',
      description: 'Setup your brand identity',
      link: '/brand-voice',
    },
    {
      icon: <Clock className="w-5 h-5" />,
      title: 'Content History',
      description: 'View past generations',
      link: '/history',
    }
  ]

  return (
    <DashboardLayout>
      <div className="mb-12">
        <h1 className="text-3xl font-semibold tracking-tight mb-2 text-primary-900">
          Welcome back, {user?.name}
        </h1>
        <p className="text-primary-600">Ready to create amazing content today?</p>
      </div>

      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-16">
        {quickActions.map((action, index) => (
          <Link
            key={index}
            to={action.link}
            className="card-hover group"
          >
            <div className="inline-flex items-center justify-center w-10 h-10 rounded-md bg-primary-900 text-white mb-6 group-hover:bg-primary-800 transition-colors">
              {action.icon}
            </div>
            <h3 className="font-semibold text-lg mb-2 text-primary-900">{action.title}</h3>
            <p className="text-primary-600 text-sm leading-relaxed">{action.description}</p>
          </Link>
        ))}
      </div>


      <div className="grid md:grid-cols-2 gap-8">
        <div className="card">
          <h3 className="font-semibold text-xl mb-8 text-primary-900">Getting Started</h3>
          <div className="space-y-6">
            <div className="flex items-start gap-4">
              <div className="w-7 h-7 rounded-full bg-primary-100 text-primary-900 flex items-center justify-center font-semibold text-sm flex-shrink-0">1</div>
              <div>
                <p className="font-medium mb-1 text-primary-900">Set up your brand voice</p>
                <p className="text-sm text-primary-600">Define your tone and style</p>
              </div>
            </div>
            <div className="flex items-start gap-4">
              <div className="w-7 h-7 rounded-full bg-primary-100 text-primary-900 flex items-center justify-center font-semibold text-sm flex-shrink-0">2</div>
              <div>
                <p className="font-medium mb-1 text-primary-900">Choose a template</p>
                <p className="text-sm text-primary-600">Select from 50+ content types</p>
              </div>
            </div>
            <div className="flex items-start gap-4">
              <div className="w-7 h-7 rounded-full bg-primary-100 text-primary-900 flex items-center justify-center font-semibold text-sm flex-shrink-0">3</div>
              <div>
                <p className="font-medium mb-1 text-primary-900">Generate & refine</p>
                <p className="text-sm text-primary-600">Create and improve your content</p>
              </div>
            </div>
          </div>
        </div>

        <div className="card bg-primary-900 text-white">
          <h3 className="font-semibold text-xl mb-8">Pro Tips</h3>
          <ul className="space-y-6">
            <li className="flex items-start gap-3">
              <Sparkles className="w-5 h-5 flex-shrink-0 mt-0.5" />
              <span className="text-sm leading-relaxed">Be specific with your prompts for better results</span>
            </li>
            <li className="flex items-start gap-3">
              <Target className="w-5 h-5 flex-shrink-0 mt-0.5" />
              <span className="text-sm leading-relaxed">Use brand voice for consistent content</span>
            </li>
            <li className="flex items-start gap-3">
              <Zap className="w-5 h-5 flex-shrink-0 mt-0.5" />
              <span className="text-sm leading-relaxed">Try generating variations to find the perfect version</span>
            </li>
          </ul>
        </div>
      </div>
    </DashboardLayout>
  )
}

export default Dashboard
