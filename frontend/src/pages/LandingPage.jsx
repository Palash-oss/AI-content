import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import { FiZap, FiTarget, FiTrendingUp, FiUsers, FiCheck } from 'react-icons/fi'

const LandingPage = () => {
  const features = [
    {
      icon: <FiZap className="w-8 h-8" />,
      title: 'Lightning Fast Creation',
      description: 'Generate high-quality content in seconds with AI-powered tools'
    },
    {
      icon: <FiTarget className="w-8 h-8" />,
      title: 'Brand Voice Consistency',
      description: 'Maintain your unique brand voice across all content'
    },
    {
      icon: <FiTrendingUp className="w-8 h-8" />,
      title: 'Scale Your Content',
      description: 'Create more content faster without sacrificing quality'
    },
    {
      icon: <FiUsers className="w-8 h-8" />,
      title: 'Collaborate Seamlessly',
      description: 'Work together with your team in real-time'
    }
  ]

  const templates = [
    'Blog Posts', 'Social Media', 'Email Campaigns', 'Product Descriptions',
    'Ad Copy', 'SEO Content', 'Video Scripts', 'Landing Pages'
  ]

  return (
    <div className="min-h-screen bg-gradient-to-b from-gray-50 to-white">
      {/* Navigation */}
      <nav className="container mx-auto px-6 py-6">
        <div className="flex justify-between items-center">
          <div className="text-3xl font-bold gradient-text">
            ContentAI
          </div>
          <div className="space-x-4">
            <Link to="/login" className="px-6 py-2 text-primary-600 font-semibold hover:text-primary-700">
              Login
            </Link>
            <Link to="/register" className="btn-primary">
              Get Started
            </Link>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="container mx-auto px-6 py-20 text-center">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <h1 className="text-6xl md:text-7xl font-bold mb-6">
            The Agentic Platform That
            <span className="gradient-text"> Transforms Marketing</span>
          </h1>
          <p className="text-xl md:text-2xl text-gray-600 mb-10 max-w-3xl mx-auto">
            Create authentic, on-brand content at scale with AI-powered intelligent workspace 
            designed for modern marketing teams
          </p>
          <div className="flex gap-4 justify-center">
            <Link to="/register" className="btn-primary text-lg px-8 py-4">
              Start Creating Free
            </Link>
            <Link to="/templates" className="btn-secondary text-lg px-8 py-4">
              Explore Templates
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Features Section */}
      <section className="container mx-auto px-6 py-20">
        <div className="text-center mb-16">
          <h2 className="text-4xl font-bold mb-4">Why Modern Marketing Teams Love ContentAI</h2>
          <p className="text-xl text-gray-600">
            Give your team the freedom to create, the confidence to move fast, and the clarity to succeed
          </p>
        </div>
        
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className="card text-center"
            >
              <div className="text-primary-600 mb-4 flex justify-center">
                {feature.icon}
              </div>
              <h3 className="text-xl font-bold mb-2">{feature.title}</h3>
              <p className="text-gray-600">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </section>

      {/* Content Engine Section */}
      <section className="bg-gradient-to-r from-primary-600 to-accent-600 py-20">
        <div className="container mx-auto px-6 text-center text-white">
          <h2 className="text-4xl font-bold mb-6">An Always-On Content Engine Powered by AI</h2>
          <p className="text-xl mb-10 max-w-3xl mx-auto">
            Whether it's one asset or one thousand, ContentAI reduces friction across the entire 
            content lifecycle, enabling faster creation, quicker reviews, and more campaigns out the door
          </p>
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4 max-w-4xl mx-auto">
            {templates.map((template, index) => (
              <div key={index} className="bg-white/10 backdrop-blur-sm rounded-lg px-4 py-3 flex items-center justify-center">
                <FiCheck className="mr-2" />
                <span>{template}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Brand Voice Section */}
      <section className="container mx-auto px-6 py-20">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          <div>
            <h2 className="text-4xl font-bold mb-6">Create a Brand to Remember</h2>
            <p className="text-xl text-gray-600 mb-6">
              Built-in voice, tone, and audience insights help your team create content that's 
              resonant, consistent—and unmistakably you. Because speed should never come at the 
              cost of authenticity.
            </p>
            <Link to="/register" className="btn-primary inline-block">
              Get Started Today
            </Link>
          </div>
          <div className="card">
            <div className="space-y-4">
              <div className="flex items-start">
                <FiCheck className="text-green-500 mr-3 mt-1 flex-shrink-0" />
                <div>
                  <h4 className="font-semibold mb-1">Consistent Brand Voice</h4>
                  <p className="text-gray-600">Define your brand voice once, apply it everywhere</p>
                </div>
              </div>
              <div className="flex items-start">
                <FiCheck className="text-green-500 mr-3 mt-1 flex-shrink-0" />
                <div>
                  <h4 className="font-semibold mb-1">Audience Insights</h4>
                  <p className="text-gray-600">Create content tailored to your specific audience</p>
                </div>
              </div>
              <div className="flex items-start">
                <FiCheck className="text-green-500 mr-3 mt-1 flex-shrink-0" />
                <div>
                  <h4 className="font-semibold mb-1">Quality Control</h4>
                  <p className="text-gray-600">Maintain high standards across all content</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-6 py-20 text-center">
        <div className="card max-w-4xl mx-auto bg-gradient-to-r from-primary-50 to-accent-50">
          <h2 className="text-4xl font-bold mb-4">Ready to Transform Your Content Creation?</h2>
          <p className="text-xl text-gray-600 mb-8">
            Join thousands of marketing teams using ContentAI to create better content, faster
          </p>
          <Link to="/register" className="btn-primary text-lg px-8 py-4">
            Start Creating for Free
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12">
        <div className="container mx-auto px-6 text-center">
          <div className="text-2xl font-bold mb-4 gradient-text">ContentAI</div>
          <p className="text-gray-400">
            AI-powered content generation platform for modern marketers
          </p>
          <p className="text-gray-500 mt-4">
            © 2025 ContentAI. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  )
}

export default LandingPage
