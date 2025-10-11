import { Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import { Zap, Target, TrendingUp, Users, Check, Sparkles, FileText, Mail } from 'lucide-react'

const LandingPage = () => {
  const features = [
    {
      icon: <Zap className="w-5 h-5" />,
      title: 'Lightning Fast Creation',
      description: 'Generate high-quality content in seconds with AI-powered tools'
    },
    {
      icon: <Target className="w-5 h-5" />,
      title: 'Brand Voice Consistency',
      description: 'Maintain your unique brand voice across all content'
    },
    {
      icon: <TrendingUp className="w-5 h-5" />,
      title: 'Scale Your Content',
      description: 'Create more content faster without sacrificing quality'
    },
    {
      icon: <Users className="w-5 h-5" />,
      title: 'Collaborate Seamlessly',
      description: 'Work together with your team in real-time'
    }
  ]

  const templates = [
    'Blog Posts', 'Social Media', 'Email Campaigns', 'Product Descriptions',
    'Ad Copy', 'SEO Content', 'Video Scripts', 'Landing Pages'
  ]

  return (
    <div className="min-h-screen bg-primary-50">
      {/* Navigation */}
      <nav className="border-b border-primary-100 bg-white/80 backdrop-blur-md sticky top-0 z-50">
        <div className="max-w-7xl mx-auto container-padding py-5">
          <div className="flex justify-between items-center">
            <Link to="/" className="text-xl font-semibold tracking-tight text-primary-900">
              ContentAI
            </Link>
            <div className="flex items-center gap-3">
              <Link to="/login" className="btn-ghost">
                Sign in
              </Link>
              <Link to="/register" className="btn-primary">
                Get Started
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto container-padding section-spacing">
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.4 }}
          className="max-w-4xl mx-auto text-center"
        >
          <h1 className="text-5xl md:text-7xl font-semibold tracking-tight mb-8 text-primary-900 leading-tight">
            The Agentic Platform That Transforms Marketing
          </h1>
          <p className="text-lg md:text-xl text-primary-600 mb-12 leading-relaxed max-w-2xl mx-auto">
            Create authentic, on-brand content at scale with AI-powered intelligent workspace 
            designed for modern marketing teams
          </p>
          <div className="flex gap-4 justify-center">
            <Link to="/register" className="btn-primary">
              Start Creating Free
            </Link>
            <Link to="/templates" className="btn-secondary">
              Explore Templates
            </Link>
          </div>
        </motion.div>
      </section>

      {/* Features Section */}
      <section className="max-w-7xl mx-auto container-padding section-spacing bg-white">
        <div className="text-center mb-20">
          <h2 className="text-3xl md:text-4xl font-semibold tracking-tight mb-4 text-primary-900">
            Why Modern Marketing Teams Love ContentAI
          </h2>
          <p className="text-lg text-primary-600 max-w-2xl mx-auto">
            Give your team the freedom to create, the confidence to move fast, and the clarity to succeed
          </p>
        </div>
        
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {features.map((feature, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, y: 10 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: index * 0.05, duration: 0.3 }}
              className="text-left"
            >
              <div className="inline-flex items-center justify-center w-10 h-10 rounded-md bg-primary-900 text-white mb-6">
                {feature.icon}
              </div>
              <h3 className="text-lg font-semibold mb-3 text-primary-900">{feature.title}</h3>
              <p className="text-primary-600 text-sm leading-relaxed">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </section>

      {/* Content Engine Section */}
      <section className="bg-primary-900 section-spacing">
        <div className="max-w-7xl mx-auto container-padding text-center">
          <div className="max-w-3xl mx-auto">
            <h2 className="text-3xl md:text-4xl font-semibold tracking-tight mb-6 text-white">
              An Always-On Content Engine Powered by AI
            </h2>
            <p className="text-lg text-primary-300 mb-16 leading-relaxed">
              Whether it's one asset or one thousand, ContentAI reduces friction across the entire 
              content lifecycle, enabling faster creation, quicker reviews, and more campaigns out the door
            </p>
          </div>
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-3 max-w-4xl mx-auto">
            {templates.map((template, index) => (
              <div key={index} className="bg-white/5 border border-white/10 rounded-md px-5 py-3.5 flex items-center justify-center text-primary-100 text-sm">
                <Check className="mr-2.5 w-4 h-4" />
                <span>{template}</span>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Brand Voice Section */}
      <section className="max-w-7xl mx-auto container-padding section-spacing">
        <div className="grid md:grid-cols-2 gap-20 items-center">
          <div>
            <h2 className="text-3xl md:text-4xl font-semibold tracking-tight mb-6 text-primary-900">
              Create a Brand to Remember
            </h2>
            <p className="text-lg text-primary-600 mb-10 leading-relaxed">
              Built-in voice, tone, and audience insights help your team create content that's 
              resonant, consistent—and unmistakably you. Because speed should never come at the 
              cost of authenticity.
            </p>
            <Link to="/register" className="btn-primary inline-block">
              Get Started Today
            </Link>
          </div>
          <div className="card">
            <div className="space-y-8">
              <div className="flex items-start gap-4">
                <div className="flex-shrink-0 w-5 h-5 rounded-full bg-sage-500 flex items-center justify-center mt-0.5">
                  <Check className="w-3 h-3 text-white" />
                </div>
                <div>
                  <h4 className="font-semibold mb-2 text-primary-900">Consistent Brand Voice</h4>
                  <p className="text-primary-600 text-sm leading-relaxed">Define your brand voice once, apply it everywhere</p>
                </div>
              </div>
              <div className="flex items-start gap-4">
                <div className="flex-shrink-0 w-5 h-5 rounded-full bg-sage-500 flex items-center justify-center mt-0.5">
                  <Check className="w-3 h-3 text-white" />
                </div>
                <div>
                  <h4 className="font-semibold mb-2 text-primary-900">Audience Insights</h4>
                  <p className="text-primary-600 text-sm leading-relaxed">Create content tailored to your specific audience</p>
                </div>
              </div>
              <div className="flex items-start gap-4">
                <div className="flex-shrink-0 w-5 h-5 rounded-full bg-sage-500 flex items-center justify-center mt-0.5">
                  <Check className="w-3 h-3 text-white" />
                </div>
                <div>
                  <h4 className="font-semibold mb-2 text-primary-900">Quality Control</h4>
                  <p className="text-primary-600 text-sm leading-relaxed">Maintain high standards across all content</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="max-w-5xl mx-auto container-padding section-spacing text-center">
        <div className="card bg-primary-50">
          <h2 className="text-3xl md:text-4xl font-semibold tracking-tight mb-4 text-primary-900">
            Ready to Transform Your Content Creation?
          </h2>
          <p className="text-lg text-primary-600 mb-10 max-w-2xl mx-auto leading-relaxed">
            Join thousands of marketing teams using ContentAI to create better content, faster
          </p>
          <Link to="/register" className="btn-primary inline-block">
            Start Creating for Free
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-primary-100 py-16">
        <div className="max-w-7xl mx-auto container-padding text-center">
          <div className="text-xl font-semibold mb-3 text-primary-900">ContentAI</div>
          <p className="text-primary-600 mb-6">
            AI-powered content generation platform for modern marketers
          </p>
          <p className="text-primary-400 text-sm">
            © 2025 ContentAI. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  )
}

export default LandingPage
