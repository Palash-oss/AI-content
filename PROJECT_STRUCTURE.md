# Project Structure

```
ai-content-platform/
│
├── backend/                          # Node.js/Express Backend
│   ├── middleware/
│   │   └── auth.js                   # JWT authentication middleware
│   │
│   ├── routes/
│   │   ├── auth.js                   # Authentication routes (register, login)
│   │   ├── content.js                # Content generation routes
│   │   ├── templates.js              # Template management routes
│   │   └── brand.js                  # Brand voice routes
│   │
│   ├── services/
│   │   └── openai.js                 # Gemini (Google Generative) API integration
│   │
│   ├── .env                          # Environment variables
│   ├── .env.example                  # Environment variables template
│   ├── package.json                  # Backend dependencies
│   └── server.js                     # Main server file
│
├── frontend/                         # React Frontend
│   ├── src/
│   │   ├── components/
│   │   │   └── DashboardLayout.jsx   # Main layout with navigation
│   │   │
│   │   ├── context/
│   │   │   └── AuthContext.jsx       # Authentication context
│   │   │
│   │   ├── pages/
│   │   │   ├── LandingPage.jsx       # Home/landing page
│   │   │   ├── Login.jsx             # Login page
│   │   │   ├── Register.jsx          # Registration page
│   │   │   ├── Dashboard.jsx         # User dashboard
│   │   │   ├── Templates.jsx         # Browse templates
│   │   │   ├── ContentGenerator.jsx  # Content generation interface
│   │   │   ├── BrandVoice.jsx        # Brand voice setup
│   │   │   └── History.jsx           # Content history
│   │   │
│   │   ├── services/
│   │   │   └── api.js                # API service layer
│   │   │
│   │   ├── App.jsx                   # Main app component with routing
│   │   ├── main.jsx                  # React entry point
│   │   └── index.css                 # Global styles with Tailwind
│   │
│   ├── index.html                    # HTML entry point
│   ├── package.json                  # Frontend dependencies
│   ├── vite.config.js                # Vite configuration
│   ├── tailwind.config.js            # Tailwind CSS configuration
│   └── postcss.config.js             # PostCSS configuration
│
├── README.md                         # Complete documentation
├── QUICKSTART.md                     # Quick setup guide
└── PROJECT_STRUCTURE.md              # This file
```

## Key Files Explained

### Backend

**server.js**
- Main Express server
- Middleware configuration
- Route mounting
- Error handling

**routes/auth.js**
- User registration
- User login
- Get current user
- In-memory user storage

**routes/content.js**
- Generate content
- Improve content
- Generate variations
- Content history
- Delete content

**routes/templates.js**
- 8 predefined templates
- Template categories
- Template retrieval

**routes/brand.js**
- Save brand voice
- Retrieve brand voice
- Delete brand voice

**services/openai.js**
- OpenAI API integration
- Prompt building
- Content generation
- Template processing

**middleware/auth.js**
- JWT verification
- Protected route middleware

### Frontend

**App.jsx**
- React Router setup
- Protected routes
- Authentication provider

**pages/LandingPage.jsx**
- Hero section
- Features showcase
- Template overview
- CTAs

**pages/Dashboard.jsx**
- Quick actions
- Getting started guide
- Pro tips

**pages/Templates.jsx**
- Template grid
- Category filtering
- Template selection

**pages/ContentGenerator.jsx**
- Dynamic form generation
- Content creation
- Real-time output
- Copy functionality

**pages/BrandVoice.jsx**
- Brand voice setup
- Voice customization
- Tips sidebar

**pages/History.jsx**
- Content history list
- Copy/delete actions
- Empty state handling

**context/AuthContext.jsx**
- User state management
- Login/register functions
- Token management
- Protected route logic

**services/api.js**
- Axios configuration
- API endpoints
- Token interceptor
- Error handling

## Data Flow

1. **User Registration/Login**
   - Frontend sends credentials to `/api/auth/register` or `/api/auth/login`
   - Backend validates and returns JWT token
   - Token stored in localStorage
   - Token sent with all subsequent requests

2. **Content Generation**
   - User selects template or enters prompt
   - Frontend sends request to `/api/content/generate`
   - Backend processes with Gemini (Google Generative) API
   - Generated content returned and displayed
   - Content saved to history

3. **Brand Voice**
   - User configures brand settings
   - Settings sent to `/api/brand/voice`
   - Backend stores voice configuration
   - Voice applied to all future generations

## Technology Choices

### Why React?
- Component-based architecture
- Rich ecosystem
- Excellent for complex UIs
- Fast development with Vite

### Why Express?
- Minimal and flexible
- Large ecosystem
- Easy to learn
- Perfect for REST APIs

### Why Tailwind CSS?
- Utility-first approach
- Rapid development
- Consistent design
- Easy customization

### Why Gemini / Google Generative?
- Powerful language models and integration with Google Cloud
- Flexible authentication (API keys or service accounts)
- Good performance and managed infrastructure

## Security Considerations

1. **Authentication**: JWT tokens with expiration
2. **Password Security**: bcrypt hashing
3. **Rate Limiting**: Prevents API abuse
4. **CORS**: Configured for frontend origin
5. **Helmet**: Security headers
6. **Input Validation**: Required fields validation

## Storage

Current implementation uses **in-memory storage** for:
- Users
- Content history
- Brand voices

**Note:** Data is lost when server restarts. For production, implement:
- MongoDB (recommended for this app)
- PostgreSQL
- MySQL
- Any other database

## Scalability

### Current Limitations
- In-memory storage
- Single server instance
- No caching

### Production Recommendations
1. Add database (MongoDB/PostgreSQL)
2. Implement Redis caching
3. Add load balancing
4. Use CDN for static assets
5. Implement rate limiting per user
6. Add queue system for long tasks
7. Implement logging system
8. Add monitoring (Sentry, DataDog)

## Extending the Application

### Add New Template
1. Edit `backend/routes/templates.js`
2. Add template object with fields
3. Update `backend/services/openai.js` buildPrompt method

### Add New Page
1. Create component in `frontend/src/pages/`
2. Add route in `frontend/src/App.jsx`
3. Add navigation link in `DashboardLayout.jsx`

### Add New API Endpoint
1. Add route in appropriate `backend/routes/` file
2. Add corresponding function in `frontend/src/services/api.js`
3. Use in components

## Development Workflow

1. Start backend server
2. Start frontend dev server
3. Make changes
4. Hot reload happens automatically
5. Test in browser
6. Commit changes

## Production Build

### Backend
```bash
cd backend
npm start
```

### Frontend
```bash
cd frontend
npm run build
# Deploy the 'dist' folder
```
