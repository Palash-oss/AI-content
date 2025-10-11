# ContentAI - AI-Powered Content Generation Platform
## FastAPI + Google Gemini Edition

A modern, full-stack AI content generation platform inspired by Jasper.ai. Built with **React**, **FastAPI (Python)**, and **Google Gemini AI**.

## ✨ Features

- 🤖 **AI-Powered Content Generation** - Create high-quality content using Google Gemini AI
- 📝 **8+ Content Templates** - Blog posts, social media, emails, ads, and more
- 🎯 **Brand Voice Management** - Define and maintain consistent brand identity
- ⚡ **Real-time Generation** - Fast content creation with instant results
- 📊 **Content History** - Track and manage all generated content
- 🔐 **User Authentication** - Secure JWT-based authentication
- 💅 **Modern UI/UX** - Beautiful, responsive design with Tailwind CSS
- 🚀 **Production Ready** - Scalable architecture with error handling

## 🏗️ Tech Stack

### Frontend
- **React 18** - Modern UI library
- **Vite** - Next-generation frontend tooling
- **Tailwind CSS** - Utility-first CSS framework
- **Framer Motion** - Smooth animations
- **React Router** - Client-side routing
- **Axios** - HTTP client

### Backend (NEW!)
- **FastAPI** - Modern Python web framework
- **Google Gemini AI** - Advanced AI content generation
- **Python JWT** - Authentication
- **Passlib** - Password hashing
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

## 📋 Prerequisites

Before you begin, ensure you have:
- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Node.js 16+** - [Download here](https://nodejs.org/)
- **Google Gemini API Key** - [Get one here](https://makersuite.google.com/app/apikey)

## 🚀 Installation & Setup

### 1. Navigate to Project

```bash
cd C:\Users\Palash\ai-content-platform
```

### 2. Backend Setup (Python/FastAPI)

```bash
# Navigate to backend directory
cd backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1
# On Windows CMD:
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt
```

**Edit the `.env` file** and add your Gemini API key:

```env
PORT=5000
FRONTEND_URL=http://localhost:3000

# Get your key at: https://makersuite.google.com/app/apikey
GEMINI_API_KEY=your-actual-gemini-api-key-here

JWT_SECRET=contentai_secret_key_change_in_production_12345
```

### 3. Frontend Setup

```bash
# Open a new terminal and navigate to frontend directory
cd C:\Users\Palash\ai-content-platform\frontend

# Install dependencies
npm install
```

## 🎮 Running the Application

### Start Backend Server (FastAPI)

```bash
# In the backend directory (with venv activated)
cd C:\Users\Palash\ai-content-platform\backend
python start.py
```

You should see:
```
============================================================
  ContentAI Backend - FastAPI + Google Gemini
============================================================
🚀 Starting server on http://localhost:5000
📚 API Documentation: http://localhost:5000/docs
🔍 Health Check: http://localhost:5000/api/health
============================================================
```

### Start Frontend Development Server

```bash
# In a new terminal, navigate to frontend directory
cd C:\Users\Palash\ai-content-platform\frontend
npm run dev
```

### Access the Application

- **Frontend**: http://localhost:3000
- **API Documentation**: http://localhost:5000/docs (Interactive Swagger UI)
- **Health Check**: http://localhost:5000/api/health

## 👤 Getting Started

1. **Register** - Create a new account
2. **Set up Brand Voice** - Define your brand's tone and style
3. **Choose a Template** - Select from 8+ content templates
4. **Generate Content** - Fill in the details and let AI create your content
5. **Copy & Use** - Copy the generated content and use it anywhere

## 📚 Available Templates

- **Blog Posts** - Comprehensive articles
- **Social Media** - Engaging posts for all platforms
- **Email Campaigns** - Marketing emails
- **Product Descriptions** - Persuasive product copy
- **Ad Copy** - High-converting advertisements
- **SEO Content** - Search-optimized articles
- **Video Scripts** - Engaging video content
- **Landing Pages** - High-converting page copy

## 🔑 API Endpoints

Visit http://localhost:5000/docs for interactive API documentation!

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

### Content
- `POST /api/content/generate` - Generate new content
- `POST /api/content/improve` - Improve existing content
- `POST /api/content/variations` - Generate content variations
- `GET /api/content/history` - Get content history
- `GET /api/content/{id}` - Get specific content
- `DELETE /api/content/{id}` - Delete content

### Templates
- `GET /api/templates` - Get all templates
- `GET /api/templates/{id}` - Get specific template

### Brand Voice
- `POST /api/brand/voice` - Save brand voice
- `GET /api/brand/voice` - Get brand voice
- `DELETE /api/brand/voice` - Delete brand voice

## 🛠️ Development Commands

### Backend (FastAPI)
```bash
python start.py              # Start development server with auto-reload
python -m uvicorn main:app   # Alternative start command
```

### Frontend
```bash
npm run dev        # Start development server
npm run build      # Build for production
npm run preview    # Preview production build
```

## 🔒 Security Features

- JWT-based authentication with Python-JOSE
- Password hashing with Passlib/bcrypt
- Rate limiting with SlowAPI
- CORS protection
- Pydantic data validation
- Secure HTTP-only operations

## 🎨 Why FastAPI + Gemini?

### FastAPI Benefits
- ⚡ **Extremely Fast** - One of the fastest Python frameworks
- 📚 **Auto Documentation** - Built-in Swagger UI
- 🔍 **Type Checking** - Pydantic validation
- 🔄 **Async Support** - Modern async/await
- 🐍 **Python Ecosystem** - Access to ML/AI libraries

### Google Gemini Benefits
- 🆓 **Free Tier** - Generous free usage
- 🚀 **Fast & Powerful** - State-of-the-art AI model
- 💡 **Multimodal** - Text, image, and more
- 🔧 **Easy Integration** - Simple Python SDK
- 🌍 **Google Infrastructure** - Reliable and scalable

## 📝 Environment Variables

### Backend (.env)
| Variable | Description | Required |
|----------|-------------|----------|
| PORT | Server port | No (default: 5000) |
| FRONTEND_URL | Frontend URL for CORS | No (default: http://localhost:3000) |
| GEMINI_API_KEY | Google Gemini API key | **Yes** |
| JWT_SECRET | JWT secret key | **Yes** |

## 🚨 Troubleshooting

### Backend won't start
- Make sure Python 3.8+ is installed: `python --version`
- Check if virtual environment is activated
- Verify `.env` file exists and contains GEMINI_API_KEY
- Install requirements: `pip install -r requirements.txt`

### "Module not found" errors
- Activate virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend won't start
- Make sure backend is running on port 5000
- Delete `node_modules` and run `npm install` again
- Check browser console for errors

### Gemini API errors
- Verify your API key is correct
- Check your Google Cloud account status
- Visit https://makersuite.google.com/app/apikey to verify key

### Port already in use
- Close other apps using port 5000 or 3000
- Change PORT in `.env` file

## 🌐 Deployment

### Backend Deployment (e.g., Railway, Render, Heroku)
1. Set environment variables on your hosting platform
2. Use `uvicorn main:app --host 0.0.0.0 --port $PORT`
3. Ensure Python 3.8+ runtime

### Frontend Deployment (e.g., Vercel, Netlify)
1. Build: `npm run build`
2. Deploy the `dist` folder
3. Set `VITE_API_URL` to your backend URL

## 💡 Getting Your Gemini API Key

1. Go to https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key and paste it in your `.env` file

**Note**: Gemini has a generous free tier with 60 requests per minute!

## 🎯 Advantages Over OpenAI

✅ **Free Tier** - No credit card required
✅ **Fast** - Lower latency in many regions
✅ **Powerful** - Competitive with GPT-4
✅ **Easy Setup** - Simple API key generation
✅ **Google Integration** - Part of Google Cloud ecosystem

## 📄 License

MIT License - free to use for personal or commercial purposes.

## 🤝 Contributing

This is an educational project. Feel free to fork and customize!

## 💡 Pro Tips

- Use the interactive API docs at `/docs` for testing
- Start with simple templates to test the system
- Define your brand voice for consistent content
- Check the FastAPI logs for detailed error messages
- Use Python virtual environment to avoid dependency conflicts

## 🎊 What's New

🔥 **FastAPI Backend** - Lightning-fast Python backend
🤖 **Google Gemini AI** - Free, powerful AI generation
📚 **Auto Documentation** - Built-in Swagger UI
🐍 **Python Ecosystem** - Easy to extend with Python libraries
⚡ **Async Support** - Better performance with async operations

---

**Built with ❤️ using React, FastAPI, and Google Gemini**
