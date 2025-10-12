from fastapi import APIRouter, HTTPException, Depends, Header
from pydantic import BaseModel
from typing import List, Optional
from services.influencers_service import search_influencers, generate_outreach_message
from database import get_database
from bson import ObjectId
from datetime import datetime
import firebase_admin.auth as firebase_auth

router = APIRouter()

# Authentication dependency
async def get_current_user(authorization: str = Header(None)):
    if not authorization or not authorization.startswith('Bearer '):
        raise HTTPException(status_code=401, detail="Missing or invalid authorization header")
    
    token = authorization.split('Bearer ')[1]
    try:
        decoded_token = firebase_auth.verify_id_token(token)
        return decoded_token['uid']
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid authentication token")


class InfluencerSearchRequest(BaseModel):
    city: str
    niche: str
    platform: Optional[str] = "Instagram"


class OutreachMessageRequest(BaseModel):
    influencer: dict
    brand_name: str
    campaign_details: str


class SavedOutreachRequest(BaseModel):
    influencer: dict
    message: str
    brand_name: str
    campaign_details: str


@router.post("/api/influencers/search")
async def search_local_influencers(
    request: InfluencerSearchRequest,
    user_id: str = Depends(get_current_user)
):
    """
    Search for influencers in a specific city and niche using Groq
    """
    try:
        influencers = await search_influencers(
            city=request.city,
            niche=request.niche,
            platform=request.platform
        )
        
        return {
            "success": True,
            "influencers": influencers,
            "count": len(influencers)
        }
    except Exception as e:
        print(f"Error in search_local_influencers: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/api/influencers/generate-message")
async def create_outreach_message(
    request: OutreachMessageRequest,
    user_id: str = Depends(get_current_user)
):
    """
    Generate a personalized outreach message for an influencer
    """
    try:
        message = await generate_outreach_message(
            influencer=request.influencer,
            brand_name=request.brand_name,
            campaign_details=request.campaign_details
        )
        
        return {
            "success": True,
            "message": message
        }
    except Exception as e:
        print(f"Error in create_outreach_message: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/api/influencers/save-outreach")
async def save_outreach_campaign(
    request: SavedOutreachRequest,
    user_id: str = Depends(get_current_user)
):
    """
    Save an outreach campaign to the database
    """
    try:
        db = get_database()
        
        outreach_data = {
            "user_id": user_id,
            "influencer": request.influencer,
            "message": request.message,
            "brand_name": request.brand_name,
            "campaign_details": request.campaign_details,
            "status": "pending",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        # MongoDB insert_one returns a result object synchronously
        result = db.outreach_campaigns.insert_one(outreach_data)
        
        return {
            "success": True,
            "campaign_id": str(result.inserted_id),
            "message": "Outreach campaign saved successfully"
        }
    except Exception as e:
        print(f"Error in save_outreach_campaign: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/api/influencers/campaigns")
async def get_user_campaigns(user_id: str = Depends(get_current_user)):
    """
    Get all outreach campaigns for the current user
    """
    try:
        db = get_database()
        
        campaigns = list(db.outreach_campaigns.find(
            {"user_id": user_id}
        ).sort("created_at", -1))
        
        # Convert ObjectId to string
        for campaign in campaigns:
            campaign["_id"] = str(campaign["_id"])
            campaign["created_at"] = campaign["created_at"].isoformat()
            campaign["updated_at"] = campaign["updated_at"].isoformat()
        
        return {
            "success": True,
            "campaigns": campaigns
        }
    except Exception as e:
        print(f"Error in get_user_campaigns: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))