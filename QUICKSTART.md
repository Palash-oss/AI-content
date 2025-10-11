# 🚀 Quick Start Guide

## Get up and running in 5 minutes!

### Step 1: Install Dependencies

Open two terminal windows:

**Terminal 1 - Backend:**
```bash
cd C:\Users\Palash\ai-content-platform\backend
npm install
```

**Terminal 2 - Frontend:**
```bash
cd C:\Users\Palash\ai-content-platform\frontend
npm install
```

### Step 2: Setup Environment Variables

1. Navigate to `backend` folder
2. Create a file named `.env` (copy from `.env.example`)
3. Add your OpenAI API key:

```env
PORT=5000
NODE_ENV=development
FRONTEND_URL=http://localhost:3000
OPENAI_API_KEY=sk-your-openai-api-key-here
JWT_SECRET=my-super-secret-jwt-key-12345
```

**Where to get OpenAI API Key:**
- Go to https://platform.openai.com/api-keys
- Sign up or login
- Create a new API key
- Copy and paste it in your `.env` file

### Step 3: Start the Servers

**Terminal 1 - Start Backend:**
```bash
cd C:\Users\Palash\ai-content-platform\backend
npm start
```

Wait for: `🚀 Server is running on port 5000`

**Terminal 2 - Start Frontend:**
```bash
cd C:\Users\Palash\ai-content-platform\frontend
npm run dev
```

Wait for: `Local: http://localhost:3000/`

### Step 4: Open the Application

Open your browser and go to:
```
http://localhost:3000
```

### Step 5: Create an Account

1. Click "Get Started" or "Register"
2. Fill in your details
3. Click "Create Account"

### Step 6: Start Creating!

1. Go to **Brand Voice** - Set up your brand identity (optional but recommended)
2. Go to **Templates** - Choose a content template
3. Fill in the form - Provide the required information
4. Click **Generate Content** - Watch the AI create your content!
5. **Copy** the generated content and use it anywhere

## 🎉 You're Ready!

That's it! You now have a fully functional AI content generation platform.

## Quick Troubleshooting

**Problem:** Backend won't start
- **Solution:** Make sure you created the `.env` file with your OpenAI API key

**Problem:** Frontend shows errors
- **Solution:** Make sure the backend is running first (Terminal 1)

**Problem:** "API Key error" when generating
- **Solution:** Check that your OpenAI API key is correct in the `.env` file

**Problem:** Port already in use
- **Solution:** Close other apps using port 5000 or 3000, or change the ports in the config files

## Need Help?

Check the full README.md for detailed documentation!
