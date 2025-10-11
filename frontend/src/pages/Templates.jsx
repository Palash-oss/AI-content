import { Link } from 'react-router-dom'
import DashboardLayout from '../components/DashboardLayout'
import { FileText, MessageSquare, Mail, ShoppingBag, Megaphone, Video, FileCode, Globe } from 'lucide-react'
import { motion } from 'framer-motion'

const Templates = () => {
  const templates = [
    {
      id: 'blog',
      name: 'Blog Post',
      description: 'Create engaging blog posts on any topic',
      icon: FileText,
      category: 'Content Marketing',
      color: 'bg-blue-500'
    },
    {
      id: 'social',
      name: 'Social Media Post',
      description: 'Craft engaging social media content',
      icon: MessageSquare,
      category: 'Social Media',
      color: 'bg-pink-500'
    },
    {
      id: 'email',
      name: 'Email Campaign',
      description: 'Write compelling email campaigns',
      icon: Mail,
      category: 'Email Marketing',
      color: 'bg-purple-500'
    },
    {
      id: 'product',
      name: 'Product Description',
      description: 'Create persuasive product descriptions',
      icon: ShoppingBag,
      category: 'E-commerce',
      color: 'bg-green-500'
    },
    {
      id: 'ad',
      name: 'Ad Copy',
      description: 'Generate high-converting ad copy',
      icon: Megaphone,
      category: 'Advertising',
      color: 'bg-orange-500'
    },
    {
      id: 'seo',
      name: 'SEO Content',
      description: 'Create SEO-optimized content',
      icon: Globe,
      category: 'SEO',
      color: 'bg-indigo-500'
    },
    {
      id: 'video',
      name: 'Video Script',
      description: 'Write engaging video scripts',
      icon: Video,
      category: 'Video Marketing',
      color: 'bg-red-500'
    },
    {
      id: 'landing',
      name: 'Landing Page Copy',
      description: 'Create high-converting landing page content',
      icon: FileCode,
      category: 'Web Content',
      color: 'bg-teal-500'
    }
  ]

  return (
    <DashboardLayout>
      <motion.div
        initial={{ opacity: 0, y: 10 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
        className="mb-12"
      >
        <h1 className="text-3xl md:text-4xl font-semibold tracking-tight text-primary-900 mb-3">
          Content Templates
        </h1>
        <p className="text-lg text-primary-600">
          Choose a template to start creating professional content
        </p>
      </motion.div>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {templates.map((template, index) => {
          const Icon = template.icon
          return (
            <motion.div
              key={template.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.05 }}
            >
              <Link
                to={`/generate/${template.id}`}
                className="card-hover group h-full flex flex-col"
              >
                <div className="inline-flex items-center justify-center w-12 h-12 rounded-lg bg-primary-900 text-white mb-6 group-hover:bg-primary-800 transition-colors">
                  <Icon className="w-6 h-6" />
                </div>
                
                <h3 className="font-semibold text-xl text-primary-900 mb-2">
                  {template.name}
                </h3>
                
                <p className="text-primary-600 text-sm leading-relaxed mb-4 flex-1">
                  {template.description}
                </p>
                
                <div className="inline-flex items-center px-3 py-1 rounded-full text-xs font-medium bg-primary-50 text-primary-700 w-fit">
                  {template.category}
                </div>
              </Link>
            </motion.div>
          )
        })}
      </div>
    </DashboardLayout>
  )
}

export default Templates
