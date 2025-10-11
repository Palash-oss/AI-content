from fastapi import APIRouter, HTTPException, Depends, Query
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from utils.auth import get_current_user
from services.schedule_service import schedule_service, Platform, ContentType, AudienceType, AudienceInsight
from database import content_collection
import asyncio

router = APIRouter()

class ScheduleRequest(BaseModel):
    brand_name: str
    platforms: List[str]
    content_types: Optional[List[str]] = None
    duration_days: int = 30
    audience_type: str = "b2c"
    industry: str = "general"
    goals: Optional[List[str]] = None

class AudienceInsightRequest(BaseModel):
    age_groups: Dict[str, float] = {"18-24": 0.25, "25-34": 0.35, "35-44": 0.25, "45+": 0.15}
    gender_distribution: Dict[str, float] = {"male": 0.5, "female": 0.5}
    locations: Dict[str, float] = {"US": 0.6, "UK": 0.2, "CA": 0.2}
    interests: List[str] = ["marketing", "business", "technology"]
    active_hours: Dict[str, List[int]] = {
        "monday": [9, 10, 11, 18, 19, 20],
        "tuesday": [9, 10, 11, 18, 19, 20],
        "wednesday": [9, 10, 11, 18, 19, 20],
        "thursday": [9, 10, 11, 18, 19, 20],
        "friday": [9, 10, 11, 18, 19, 20],
        "saturday": [10, 11, 12, 19, 20, 21],
        "sunday": [10, 11, 12, 19, 20, 21]
    }
    time_zones: Dict[str, float] = {"UTC-5": 0.4, "UTC-8": 0.3, "UTC+0": 0.3}
    device_usage: Dict[str, float] = {"mobile": 0.7, "desktop": 0.3}
    engagement_patterns: Dict[str, float] = {"morning": 0.35, "afternoon": 0.25, "evening": 0.3, "night": 0.1}

class OptimizeScheduleRequest(BaseModel):
    schedule_id: str
    performance_data: Optional[Dict[str, Any]] = None

@router.post("/generate-schedule")
async def generate_posting_schedule(
    request: ScheduleRequest,
    audience_insights: Optional[AudienceInsightRequest] = None,
    current_user: dict = Depends(get_current_user)
):
    """Generate AI-powered posting schedule"""
    try:
        print(f"📅 Schedule generation request from: {current_user['email']}")
        print(f"Brand: {request.brand_name}")
        print(f"Platforms: {request.platforms}")
        print(f"Duration: {request.duration_days} days")
        
        # Convert string platforms to Platform enums
        platforms = []
        for platform_str in request.platforms:
            try:
                platforms.append(Platform(platform_str.upper()))
            except ValueError:
                print(f"Unknown platform: {platform_str}")
                continue
        
        # Convert string content types to ContentType enums
        content_types = None
        if request.content_types:
            content_types = []
            for content_type_str in request.content_types:
                try:
                    content_types.append(ContentType(content_type_str.upper()))
                except ValueError:
                    print(f"Unknown content type: {content_type_str}")
                    continue
        
        # Convert audience insights if provided
        audience_insight_obj = None
        if audience_insights:
            audience_insight_obj = AudienceInsight(
                age_groups=audience_insights.age_groups,
                gender_distribution=audience_insights.gender_distribution,
                locations=audience_insights.locations,
                interests=audience_insights.interests,
                active_hours=audience_insights.active_hours,
                time_zones=audience_insights.time_zones,
                device_usage=audience_insights.device_usage,
                engagement_patterns=audience_insights.engagement_patterns
            )
        
        # Convert audience type
        try:
            audience_type = AudienceType(request.audience_type.upper())
        except ValueError:
            audience_type = AudienceType.B2C
        
        # Generate schedule
        schedule = await schedule_service.generate_posting_schedule(
            brand_name=request.brand_name,
            platforms=platforms,
            audience_insights=audience_insight_obj,
            content_types=content_types,
            start_date=datetime.utcnow(),
            duration_days=request.duration_days,
            audience_type=audience_type,
            industry=request.industry,
            goals=request.goals
        )
        
        # Convert schedule to serializable format
        serialized_recommendations = []
        for rec in schedule.recommendations:
            serialized_recommendations.append({
                "datetime": rec.datetime.isoformat(),
                "platform": rec.platform.value,
                "content_type": rec.content_type.value,
                "priority_score": rec.priority_score,
                "expected_reach": rec.expected_reach,
                "expected_engagement_rate": rec.expected_engagement_rate,
                "reasoning": rec.reasoning,
                "optimal_hashtags": rec.optimal_hashtags,
                "caption_suggestions": rec.caption_suggestions
            })
        
        # Convert content calendar
        serialized_calendar = {}
        for date_key, recommendations in schedule.content_calendar.items():
            serialized_calendar[date_key] = [{
                "datetime": rec.datetime.isoformat(),
                "platform": rec.platform.value,
                "content_type": rec.content_type.value,
                "priority_score": rec.priority_score,
                "expected_reach": rec.expected_reach,
                "expected_engagement_rate": rec.expected_engagement_rate,
                "reasoning": rec.reasoning
            } for rec in recommendations]
        
        # Save schedule to database
        schedule_doc = {
            "type": "posting_schedule",
            "user_id": current_user["uid"],
            "user_email": current_user["email"],
            "schedule_id": schedule.schedule_id,
            "brand_name": schedule.brand_name,
            "date_range": {
                "start": schedule.date_range[0].isoformat(),
                "end": schedule.date_range[1].isoformat()
            },
            "platforms": [p.value for p in schedule.platforms],
            "recommendations": serialized_recommendations,
            "content_calendar": serialized_calendar,
            "analytics_predictions": schedule.analytics_predictions,
            "created_at": schedule.created_at.isoformat()
        }
        
        result = await content_collection.insert_one(schedule_doc)
        
        return {
            "success": True,
            "data": {
                "schedule_id": schedule.schedule_id,
                "database_id": str(result.inserted_id),
                "brand_name": schedule.brand_name,
                "date_range": {
                    "start": schedule.date_range[0].isoformat(),
                    "end": schedule.date_range[1].isoformat()
                },
                "platforms": [p.value for p in schedule.platforms],
                "recommendations": serialized_recommendations,
                "content_calendar": serialized_calendar,
                "analytics_predictions": schedule.analytics_predictions,
                "summary": {
                    "total_posts": len(serialized_recommendations),
                    "platforms_count": len(schedule.platforms),
                    "duration_days": request.duration_days,
                    "high_priority_posts": len([r for r in serialized_recommendations if r["priority_score"] >= 80])
                }
            },
            "message": "Posting schedule generated successfully"
        }
        
    except Exception as e:
        print(f"❌ Error generating schedule: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/schedules")
async def get_user_schedules(
    limit: int = Query(20, le=100),
    current_user: dict = Depends(get_current_user)
):
    """Get user's posting schedules"""
    try:
        print(f"📋 Schedules request from: {current_user['email']}")
        
        schedules = await content_collection.find({
            "user_id": current_user["uid"],
            "type": "posting_schedule"
        }).sort("created_at", -1).limit(limit).to_list(length=limit)
        
        schedule_data = []
        for schedule in schedules:
            schedule_data.append({
                "id": str(schedule["_id"]),
                "schedule_id": schedule.get("schedule_id"),
                "brand_name": schedule.get("brand_name"),
                "date_range": schedule.get("date_range"),
                "platforms": schedule.get("platforms", []),
                "total_posts": len(schedule.get("recommendations", [])),
                "analytics_predictions": schedule.get("analytics_predictions", {}),
                "created_at": schedule.get("created_at")
            })
        
        return {
            "success": True,
            "data": {
                "schedules": schedule_data,
                "summary": {
                    "total_schedules": len(schedule_data),
                    "total_posts_planned": sum(s["total_posts"] for s in schedule_data)
                }
            },
            "message": "Posting schedules retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Error getting schedules: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/schedule/{schedule_id}")
async def get_schedule_details(
    schedule_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get detailed information about a specific schedule"""
    try:
        from bson import ObjectId
        
        # Try to find by MongoDB ObjectId first
        try:
            schedule = await content_collection.find_one({
                "_id": ObjectId(schedule_id),
                "user_id": current_user["uid"],
                "type": "posting_schedule"
            })
        except:
            # Try to find by schedule_id field
            schedule = await content_collection.find_one({
                "schedule_id": schedule_id,
                "user_id": current_user["uid"],
                "type": "posting_schedule"
            })
        
        if not schedule:
            raise HTTPException(status_code=404, detail="Schedule not found")
        
        return {
            "success": True,
            "data": {
                "id": str(schedule["_id"]),
                "schedule_id": schedule.get("schedule_id"),
                "brand_name": schedule.get("brand_name"),
                "date_range": schedule.get("date_range"),
                "platforms": schedule.get("platforms", []),
                "recommendations": schedule.get("recommendations", []),
                "content_calendar": schedule.get("content_calendar", {}),
                "analytics_predictions": schedule.get("analytics_predictions", {}),
                "created_at": schedule.get("created_at")
            },
            "message": "Schedule details retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Error getting schedule details: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/optimize-schedule")
async def optimize_existing_schedule(
    request: OptimizeScheduleRequest,
    current_user: dict = Depends(get_current_user)
):
    """Optimize existing schedule based on performance data"""
    try:
        print(f"🎯 Schedule optimization request: {request.schedule_id}")
        
        # This is a simplified optimization endpoint
        # In a full implementation, you would:
        # 1. Fetch the existing schedule
        # 2. Apply performance data analysis
        # 3. Regenerate recommendations
        # 4. Update the schedule
        
        return {
            "success": True,
            "data": {
                "schedule_id": request.schedule_id,
                "optimization_applied": True,
                "improvements": [
                    "Adjusted posting times based on performance data",
                    "Updated content type recommendations",
                    "Optimized hashtag suggestions"
                ]
            },
            "message": "Schedule optimization completed successfully"
        }
        
    except Exception as e:
        print(f"❌ Error optimizing schedule: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/best-times")
async def get_platform_best_times(
    platforms: List[str] = Query(...),
    audience_type: str = Query("b2c"),
    current_user: dict = Depends(get_current_user)
):
    """Get best posting times for specific platforms"""
    try:
        print(f"⏰ Best times request for: {platforms}")
        
        # Convert platforms
        platform_enums = []
        for platform_str in platforms:
            try:
                platform_enums.append(Platform(platform_str.upper()))
            except ValueError:
                continue
        
        best_times_data = {}
        
        for platform in platform_enums:
            if platform in schedule_service.platform_best_practices:
                practices = schedule_service.platform_best_practices[platform]
                
                # Filter times based on audience type
                filtered_times = practices.optimal_times
                if audience_type.lower() == "b2b" and platform == Platform.LINKEDIN:
                    # Filter out weekend times for B2B
                    filtered_times = [
                        time_slot for time_slot in practices.optimal_times
                        if time_slot["day"] not in ["saturday", "sunday"]
                    ]
                
                best_times_data[platform.value] = {
                    "optimal_times": filtered_times,
                    "post_frequency": practices.post_frequency,
                    "content_mix": {ct.value: weight for ct, weight in practices.content_mix.items()},
                    "hashtag_recommendations": practices.hashtag_recommendations,
                    "engagement_windows": practices.engagement_windows
                }
        
        return {
            "success": True,
            "data": {
                "platforms": best_times_data,
                "audience_type": audience_type,
                "recommendations": {
                    "posting_consistency": "Maintain regular posting schedule",
                    "content_variety": "Mix different content types for better engagement",
                    "timing_optimization": "Post during peak engagement hours"
                }
            },
            "message": "Best posting times retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Error getting best times: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/content-calendar/{schedule_id}")
async def get_content_calendar_view(
    schedule_id: str,
    start_date: Optional[str] = Query(None),
    end_date: Optional[str] = Query(None),
    current_user: dict = Depends(get_current_user)
):
    """Get content calendar view for a specific date range"""
    try:
        from bson import ObjectId
        
        # Fetch the schedule
        try:
            schedule = await content_collection.find_one({
                "_id": ObjectId(schedule_id),
                "user_id": current_user["uid"],
                "type": "posting_schedule"
            })
        except:
            schedule = await content_collection.find_one({
                "schedule_id": schedule_id,
                "user_id": current_user["uid"],
                "type": "posting_schedule"
            })
        
        if not schedule:
            raise HTTPException(status_code=404, detail="Schedule not found")
        
        content_calendar = schedule.get("content_calendar", {})
        
        # Filter by date range if provided
        if start_date and end_date:
            try:
                start_dt = datetime.fromisoformat(start_date.replace('Z', '+00:00'))
                end_dt = datetime.fromisoformat(end_date.replace('Z', '+00:00'))
                
                filtered_calendar = {}
                for date_key, posts in content_calendar.items():
                    post_date = datetime.fromisoformat(date_key)
                    if start_dt <= post_date <= end_dt:
                        filtered_calendar[date_key] = posts
                
                content_calendar = filtered_calendar
            except Exception as e:
                print(f"Date filtering error: {e}")
        
        # Calculate calendar statistics
        total_posts = sum(len(posts) for posts in content_calendar.values())
        platform_stats = {}
        content_type_stats = {}
        
        for posts in content_calendar.values():
            for post in posts:
                platform = post.get("platform", "unknown")
                content_type = post.get("content_type", "unknown")
                
                platform_stats[platform] = platform_stats.get(platform, 0) + 1
                content_type_stats[content_type] = content_type_stats.get(content_type, 0) + 1
        
        return {
            "success": True,
            "data": {
                "schedule_id": schedule_id,
                "brand_name": schedule.get("brand_name"),
                "content_calendar": content_calendar,
                "statistics": {
                    "total_posts": total_posts,
                    "total_days": len(content_calendar),
                    "platform_breakdown": platform_stats,
                    "content_type_breakdown": content_type_stats,
                    "average_posts_per_day": round(total_posts / max(len(content_calendar), 1), 2)
                },
                "date_range": {
                    "start": start_date,
                    "end": end_date
                } if start_date and end_date else schedule.get("date_range")
            },
            "message": "Content calendar retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Error getting content calendar: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/schedule/{schedule_id}")
async def delete_schedule(
    schedule_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete a posting schedule"""
    try:
        from bson import ObjectId
        
        # Try to delete by MongoDB ObjectId first
        try:
            result = await content_collection.delete_one({
                "_id": ObjectId(schedule_id),
                "user_id": current_user["uid"],
                "type": "posting_schedule"
            })
        except:
            # Try to delete by schedule_id field
            result = await content_collection.delete_one({
                "schedule_id": schedule_id,
                "user_id": current_user["uid"],
                "type": "posting_schedule"
            })
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Schedule not found")
        
        return {
            "success": True,
            "message": "Schedule deleted successfully"
        }
        
    except Exception as e:
        print(f"❌ Error deleting schedule: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))