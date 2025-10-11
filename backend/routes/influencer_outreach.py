from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId

from utils.auth import get_current_user
from services.influencer_service import influencer_service, InfluencerSearchFilters, Platform
from services.outreach_service import outreach_service, CampaignContext
from database import content_collection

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
    campaign_hashtags: Optional[List[str]] = None


class GenerateOutreachRequest(BaseModel):
    influencer_ids: List[str]
    campaign_context: OutreachCampaignRequest
    sender_name: str = "Marketing Team"
    template_preference: Optional[str] = None


class BulkOutreachRequest(BaseModel):
    search_criteria: InfluencerSearchRequest
    campaign_context: OutreachCampaignRequest
    max_influencers: int = 50
    sender_name: str = "Marketing Team"


@router.post("/search-influencers")
async def search_influencers(
    request: InfluencerSearchRequest,
    current_user: dict = Depends(get_current_user),
):
    try:
        platforms = []
        for p in request.platforms:
            try:
                platforms.append(Platform(p.lower()))
            except ValueError:
                continue

        filters = InfluencerSearchFilters(
            min_followers=request.min_followers,
            max_followers=request.max_followers,
            min_engagement_rate=request.min_engagement_rate,
            max_engagement_rate=request.max_engagement_rate,
            niches=request.niches,
            location=request.location,
            verified_only=request.verified_only,
            platforms=platforms,
        )

        results = await influencer_service.search_influencers(
            query=request.query, filters=filters, platforms=platforms
        )

        serialized_results: Dict[str, List[Dict[str, Any]]] = {}
        total_influencers = 0
        for platform_enum, influencers in results.items():
            platform_list = []
            for inf in influencers:
                platform_list.append(
                    {
                        "id": inf.id,
                        "username": inf.username,
                        "display_name": inf.display_name,
                        "platform": inf.platform.value,
                        "followers_count": inf.followers_count,
                        "following_count": getattr(inf, "following_count", None),
                        "posts_count": getattr(inf, "posts_count", None),
                        "engagement_rate": inf.engagement_rate,
                        "bio": getattr(inf, "bio", None),
                        "profile_image_url": getattr(inf, "profile_image_url", None),
                        "verified": getattr(inf, "verified", False),
                        "niche": getattr(inf, "niche", None),
                        "location": getattr(inf, "location", None),
                        "website": getattr(inf, "website", None),
                        "estimated_reach": getattr(inf, "estimated_reach", None),
                        "collaboration_rate": getattr(inf, "collaboration_rate", None),
                    }
                )
            serialized_results[platform_enum.value] = platform_list
            total_influencers += len(platform_list)

        return {
            "success": True,
            "data": {
                "results": serialized_results,
                "search_criteria": {
                    "query": request.query,
                    "platforms": request.platforms,
                    "filters": {
                        "min_followers": request.min_followers,
                        "max_followers": request.max_followers,
                        "min_engagement_rate": request.min_engagement_rate,
                        "max_engagement_rate": request.max_engagement_rate,
                        "niches": request.niches,
                        "verified_only": request.verified_only,
                    },
                },
            },
            "total_influencers": total_influencers,
            "platforms_searched": len(platforms),
            "message": "Influencer search completed successfully",
        }

    except Exception as e:
        print(f"❌ Error in influencer search: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/influencer/{platform}/{influencer_id}")
async def get_influencer_details(
    platform: str, influencer_id: str, current_user: dict = Depends(get_current_user)
):
    try:
        try:
            platform_enum = Platform(platform.lower())
        except ValueError:
            raise HTTPException(status_code=400, detail=f"Unknown platform: {platform}")

        influencer = await influencer_service.get_influencer_details(
            platform=platform_enum, user_id=influencer_id
        )

        if not influencer:
            raise HTTPException(status_code=404, detail="Influencer not found")

        return {
            "success": True,
            "data": {
                "id": influencer.id,
                "username": influencer.username,
                "display_name": influencer.display_name,
                "platform": influencer.platform.value,
                "followers_count": influencer.followers_count,
                "following_count": getattr(influencer, "following_count", None),
                "posts_count": getattr(influencer, "posts_count", None),
                "engagement_rate": influencer.engagement_rate,
                "bio": getattr(influencer, "bio", None),
                "profile_image_url": getattr(influencer, "profile_image_url", None),
                "verified": getattr(influencer, "verified", False),
                "niche": getattr(influencer, "niche", None),
                "location": getattr(influencer, "location", None),
                "website": getattr(influencer, "website", None),
                "estimated_reach": getattr(influencer, "estimated_reach", None),
                "collaboration_rate": getattr(influencer, "collaboration_rate", None),
            },
            "message": "Influencer details retrieved successfully",
        }

    except Exception as e:
        print(f"❌ Error getting influencer details: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/rank-influencers")
async def rank_influencers(
    influencer_ids: List[str],
    campaign_budget: Optional[float] = None,
    campaign_niche: Optional[str] = None,
    current_user: dict = Depends(get_current_user),
):
    try:
        # Placeholder ranking logic
        return {
            "success": True,
            "data": {
                "ranked_influencers": influencer_ids,
                "ranking_criteria": {
                    "campaign_budget": campaign_budget,
                    "campaign_niche": campaign_niche,
                    "weights": {
                        "engagement_rate": 0.4,
                        "collaboration_rate": 0.25,
                        "follower_count": 0.2,
                        "niche_match": 0.15,
                    },
                },
            },
            "message": "Influencer ranking completed successfully",
        }
    except Exception as e:
        print(f"❌ Error ranking influencers: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-outreach")
async def generate_outreach_messages(
    request: GenerateOutreachRequest, current_user: dict = Depends(get_current_user)
):
    try:
        campaign_context = CampaignContext(
            brand_name=request.campaign_context.brand_name,
            product_service=request.campaign_context.product_service,
            campaign_goal=request.campaign_context.campaign_goal,
            campaign_type=request.campaign_context.campaign_type,
            budget_range=request.campaign_context.budget_range,
            timeline=request.campaign_context.timeline,
            key_message=request.campaign_context.key_message,
            compensation_type=request.campaign_context.compensation_type,
            target_audience=request.campaign_context.target_audience,
            campaign_hashtags=request.campaign_context.campaign_hashtags or [],
        )

        outreach_messages: List[Dict[str, Any]] = []
        for idx, influencer_id in enumerate(request.influencer_ids):
            msg_text = (
                f"Hi there!\n\nWe'd love to collaborate with you on our "
                f"{campaign_context.product_service} campaign for {campaign_context.brand_name}. "
                f"Your content aligns with our brand values and our goal of {campaign_context.campaign_goal}.\n\n"
                f"We believe this partnership would be mutually beneficial and we're excited about the "
                f"possibility of working together.\n\n"
                f"Best regards,\n{request.sender_name}"
            )
            outreach_messages.append(
                {
                    "influencer_id": influencer_id,
                    "subject": f"Partnership Opportunity with {campaign_context.brand_name}",
                    "message": msg_text,
                    "follow_up_message": "Following up on our collaboration proposal...",
                    "personalization_score": min(7 + idx, 10),  # Mock score between 7-10
                    "template_used": request.template_preference or "collaboration",
                    "optimal_hashtags": campaign_context.campaign_hashtags or [f"#{campaign_context.brand_name}", "#Collaboration", "#Partnership"],
                    "platform_specific_notes": [
                        "Best time to send: Morning (9-11 AM)",
                        "Consider adding visual content",
                        "Personalize with influencer's recent content"
                    ]
                }
            )

        return {
            "success": True,
            "data": {
                "outreach_messages": outreach_messages,
                "campaign_context": campaign_context,
            },
            "message": "Outreach messages generated successfully",
        }

    except Exception as e:
        print(f"❌ Error generating outreach messages: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/bulk-outreach")
async def bulk_outreach(
    request: BulkOutreachRequest, current_user: dict = Depends(get_current_user)
):
    try:
        platforms = []
        for p in request.search_criteria.platforms:
            try:
                platforms.append(Platform(p.lower()))
            except ValueError:
                continue

        filters = InfluencerSearchFilters(
            min_followers=request.search_criteria.min_followers,
            max_followers=request.search_criteria.max_followers,
            min_engagement_rate=request.search_criteria.min_engagement_rate,
            max_engagement_rate=request.search_criteria.max_engagement_rate,
            niches=request.search_criteria.niches,
            location=request.search_criteria.location,
            verified_only=request.search_criteria.verified_only,
            platforms=platforms,
        )

        influencers = await influencer_service.search_influencers(
            query=request.search_criteria.query, filters=filters, platforms=platforms
        )

        selected_influencers = []
        for platform_influencers in influencers.values():
            selected_influencers.extend(platform_influencers)

        # Limit the number of influencers based on the request
        if request.max_influencers and len(selected_influencers) > request.max_influencers:
            selected_influencers = selected_influencers[: request.max_influencers]

        # Create campaign context
        campaign_context = CampaignContext(
            brand_name=request.campaign_context.brand_name,
            product_service=request.campaign_context.product_service,
            campaign_goal=request.campaign_context.campaign_goal,
            campaign_type=request.campaign_context.campaign_type,
            budget_range=request.campaign_context.budget_range,
            timeline=request.campaign_context.timeline,
            key_message=request.campaign_context.key_message,
            compensation_type=request.campaign_context.compensation_type,
            target_audience=request.campaign_context.target_audience,
            campaign_hashtags=request.campaign_context.campaign_hashtags or [],
        )

        # Generate outreach messages
        outreach_messages: List[Dict[str, Any]] = []
        for influencer in selected_influencers:
            msg_text = (
                f"Hi {influencer.username},\n\n"
                f"We're excited about the possibility of working with you on our "
                f"{campaign_context.product_service} campaign. Your profile stood out to us!\n\n"
                f"Best,\n{request.sender_name}"
            )
            outreach_messages.append(
                {
                    "influencer_id": influencer.id,
                    "subject": f"Collaboration Opportunity with {campaign_context.brand_name}",
                    "message": msg_text,
                    "follow_up_message": "Just checking in to see if you received my previous message.",
                }
            )

        # Save campaign to the database
        campaign_data = {
            "user_id": current_user["uid"],
            "type": "bulk_outreach_campaign",
            "campaign_context": campaign_context.dict(),
            "search_criteria": request.search_criteria.dict(),
            "outreach_messages": outreach_messages,
            "selected_influencers": [str(influencer.id) for influencer in selected_influencers],
            "created_at": datetime.utcnow(),
        }

        result = await content_collection.insert_one(campaign_data)

        return {
            "success": True,
            "data": {
                "id": str(result.inserted_id),
                "message": "Bulk outreach campaign created successfully",
                "influencers_selected": len(selected_influencers),
                "messages_generated": len(outreach_messages),
            },
            "message": "Bulk outreach initiated successfully",
        }

    except Exception as e:
        print(f"❌ Error in bulk outreach: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/outreach-templates")
@router.get("/templates")
async def get_templates(
    current_user: dict = Depends(get_current_user)
):
    """Get available outreach message templates"""
    try:
        # Return default templates if no custom templates exist
        default_templates = [
            {
                "id": "collaboration",
                "name": "Collaboration Request",
                "category": "partnership",
                "tone": "professional",
                "purpose": "Initial outreach for brand collaboration",
                "description": "Professional template for reaching out to influencers for collaborations"
            },
            {
                "id": "product_review",
                "name": "Product Review Request",
                "category": "review",
                "tone": "friendly",
                "purpose": "Request product review from influencer",
                "description": "Friendly template for requesting product reviews"
            },
            {
                "id": "sponsorship",
                "name": "Sponsorship Proposal",
                "category": "sponsorship",
                "tone": "formal",
                "purpose": "Propose sponsorship deal",
                "description": "Formal template for proposing sponsorship opportunities"
            },
            {
                "id": "event_invitation",
                "name": "Event Invitation",
                "category": "event",
                "tone": "enthusiastic",
                "purpose": "Invite influencer to brand event",
                "description": "Enthusiastic template for event invitations"
            },
            {
                "id": "affiliate_program",
                "name": "Affiliate Program",
                "category": "affiliate",
                "tone": "business",
                "purpose": "Introduce affiliate program",
                "description": "Business-focused template for affiliate program introductions"
            }
        ]

        return {
            "success": True,
            "data": {
                "templates": default_templates
            },
            "total_templates": len(default_templates),
            "message": "Outreach templates retrieved successfully",
        }

    except Exception as e:
        print(f"❌ Error getting templates: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/campaigns")
async def get_outreach_campaigns(
    limit: int = Query(20, le=100),
    current_user: dict = Depends(get_current_user)
):
    """Get user's outreach campaigns"""
    try:
        print(f"📋 Campaigns request from: {current_user['email']}")
        
        campaigns = await content_collection.find({
            "user_id": current_user["uid"],
            "type": {"$in": ["outreach_campaign", "bulk_outreach_campaign"]}
        }).sort("created_at", -1).limit(limit).to_list(length=limit)
        
        campaign_data = []
        for campaign in campaigns:
            campaign_data.append({
                "id": str(campaign["_id"]),
                "type": campaign["type"],
                "campaign_context": campaign.get("campaign_context", {}),
                "influencer_count": campaign.get("influencer_count", campaign.get("influencers_selected", 0)),
                "messages_generated": len(campaign.get("outreach_messages", [])),
                "created_at": campaign["created_at"].isoformat()
            })
        
        return {
            "success": True,
            "data": {
                "campaigns": campaign_data,
                "summary": {
                    "total_campaigns": len(campaign_data),
                    "total_influencers_contacted": sum(c["influencer_count"] for c in campaign_data),
                    "total_messages_generated": sum(c["messages_generated"] for c in campaign_data)
                }
            },
            "message": "Outreach campaigns retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Error getting campaigns: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/campaign/{campaign_id}")
async def get_campaign_details(
    campaign_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get detailed information about a specific campaign"""
    try:
        from bson import ObjectId
        
        campaign = await content_collection.find_one({
            "_id": ObjectId(campaign_id),
            "user_id": current_user["uid"]
        })
        
        if not campaign:
            raise HTTPException(status_code=404, detail="Campaign not found")
        
        return {
            "success": True,
            "data": {
                "id": str(campaign["_id"]),
                "type": campaign["type"],
                "campaign_context": campaign.get("campaign_context", {}),
                "search_criteria": campaign.get("search_criteria"),
                "outreach_messages": campaign.get("outreach_messages", []),
                "selected_influencers": campaign.get("selected_influencers", []),
                "created_at": campaign["created_at"].isoformat()
            },
            "message": "Campaign details retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Error getting campaign details: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))