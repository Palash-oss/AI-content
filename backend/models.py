from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime

# User Models
class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: str
    password: str = Field(..., min_length=6)

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    name: str

class TokenResponse(BaseModel):
    token: str
    user: UserResponse
    message: str

# Content Models
class ContentGenerate(BaseModel):
    prompt: Optional[str] = None
    templateType: Optional[str] = None
    inputs: Optional[Dict[str, Any]] = None
    options: Optional[Dict[str, Any]] = None

class ContentImprove(BaseModel):
    content: str
    instructions: str

class ContentVariations(BaseModel):
    content: str
    count: Optional[int] = 3

class ContentResponse(BaseModel):
    success: bool
    contentId: Optional[str] = None
    content: str
    usage: Optional[Dict[str, Any]] = None

# Brand Voice Models
class BrandVoice(BaseModel):
    tone: str
    style: str
    messaging: Optional[str] = None
    audience: Optional[str] = None
    keywords: Optional[str] = None

class BrandVoiceResponse(BaseModel):
    success: bool
    message: str
    brandVoice: Optional[Dict[str, Any]] = None

# Template Models
class TemplateResponse(BaseModel):
    success: bool
    template: Optional[Dict[str, Any]] = None
    templates: Optional[list] = None
    categories: Optional[list] = None
