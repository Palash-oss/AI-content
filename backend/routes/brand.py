from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime
from typing import Dict, Any
from models import BrandVoice, BrandVoiceResponse
from utils.auth import get_current_user

router = APIRouter()

# In-memory brand voice storage
brand_voices: Dict[str, Dict[str, Any]] = {}

@router.post("/voice", response_model=BrandVoiceResponse)
async def save_brand_voice(
    brand_voice: BrandVoice,
    current_user: dict = Depends(get_current_user)
):
    """Create or update brand voice"""
    brand_id = f"{current_user['id']}_brand"
    
    brand_data = {
        "id": brand_id,
        "userId": current_user["id"],
        "tone": brand_voice.tone,
        "style": brand_voice.style,
        "messaging": brand_voice.messaging,
        "audience": brand_voice.audience,
        "keywords": brand_voice.keywords,
        "updatedAt": datetime.utcnow().isoformat()
    }
    
    brand_voices[brand_id] = brand_data
    
    return BrandVoiceResponse(
        success=True,
        message="Brand voice saved successfully",
        brandVoice=brand_data
    )

@router.get("/voice")
async def get_brand_voice(current_user: dict = Depends(get_current_user)):
    """Get user's brand voice"""
    brand_id = f"{current_user['id']}_brand"
    brand_voice = brand_voices.get(brand_id)
    
    if not brand_voice:
        raise HTTPException(
            status_code=404,
            detail="Brand voice not found. Please create your brand voice first."
        )
    
    return {
        "success": True,
        "brandVoice": brand_voice
    }

@router.delete("/voice")
async def delete_brand_voice(current_user: dict = Depends(get_current_user)):
    """Delete brand voice"""
    brand_id = f"{current_user['id']}_brand"
    
    if brand_id not in brand_voices:
        raise HTTPException(
            status_code=404,
            detail="Brand voice not found"
        )
    
    del brand_voices[brand_id]
    
    return {
        "success": True,
        "message": "Brand voice deleted successfully"
    }
