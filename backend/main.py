from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import connect_to_mongo, close_mongo_connection
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import connect_to_mongo, close_mongo_connection
import os
from dotenv import load_dotenv
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import requests
import io
import base64

from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import requests
import io
import base64

load_dotenv()

from routes import auth, content, templates, brand, trending_songs, sponsorship, campaigns, market_research, influencer_outreach, posting_schedule

# Initialize FastAPI app
app = FastAPI(title="ContentAI API", version="2.0.0")

# CORS
# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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

# Include routers - Register all routes
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(content.router, prefix="/api/content", tags=["Content"])
app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
app.include_router(brand.router, prefix="/api/brand", tags=["Brand Voice"])
app.include_router(trending_songs.router, prefix="/api/trending-songs", tags=["Trending Songs"])
app.include_router(sponsorship.router, prefix="/api/sponsorship", tags=["Sponsorship"])
app.include_router(campaigns.router, prefix="/api/campaigns", tags=["Campaigns"])
app.include_router(market_research.router, prefix="/api/market-research", tags=["Market Research"])
app.include_router(influencer_outreach.router, prefix="/api/influencers", tags=["Influencer Outreach"])
app.include_router(posting_schedule.router, prefix="/api/schedule", tags=["Posting Schedule"])

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()
    print("✅ MongoDB connected")
    await connect_to_mongo()
    print("✅ MongoDB connected")
    
    from routes import auth as auth_routes, content, templates, brand, campaigns, images
    from routes import auth as auth_routes, content, templates, brand, campaigns, images
    
    app.include_router(auth_routes.router, prefix="/api/auth", tags=["Authentication"])
    app.include_router(content.router, prefix="/api/content", tags=["Content"])
    app.include_router(templates.router, prefix="/api/templates", tags=["Templates"])
    app.include_router(brand.router, prefix="/api/brand", tags=["Brand Voice"])
    app.include_router(campaigns.router, prefix="/api/campaigns", tags=["Campaigns"])
    app.include_router(images.router, prefix="/api/images", tags=["Images"])
    print("\n" + "="*60)
    print("🚀 ContentAI API Starting...")
    print("="*60)
    
    from database import test_connection
    await test_connection()
    
    print("✅ All routes registered")

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()
    print("="*60)
    print(f"📡 API running on: http://localhost:{os.getenv('PORT', 8000)}")
    print(f"📚 Docs available at: http://localhost:{os.getenv('PORT', 8000)}/docs")
    print("="*60 + "\n")

@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "message": "ContentAI API is running with all advanced features",
        "ai_provider": "Google Gemini",
        "database": "MongoDB Atlas",
        "auth": "Firebase",
        "features": [
            "content_generation", 
            "campaign_generation", 
            "brand_voice",
            "market_research",
            "web_scraping",
            "influencer_identification",
            "personalized_outreach",
            "automated_posting_schedule",
            "channel_strategy_optimization",
            "real_time_market_data",
            "competitor_analysis",
            "sentiment_analysis"
        ],
        "version": "2.0.0",
        "new_endpoints": {
            "market_research": "/api/market-research",
            "influencer_outreach": "/api/influencers",
            "posting_schedule": "/api/schedule"
        }
    }

@app.get("/")
async def root():
    return {"message": "ContentAI API v2.0", "status": "running"}

class ImagePrompt(BaseModel):
    prompt: str

@app.post("/generate-image")
async def generate_image(request: ImagePrompt):
    try:
        # Get API key from environment
        api_key = os.getenv("STABILITY_API_KEY")
        
        if not api_key:
            raise HTTPException(status_code=500, detail="STABILITY_API_KEY not configured")
        
        # Call Stability AI API
        response = requests.post(
            "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            json={
                "text_prompts": [
                    {
                        "text": request.prompt,
                        "weight": 1
                    }
                ],
                "cfg_scale": 7,
                "height": 1024,
                "width": 1024,
                "samples": 1,
                "steps": 30,
            },
        )
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code, 
                detail=f"Image generation failed: {response.text}"
            )
        
        # Extract image from response
        data = response.json()
        image_data = base64.b64decode(data["artifacts"][0]["base64"])
        
        return StreamingResponse(io.BytesIO(image_data), media_type="image/png")
    
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"API request failed: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    return {"message": "ContentAI API v2.0", "status": "running"}

class ImagePrompt(BaseModel):
    prompt: str

@app.post("/generate-image")
async def generate_image(request: ImagePrompt):
    try:
        # Get API key from environment
        api_key = os.getenv("STABILITY_API_KEY")
        
        if not api_key:
            raise HTTPException(status_code=500, detail="STABILITY_API_KEY not configured")
        
        # Call Stability AI API
        response = requests.post(
            "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
            },
            json={
                "text_prompts": [
                    {
                        "text": request.prompt,
                        "weight": 1
                    }
                ],
                "cfg_scale": 7,
                "height": 1024,
                "width": 1024,
                "samples": 1,
                "steps": 30,
            },
        )
        
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code, 
                detail=f"Image generation failed: {response.text}"
            )
        
        # Extract image from response
        data = response.json()
        image_data = base64.b64decode(data["artifacts"][0]["base64"])
        
        return StreamingResponse(io.BytesIO(image_data), media_type="image/png")
    
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"API request failed: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    uvicorn.run(app, host="0.0.0.0", port=8000)
