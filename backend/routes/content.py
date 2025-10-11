from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime
from typing import List, Dict, Any
from models import ContentGenerate, ContentImprove, ContentVariations, ContentResponse
from services.gemini_service import gemini_service
from utils.auth import get_current_user

router = APIRouter()

# In-memory content storage
content_store: Dict[str, Dict[str, Any]] = {}

@router.post("/generate", response_model=ContentResponse)
async def generate_content(
    request: ContentGenerate,
    current_user: dict = Depends(get_current_user)
):
    """Generate new content"""
    try:
        # Generate content based on request type
        if request.templateType and request.inputs:
            result = await gemini_service.generate_with_template(
                request.templateType,
                request.inputs
            )
        elif request.prompt:
            result = await gemini_service.generate_content(request.prompt)
        else:
            raise HTTPException(
                status_code=400,
                detail="Either prompt or templateType with inputs is required"
            )
        
        # Check if there's an error in the result
        if "error" in result:
            raise HTTPException(
                status_code=500,
                detail=result["error"]
            )
        
        # Check if content is empty
        if not result.get("content"):
            raise HTTPException(
                status_code=500,
                detail="No content was generated. Please try again with a different prompt."
            )
        
        # Save to content store
        content_id = str(len(content_store) + 1)
        content_data = {
            "id": content_id,
            "userId": current_user["id"],
            "content": result["content"],
            "prompt": request.prompt or f"Template: {request.templateType}",
            "templateType": request.templateType,
            "createdAt": datetime.utcnow().isoformat(),
            "usage": result.get("usage")
        }
        
        content_store[content_id] = content_data
        
        return ContentResponse(
            success=True,
            contentId=content_id,
            content=result["content"],
            usage=result.get("usage")
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.post("/improve")
async def improve_content(
    request: ContentImprove,
    current_user: dict = Depends(get_current_user)
):
    """Improve existing content"""
    try:
        result = await gemini_service.improve_content(
            request.content,
            request.instructions
        )
        
        return {
            "success": True,
            "improvedContent": result["content"],
            "usage": result.get("usage")
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.post("/variations")
async def generate_variations(
    request: ContentVariations,
    current_user: dict = Depends(get_current_user)
):
    """Generate content variations"""
    try:
        result = await gemini_service.generate_variations(
            request.content,
            request.count
        )
        
        return {
            "success": True,
            "variations": result["content"],
            "usage": result.get("usage")
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/history")
async def get_history(current_user: dict = Depends(get_current_user)):
    """Get user's content history"""
    user_content = [
        content for content in content_store.values()
        if content["userId"] == current_user["id"]
    ]
    
    # Sort by creation date (newest first)
    user_content.sort(
        key=lambda x: x["createdAt"],
        reverse=True
    )
    
    return {
        "success": True,
        "content": user_content
    }

@router.get("/{content_id}")
async def get_content(
    content_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get specific content by ID"""
    content = content_store.get(content_id)
    
    if not content:
        raise HTTPException(
            status_code=404,
            detail="Content not found"
        )
    
    if content["userId"] != current_user["id"]:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )
    
    return {
        "success": True,
        "content": content
    }

@router.delete("/{content_id}")
async def delete_content(
    content_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete content"""
    content = content_store.get(content_id)
    
    if not content:
        raise HTTPException(
            status_code=404,
            detail="Content not found"
        )
    
    if content["userId"] != current_user["id"]:
        raise HTTPException(
            status_code=403,
            detail="Access denied"
        )
    
    del content_store[content_id]
    
    return {
        "success": True,
        "message": "Content deleted successfully"
    }
