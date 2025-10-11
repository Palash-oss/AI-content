from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import traceback

# Initialize FastAPI app
app = FastAPI(
    title="ContentAI API",
    description="AI-powered content generation platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins in development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"]
)

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print(f"❌ Error: {exc}")
    print(traceback.format_exc())
    return JSONResponse(
        status_code=500,
        content={
            "error": str(exc),
            "detail": "Internal server error. Check backend logs."
        }
    )

# Startup event
@app.on_event("startup")
async def startup_event():
    print("\n" + "="*60)
    print("🚀 ContentAI API Starting...")
    print("="*60)
    
    # Import and test database connection
    from database import test_connection
    await test_connection()
    
    # Import and initialize Firebase (this will print Firebase connection status)
    from utils import auth
    
    # Import routes
    from routes import auth as auth_routes, content, templates, brand
    
    # Include routers
    app.include_router(auth_routes.router, prefix="/api/auth", tags=["Authentication"])
    app.include_router(content.router, prefix="/api/content", tags=["Content"])
    app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
    app.include_router(brand.router, prefix="/api/brand", tags=["Brand Voice"])
    
    print("✅ All routes registered")
    print("="*60)
    print(f"📡 API running on: http://localhost:{os.getenv('PORT', 8000)}")
    print(f"📚 Docs available at: http://localhost:{os.getenv('PORT', 8000)}/docs")
    print("="*60 + "\n")

# Health check endpoint
@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "ContentAI API is running",
        "ai_provider": "Google Gemini",
        "database": "MongoDB Atlas",
        "auth": "Firebase"
    }

# Root endpoint
@app.get("/")
async def root():
    return {"message": "ContentAI API is running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )
