from fastapi import APIRouter, HTTPException
from typing import Optional
from services.events_service import events_service
from services.influencers_service import influencers_service

router = APIRouter()

# Events Endpoints
@router.get("/events")
async def get_events(
    city: Optional[str] = None,
    country: Optional[str] = None,
    category: Optional[str] = None,
    tier: Optional[str] = None,
    limit: int = 50
):
    """Get events with optional filters"""
    try:
        if city:
            events = events_service.get_events_by_city(city, limit)
        elif country:
            events = [e for e in events_service.events if e["country"].lower() == country.lower()][:limit]
        elif category:
            events = events_service.get_events_by_category(category, limit)
        elif tier:
            events = events_service.get_events_by_tier(tier, limit)
        else:
            events = events_service.get_all_events(limit)
        
        return {
            "success": True,
            "events": events,
            "count": len(events),
            "cities": events_service.get_all_cities(),
            "categories": events_service.get_all_categories()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/search")
async def search_events(query: str, limit: int = 50):
    """Search events by name, city, category, or description"""
    try:
        events = events_service.search_events(query, limit)
        return {
            "success": True,
            "events": events,
            "count": len(events),
            "query": query
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/upcoming")
async def get_upcoming_events(days: int = 90, limit: int = 20):
    """Get upcoming events in next X days"""
    try:
        events = events_service.get_upcoming_events(days, limit)
        return {
            "success": True,
            "events": events,
            "count": len(events)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/premier")
async def get_premier_events(limit: int = 10):
    """Get premier/elite tier events"""
    try:
        events = events_service.get_premier_events(limit)
        return {
            "success": True,
            "events": events,
            "count": len(events)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/nearby")
async def get_nearby_events(city: Optional[str] = None, limit: int = 5):
    """Get nearby events based on user's city"""
    try:
        events = events_service.get_nearby_events(city, limit)
        return {
            "success": True,
            "events": events,
            "count": len(events),
            "city": city or "Unknown"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/countries")
async def get_event_countries():
    """Get list of all countries with events"""
    try:
        countries = events_service.get_all_countries()
        return {
            "success": True,
            "countries": countries,
            "count": len(countries)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/cities")
async def get_event_cities():
    """Get list of all cities with events"""
    try:
        cities = events_service.get_all_cities()
        return {
            "success": True,
            "cities": cities,
            "count": len(cities)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/categories")
async def get_event_categories():
    """Get list of all event categories"""
    try:
        categories = events_service.get_all_categories()
        return {
            "success": True,
            "categories": categories,
            "count": len(categories)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/events/{event_id}")
async def get_event(event_id: int):
    """Get specific event by ID"""
    try:
        event = events_service.get_event_by_id(event_id)
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        return {
            "success": True,
            "event": event
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Influencers Endpoints
@router.get("/influencers")
async def get_influencers(
    city: Optional[str] = None,
    country: Optional[str] = None,
    category: Optional[str] = None,
    tier: Optional[str] = None,
    limit: int = 50
):
    """Get influencers with optional filters"""
    try:
        if city:
            influencers = influencers_service.get_influencers_by_city(city, limit)
        elif country:
            influencers = influencers_service.get_influencers_by_country(country, limit)
        elif category:
            influencers = influencers_service.get_influencers_by_category(category, limit)
        elif tier:
            influencers = influencers_service.get_influencers_by_tier(tier, limit)
        else:
            influencers = influencers_service.get_all_influencers(limit)
        
        return {
            "success": True,
            "influencers": influencers,
            "count": len(influencers),
            "cities": influencers_service.get_all_cities(),
            "categories": influencers_service.get_all_categories()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/influencers/search")
async def search_influencers(query: str, limit: int = 50):
    """Search influencers by name, category, city, or niche"""
    try:
        influencers = influencers_service.search_influencers(query, limit)
        return {
            "success": True,
            "influencers": influencers,
            "count": len(influencers),
            "query": query
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/influencers/elite")
async def get_elite_influencers(limit: int = 10):
    """Get elite tier influencers"""
    try:
        influencers = influencers_service.get_elite_influencers(limit)
        return {
            "success": True,
            "influencers": influencers,
            "count": len(influencers)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/influencers/categories")
async def get_influencer_categories():
    """Get list of all influencer categories"""
    try:
        categories = influencers_service.get_all_categories()
        return {
            "success": True,
            "categories": categories,
            "count": len(categories)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/influencers/cities")
async def get_influencer_cities():
    """Get list of all cities with influencers"""
    try:
        cities = influencers_service.get_all_cities()
        return {
            "success": True,
            "cities": cities,
            "count": len(cities)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/influencers/{influencer_id}")
async def get_influencer(influencer_id: int):
    """Get specific influencer by ID"""
    try:
        influencer = influencers_service.get_influencer_by_id(influencer_id)
        if not influencer:
            raise HTTPException(status_code=404, detail="Influencer not found")
        return {
            "success": True,
            "influencer": influencer
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
