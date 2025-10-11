# 🚀 Quick Start Guide - FastAPI + Gemini Edition

## Get up and running in 5 minutes!

### Step 1: Install Backend Dependencies (Python)

Open PowerShell in the backend directory:

```bash
cd C:\Users\Palash\ai-content-platform\backend

# Create virtual environment
python -m venv venv

# Activate it (PowerShell)
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies

Open another PowerShell window:

```bash
cd C:\Users\Palash\ai-content-platform\frontend
npm install
```

### Step 3: Get Your Google Gemini API Key

1. Go to: https://makersuite.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key (starts with "AI...")
5. Save it - you'll need it in the next step!

**Note**: Gemini is FREE with no credit card required! 🎉

### Step 4: Configure Environment Variables

1. Open this file: `C:\Users\Palash\ai-content-platform\backend\.env`
2. Replace `your_gemini_api_key_here` with your actual API key:
   ```
   GEMINI_API_KEY=AIzaSyC...your-actual-key-here
   ```
3. Save the file

### Step 5: Start the Servers

**Terminal 1 - Backend (FastAPI):**
```bash
cd C:\Users\Palash\ai-content-platform\backend
python start.py
```

Wait for:
```
🚀 Starting server on http://localhost:5000
📚 API Documentation: http://localhost:5000/docs
```

**Terminal 2 - Frontend (React):**
```bash
cd C:\Users\Palash\ai-content-platform\frontend
npm run dev
```

Wait for: `Local: http://localhost:3000/`

### Step 6: Open in Browser

```
http://localhost:3000
```

### Step 7: Create Your Account

1. Click "Get Started" or "Register"
2. Fill in your details
3. Click "Create Account"

### Step 8: Start Creating!

1. Go to **Templates** - Choose a content template
2. Fill in the form - Provide the required information
3. Click **Generate Content** - Watch Gemini AI create your content!
4. **Copy** and use anywhere!

## 🎉 You're Ready!

That's it! You now have a fully functional AI content generation platform powered by FastAPI and Google Gemini.

## 🆕 What's Different?

- ✅ **Backend**: Now using FastAPI (Python) instead of Express (Node.js)
- ✅ **AI**: Using Google Gemini instead of OpenAI (FREE!)
- ✅ **Docs**: Visit http://localhost:5000/docs for interactive API documentation
- ✅ **Virtual Env**: Using Python virtual environment for dependencies

## Quick Troubleshooting

**Problem:** "python: command not found"
- **Solution:** Install Python 3.8+ from https://www.python.org/downloads/

**Problem:** Backend won't start
- **Solution:** 
  1. Make sure virtual environment is activated
  2. Check that you added your Gemini API key in `.env`
  3. Run `pip install -r requirements.txt` again

**Problem:** "venv\Scripts\Activate.ps1 cannot be loaded"
- **Solution:** Run this in PowerShell as Administrator:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

**Problem:** Frontend shows errors
- **Solution:** Make sure the backend is running first (Terminal 1)

**Problem:** Gemini API error
- **Solution:** 
  - Check your API key is correct in `.env`
  - Verify at https://makersuite.google.com/app/apikey

## 💡 Pro Tips

- Check out the **automatic API documentation** at http://localhost:5000/docs
- The FastAPI backend has **interactive testing** built-in!
- Google Gemini is **FREE** with generous limits
- Use Python virtual environment to keep dependencies clean

## Need Help?

Check:
- `README_FASTAPI.md` for full documentation
- http://localhost:5000/docs for API documentation
- Python logs in Terminal 1 for error details

Happy content creating with FastAPI and Gemini! 🎊🤖
