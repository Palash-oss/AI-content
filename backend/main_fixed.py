from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from dotenv import load_dotenv
import os
import traceback

from routes import auth, content, templates, brand

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="ContentAI API",
    description="AI-powered content generation platform",
    version="1.0.0"
)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS middleware - UPDATED for better compatibility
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

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(content.router, prefix="/api/content", tags=["Content"])
app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
app.include_router(brand.router, prefix="/api/brand", tags=["Brand Voice"])

# Health check endpoint
@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "ContentAI API is running",
        "ai_provider": "Google Gemini"
    }

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "ContentAI API",
        "docs": "/docs",
        "health": "/api/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main_fixed:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        reload=True
    )
