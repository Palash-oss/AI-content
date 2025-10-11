from fastapi import APIRouter, HTTPException, status
from datetime import datetime
from models import UserCreate, UserLogin, TokenResponse, UserResponse
from utils.auth import verify_password, get_password_hash, create_access_token, get_current_user
from fastapi import Depends

router = APIRouter()

# In-memory user storage (replace with database in production)
users_db = {}

@router.post("/register", response_model=TokenResponse)
async def register(user: UserCreate):
    """Register a new user"""
    # Check if user already exists
    if user.email in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists"
        )
    
    # Create new user
    user_id = str(len(users_db) + 1)
    hashed_password = get_password_hash(user.password)
    
    user_data = {
        "id": user_id,
        "email": user.email,
        "name": user.name,
        "password": hashed_password,
        "created_at": datetime.utcnow()
    }
    
    users_db[user.email] = user_data
    
    # Create token
    token = create_access_token(data={"id": user_id, "email": user.email})
    
    return TokenResponse(
        token=token,
        user=UserResponse(id=user_id, email=user.email, name=user.name),
        message="User registered successfully"
    )

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin):
    """Login user"""
    # Find user
    user_data = users_db.get(credentials.email)
    
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    # Verify password - FIX: This should be "if not"
    if not verify_password(credentials.password, user_data["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )
    
    # Create token
    token = create_access_token(
        data={"id": user_data["id"], "email": user_data["email"]}
    )
    
    return TokenResponse(
        token=token,
        user=UserResponse(
            id=user_data["id"],
            email=user_data["email"],  # FIX: was user_data[email] missing quotes
            name=user_data["name"]
        ),
        message="Login successful"
    )

@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    """Get current user info"""
    user_email = current_user["email"]
    user_data = users_db.get(user_email)
    
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"  # FIX: was missing quotes
        )
    
    return {
        "user": UserResponse(
            id=user_data["id"],
            email=user_data["email"],
            name=user_data["name"]
        )
    }
