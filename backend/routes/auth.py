from fastapi import APIRouter, HTTPException, status, Depends
from models import UserResponse
from utils.auth import get_current_user

router = APIRouter()

@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    """Get current user info from Firebase token"""
    return {
        "user": UserResponse(
            id=current_user["id"],
            email=current_user["email"],
            name=current_user["name"]
        )
    }

@router.get("/verify")
async def verify_token(current_user: dict = Depends(get_current_user)):
    """Verify Firebase token and return user info"""
    return {
        "valid": True,
        "user": {
            "id": current_user["id"],
            "uid": current_user["uid"],
            "email": current_user["email"],
            "name": current_user["name"]
        }
    }
