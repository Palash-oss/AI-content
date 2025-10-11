from fastapi import APIRouter, HTTPException
from typing import Optional

router = APIRouter()

# Predefined templates
TEMPLATES = [
    {
        "id": "blog_post",
        "name": "Blog Post",
        "description": "Create engaging blog posts on any topic",
        "category": "Content Marketing",
        "icon": "📝",
        "fields": [
            {"name": "topic", "label": "Topic", "type": "text", "required": True},
            {"name": "audience", "label": "Target Audience", "type": "text", "required": False},
            {"name": "tone", "label": "Tone", "type": "select", "options": ["Professional", "Casual", "Friendly", "Formal"], "required": False}
        ]
    },
    {
        "id": "social_media",
        "name": "Social Media Post",
        "description": "Craft engaging social media content",
        "category": "Social Media",
        "icon": "📱",
        "fields": [
            {"name": "topic", "label": "Topic", "type": "text", "required": True},
            {"name": "platform", "label": "Platform", "type": "select", "options": ["Twitter", "LinkedIn", "Instagram", "Facebook"], "required": True},
            {"name": "style", "label": "Style", "type": "select", "options": ["Engaging", "Informative", "Humorous", "Inspirational"], "required": False},
            {"name": "includeTrendingSongs", "label": "Include Trending Songs 2025", "type": "checkbox", "required": False},
            {"name": "selectedSongs", "label": "Selected Songs", "type": "hidden", "required": False}
        ]
    },
    {
        "id": "email",
        "name": "Email Campaign",
        "description": "Write compelling email campaigns",
        "category": "Email Marketing",
        "icon": "✉️",
        "fields": [
            {"name": "subject", "label": "Subject Line", "type": "text", "required": True},
            {"name": "purpose", "label": "Email Purpose", "type": "text", "required": True},
            {"name": "emailType", "label": "Email Type", "type": "select", "options": ["Marketing", "Newsletter", "Promotional", "Announcement"], "required": True},
            {"name": "tone", "label": "Tone", "type": "select", "options": ["Professional", "Friendly", "Urgent", "Casual"], "required": False}
        ]
    },
    {
        "id": "product_description",
        "name": "Product Description",
        "description": "Create persuasive product descriptions",
        "category": "E-commerce",
        "icon": "🛍️",
        "fields": [
            {"name": "productName", "label": "Product Name", "type": "text", "required": True},
            {"name": "features", "label": "Key Features", "type": "textarea", "required": True},
            {"name": "audience", "label": "Target Audience", "type": "text", "required": False},
            {"name": "tone", "label": "Tone", "type": "select", "options": ["Persuasive", "Informative", "Luxury", "Friendly"], "required": False}
        ]
    },
    {
        "id": "ad_copy",
        "name": "Ad Copy",
        "description": "Generate high-converting ad copy",
        "category": "Advertising",
        "icon": "📢",
        "fields": [
            {"name": "product", "label": "Product/Service", "type": "text", "required": True},
            {"name": "platform", "label": "Ad Platform", "type": "select", "options": ["Google Ads", "Facebook Ads", "Instagram Ads", "LinkedIn Ads"], "required": True},
            {"name": "cta", "label": "Call-to-Action", "type": "text", "required": False},
            {"name": "tone", "label": "Tone", "type": "select", "options": ["Compelling", "Urgent", "Informative", "Emotional"], "required": False}
        ]
    },
    {
        "id": "seo_content",
        "name": "SEO Content",
        "description": "Create SEO-optimized content",
        "category": "SEO",
        "icon": "🔍",
        "fields": [
            {"name": "keywords", "label": "Target Keywords", "type": "text", "required": True},
            {"name": "topic", "label": "Topic", "type": "text", "required": True},
            {"name": "wordCount", "label": "Word Count", "type": "number", "required": False}
        ]
    },
    {
        "id": "video_script",
        "name": "Video Script",
        "description": "Write engaging video scripts",
        "category": "Video Marketing",
        "icon": "🎥",
        "fields": [
            {"name": "topic", "label": "Video Topic", "type": "text", "required": True},
            {"name": "duration", "label": "Duration (minutes)", "type": "number", "required": False},
            {"name": "style", "label": "Style", "type": "select", "options": ["Educational", "Entertaining", "Promotional", "Tutorial"], "required": False}
        ]
    },
    {
        "id": "landing_page",
        "name": "Landing Page Copy",
        "description": "Create high-converting landing page content",
        "category": "Web Content",
        "icon": "🌐",
        "fields": [
            {"name": "product", "label": "Product/Service", "type": "text", "required": True},
            {"name": "benefits", "label": "Key Benefits", "type": "textarea", "required": True},
            {"name": "cta", "label": "Call-to-Action", "type": "text", "required": False}
        ]
    }
]

@router.get("/")
async def get_templates(category: Optional[str] = None):
    """Get all templates"""
    filtered_templates = TEMPLATES
    
    if category:
        filtered_templates = [t for t in TEMPLATES if t["category"] == category]
    
    categories = list(set(t["category"] for t in TEMPLATES))
    
    return {
        "success": True,
        "templates": filtered_templates,
        "categories": categories
    }

@router.get("/{template_id}")
async def get_template(template_id: str):
    """Get template by ID"""
    template = next((t for t in TEMPLATES if t["id"] == template_id), None)
    
    if not template:
        raise HTTPException(
            status_code=404,
            detail="Template not found"
        )
    
    return {
        "success": True,
        "template": template
    }
