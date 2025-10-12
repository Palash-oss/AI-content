import os
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, JSONResponse
from dotenv import load_dotenv
import firebase_admin
from firebase_admin import credentials
import json
from database import connect_to_mongo, close_mongo_connection, get_database
from pymongo import MongoClient
from pydantic import BaseModel
import requests
import io
import base64
import traceback

# Load environment variables
load_dotenv()

# Import routes
from routes import (
    auth, 
    content, 
    templates, 
    brand, 
    campaigns, 
    market_research, 
    trending_songs, 
    posting_schedule, 
    influencer_outreach,
    images,
    video_generation
)

# Initialize Firebase Admin
firebase_creds = {
    "type": "service_account",
    "project_id": os.getenv("FIREBASE_PROJECT_ID"),
    "private_key_id": os.getenv("FIREBASE_PRIVATE_KEY_ID"),
    "private_key": os.getenv("FIREBASE_PRIVATE_KEY").replace('\\n', '\n') if os.getenv("FIREBASE_PRIVATE_KEY") else None,
    "client_email": os.getenv("FIREBASE_CLIENT_EMAIL"),
    "client_id": os.getenv("FIREBASE_CLIENT_ID"),
    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    "token_uri": "https://oauth2.googleapis.com/token",
    "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    "client_x509_cert_url": os.getenv("FIREBASE_CERT_URL")
}

if not firebase_admin._apps:
    cred = credentials.Certificate(firebase_creds)
    firebase_admin.initialize_app(cred)
    print(f"✅ Firebase Admin initialized for project: {os.getenv('FIREBASE_PROJECT_ID')}")

# Initialize FastAPI app
app = FastAPI(
    title="Content AI API",
    description="AI-powered content generation platform",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("FRONTEND_URL", "http://localhost:3000")],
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

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()
    print("✅ Server started successfully!")

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()
    print("👋 Server shutdown complete")

@app.get("/")
async def root():
    return {
        "message": "Content AI API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(content.router, prefix="/api/content", tags=["content"])
app.include_router(templates.router, prefix="/api/templates", tags=["templates"])
app.include_router(brand.router, prefix="/api/brand", tags=["brand"])
app.include_router(campaigns.router, prefix="/api/campaigns", tags=["campaigns"])
app.include_router(market_research.router, prefix="/api/market-research", tags=["market-research"])
app.include_router(trending_songs.router, prefix="/api/trending-songs", tags=["trending-songs"])
app.include_router(posting_schedule.router, prefix="/api/posting-schedule", tags=["posting-schedule"])
app.include_router(influencer_outreach.router, tags=["influencers"])
app.include_router(images.router, prefix="/api/images", tags=["images"])
app.include_router(video_generation.router, prefix="/api/video-generator", tags=["video-generator"])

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
