from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import traceback

<<<<<<< Updated upstream
=======
from routes import auth, content, templates, brand, trending_songs, sponsorship

# Initialize FastAPI app
>>>>>>> Stashed changes
app = FastAPI(
    title="ContentAI API",
    description="AI-powered content generation platform",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"]
)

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

<<<<<<< Updated upstream
@app.on_event("startup")
async def startup_event():
    print("\n" + "="*60)
    print("🚀 ContentAI API Starting...")
    print("="*60)
    
    from database import test_connection
    await test_connection()
    
    from utils import auth
    
    from routes import auth as auth_routes, content, templates, brand, campaigns
    
    app.include_router(auth_routes.router, prefix="/api/auth", tags=["Authentication"])
    app.include_router(content.router, prefix="/api/content", tags=["Content"])
    app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
    app.include_router(brand.router, prefix="/api/brand", tags=["Brand Voice"])
    app.include_router(campaigns.router, prefix="/api/campaigns", tags=["Campaigns"])
    
    print("✅ All routes registered")
    print("="*60)
    print(f"📡 API running on: http://localhost:{os.getenv('PORT', 8000)}")
    print(f"📚 Docs available at: http://localhost:{os.getenv('PORT', 8000)}/docs")
    print("="*60 + "\n")
=======
# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(content.router, prefix="/api/content", tags=["Content"])
app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
app.include_router(brand.router, prefix="/api/brand", tags=["Brand Voice"])
app.include_router(trending_songs.router, prefix="/api/trending-songs", tags=["Trending Songs"])
app.include_router(sponsorship.router, prefix="/api/sponsorship", tags=["Sponsorship"])
>>>>>>> Stashed changes

@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "ContentAI API is running",
        "ai_provider": "Google Gemini",
        "database": "MongoDB Atlas",
        "auth": "Firebase",
        "features": ["content_generation", "campaign_generation", "brand_voice"]
    }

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
