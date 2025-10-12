from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId

from utils.auth import get_current_user
from services.influencer_service import influencer_service, InfluencerSearchFilters, Platform
from services.outreach_service import outreach_service, CampaignContext
from database import get_content_collection

router = APIRouter()


class InfluencerSearchRequest(BaseModel):
    query: str
    platforms: List[str] = ["twitter", "youtube"]
    min_followers: int = 1000
    max_followers: int = 10000000
    min_engagement_rate: float = 1.0
    max_engagement_rate: float = 20.0
    niches: Optional[List[str]] = None
    location: Optional[str] = None
    verified_only: bool = False


class OutreachCampaignRequest(BaseModel):
    brand_name: str
    product_service: str
    campaign_goal: str
    campaign_type: str = "brand_awareness"
    budget_range: Optional[str] = None
    timeline: Optional[str] = None
    key_message: Optional[str] = None
    compensation_type: str = "negotiable"
    target_audience: Optional[str] = None


class GenerateOutreachRequest(BaseModel):
    influencer_ids: List[str]
    campaign_context: Dict[str, Any]


class BulkOutreachRequest(BaseModel):
    influencer_ids: List[str]
    campaign_context: Dict[str, Any]
    template_type: Optional[str] = None


@router.post("/search-influencers")
async def search_influencers(
    request: InfluencerSearchRequest,
    current_user: dict = Depends(get_current_user)
):
    """Search for influencers across multiple platforms"""
    try:
        print(f"\n{'='*60}")
        print(f"🔍 Influencer search from user: {current_user['email']}")
        print(f"📝 Query: {request.query}")
        print(f"📱 Platforms: {request.platforms}")
        
        # Convert request to InfluencerSearchFilters
        filters = InfluencerSearchFilters(
            min_followers=request.min_followers,
            max_followers=request.max_followers,
            min_engagement_rate=request.min_engagement_rate,
            max_engagement_rate=request.max_engagement_rate,
            niches=request.niches,
            location=request.location,
            verified_only=request.verified_only
        )
        
        # Convert platform strings to Platform enums
        platforms = [Platform(p) for p in request.platforms]
        
        # Search influencers
        results = await influencer_service.search_influencers(
            query=request.query,
            platforms=platforms,
            filters=filters
        )
        
        print(f"✅ Found {sum(len(v) for v in results.values())} influencers")
        print(f"{'='*60}\n")
        
        return {
            "success": True,
            "data": {
                "results": results,
                "total": sum(len(v) for v in results.values())
            }
        }
        
    except Exception as e:
        print(f"❌ Search error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/influencer/{platform}/{influencer_id}")
async def get_influencer_details(
    platform: str,
    influencer_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get detailed information about a specific influencer"""
    try:
        platform_enum = Platform(platform)
        influencer = await influencer_service.get_influencer_details(
            platform=platform_enum,
            influencer_id=influencer_id
        )
        
        if not influencer:
            raise HTTPException(status_code=404, detail="Influencer not found")
        
        return {
            "success": True,
            "data": influencer
        }
        
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid platform")
    except Exception as e:
        print(f"❌ Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/rank-influencers")
async def rank_influencers(
    influencer_ids: List[str],
    campaign_goal: str = "brand_awareness",
    current_user: dict = Depends(get_current_user)
):
    """Rank influencers based on campaign goals"""
    try:
        ranked = await influencer_service.rank_influencers(
            influencer_ids=influencer_ids,
            campaign_goal=campaign_goal
        )
        
        return {
            "success": True,
            "data": {
                "ranked_influencers": ranked
            }
        }
        
    except Exception as e:
        print(f"❌ Ranking error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-outreach")
async def generate_outreach(
    request: GenerateOutreachRequest,
    current_user: dict = Depends(get_current_user)
):
    """Generate personalized outreach messages for selected influencers"""
    try:
        print(f"\n{'='*60}")
        print(f"✉️ Generating outreach for {len(request.influencer_ids)} influencers")
        
        # Convert campaign context dict to CampaignContext object
        campaign_context = CampaignContext(**request.campaign_context)
        
        # Generate outreach messages
        messages = await outreach_service.generate_outreach_messages(
            influencer_ids=request.influencer_ids,
            campaign_context=campaign_context
        )
        
        print(f"✅ Generated {len(messages)} outreach messages")
        print(f"{'='*60}\n")
        
        return {
            "success": True,
            "data": {
                "outreach_messages": messages,
                "total": len(messages)
            }
        }
        
    except Exception as e:
        print(f"❌ Outreach generation error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk-outreach")
async def bulk_outreach(
    request: BulkOutreachRequest,
    current_user: dict = Depends(get_current_user)
):
    """Generate bulk outreach messages with templates"""
    try:
        campaign_context = CampaignContext(**request.campaign_context)
        
        messages = await outreach_service.generate_bulk_outreach(
            influencer_ids=request.influencer_ids,
            campaign_context=campaign_context,
            template_type=request.template_type
        )
        
        return {
            "success": True,
            "data": {
                "messages": messages,
                "total": len(messages)
            }
        }
        
    except Exception as e:
        print(f"❌ Bulk outreach error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/outreach-templates")
@router.get("/templates")
async def get_outreach_templates(
    current_user: dict = Depends(get_current_user)
):
    """Get available outreach message templates"""
    try:
        templates = outreach_service.get_templates()
        
        return {
            "success": True,
            "data": {
                "templates": templates
            }
        }
        
    except Exception as e:
        print(f"❌ Templates error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/campaigns")
async def get_campaigns(
    current_user: dict = Depends(get_current_user)
):
    """Get user's influencer outreach campaigns"""
    try:
        content_col = get_content_collection()
        if content_col is None:
            raise HTTPException(status_code=503, detail="Database not available")
        
        cursor = content_col.find({
            "user_id": current_user["uid"],
            "type": "influencer_campaign"
        }).sort("created_at", -1)
        
        campaigns = await cursor.to_list(length=None)
        
        for campaign in campaigns:
            campaign["_id"] = str(campaign["_id"])
        
        return {
            "success": True,
            "data": {
                "campaigns": campaigns,
                "total": len(campaigns)
            }
        }
        
    except Exception as e:
        print(f"❌ Campaigns error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/campaign/{campaign_id}")
async def get_campaign(
    campaign_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get specific campaign details"""
    try:
        content_col = get_content_collection()
        if content_col is None:
            raise HTTPException(status_code=503, detail="Database not available")
        
        campaign = await content_col.find_one({
            "_id": ObjectId(campaign_id),
            "user_id": current_user["uid"],
            "type": "influencer_campaign"
        })
        
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        
        campaign["_id"] = str(campaign["_id"])
        
        return {
            "success": True,
            "data": campaign
        }
        
    except Exception as e:
        print(f"❌ Campaign fetch error: {e}")
        raise HTTPException(status_code=500, detail=str(e))