from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from utils.auth import get_current_user
from database import content_collection
import google.generativeai as genai
import os
from datetime import datetime
from bson import ObjectId

router = APIRouter()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Pydantic models
class ContentRequest(BaseModel):
    template: str
    topic: str
    tone: Optional[str] = "professional"
    target_audience: Optional[str] = None
    additional_context: Optional[str] = None
    industry: Optional[str] = None
    platform: Optional[str] = None

class ContentResponse(BaseModel):
    content: str
    template: str
    message: str

# Advanced prompt templates with brand voice integration
ADVANCED_PROMPTS = {
    "blog": """You are an expert content writer specializing in {industry} with deep knowledge of SEO and audience engagement.

**Brand Voice Context:**
- Tone: {tone}
- Target Audience: {audience}
- Key Values: {values}
- Writing Style: {style}

**Task:** Write a comprehensive, engaging blog post about "{topic}"

**Requirements:**
1. **Structure:**
   - Compelling headline that hooks readers
   - Engaging introduction with a hook
   - 4-6 well-researched main sections with subheadings
   - Actionable takeaways and conclusion
   - Strong call-to-action

2. **Content Quality:**
   - Use data, statistics, and examples
   - Include expert insights and best practices
   - Add relevant case studies or real-world applications
   - Incorporate storytelling elements
   - Address common pain points and objections

3. **SEO Optimization:**
   - Natural keyword integration
   - Clear heading hierarchy (H1, H2, H3)
   - Meta description suggestion
   - Internal linking opportunities

4. **Brand Alignment:**
   - Match the {tone} tone consistently
   - Speak directly to {audience}
   - Reflect brand values: {values}
   - Use the {style} writing style

**Additional Context:** {context}

**Target Length:** 1500-2000 words

Write in Markdown format with proper formatting, bullet points, and emphasis where appropriate.""",

    "social": """You are a social media expert specializing in {platform} content that drives engagement and conversions.

**Brand Voice:**
- Tone: {tone}
- Target Audience: {audience}
- Key Values: {values}
- Style: {style}

**Task:** Create highly engaging {platform} posts about "{topic}"

**Requirements:**
1. **Platform Best Practices:**
   - Optimal post length for {platform}
   - Strategic hashtag usage (5-10 relevant tags)
   - Engaging hooks in first 3 words
   - Clear call-to-action
   - Emoji usage that enhances (not overwhelms)

2. **Engagement Optimization:**
   - Question-based hooks
   - Controversy or curiosity gaps
   - Value propositions upfront
   - Conversation starters
   - Share-worthy content

3. **Brand Consistency:**
   - Maintain {tone} voice
   - Speak to {audience} pain points
   - Reflect values: {values}
   - Follow {style} guidelines

**Context:** {context}

Format each post clearly with separators and include hashtag suggestions.""",

    "email": """You are an expert email marketing copywriter with a track record of high open and conversion rates.

**Brand Identity:**
- Tone: {tone}
- Audience: {audience}
- Core Values: {values}
- Style: {style}

**Task:** Write a compelling email about "{topic}"

**Email Structure:**
1. **Subject Line (3 variations):** Create urgency, curiosity, or value
2. **Preview Text:** Complementary to subject
3. **Email Body:** Strong hook, value-driven content, clear CTA
4. **P.S.:** Secondary message

**Context:** {context}

Format in Markdown with clear sections.""",

    "product": """You are a conversion-focused product description copywriter.

**Brand Profile:**
- Tone: {tone}
- Target Customer: {audience}
- Brand Values: {values}
- Style: {style}

**Task:** Write a high-converting product description for "{topic}"

**Framework:**
1. Benefit-driven headline
2. Problem-solution hook
3. Features → Benefits transformation
4. Social proof integration
5. Strong CTA

**Additional Info:** {context}

Use Markdown formatting.""",

    "ad": """You are a direct response copywriter specializing in high-converting ad copy.

**Brand:**
- Tone: {tone}
- Target: {audience}
- Values: {values}
- Style: {style}

**Task:** Create high-performing ad variations for "{topic}" on {platform}

**Ad Formula (PAS + AIDA):**
- Problem identification
- Agitation
- Solution
- Clear CTA with urgency

**Context:** {context}

Create 3-5 diverse variations.""",

    "video": """You are a video script writer expert in creating engaging content.

**Brand:**
- Tone: {tone}
- Audience: {audience}
- Values: {values}
- Style: {style}

**Task:** Write a compelling video script about "{topic}" for {platform}

**Structure:**
- HOOK (3 seconds): Pattern interrupt
- INTRO (10 seconds): Value promise
- MAIN CONTENT: Story with engagement elements
- OUTRO: Strong CTA

**Context:** {context}

Format as shooting script with timestamps."""
}

def build_enhanced_prompt(template_type: str, request: ContentRequest, brand_voice: dict) -> str:
    """Build an advanced, context-rich prompt"""
    base_prompt = ADVANCED_PROMPTS.get(template_type, ADVANCED_PROMPTS["blog"])
    
    tone = brand_voice.get("tone", "professional and friendly")
    audience = brand_voice.get("audience", "general audience")
    values = brand_voice.get("values", "quality, trust, innovation")
    style = brand_voice.get("style", "clear and concise")
    industry = brand_voice.get("industry", "general")
    platform = request.platform if hasattr(request, 'platform') else "general"
    
    enhanced_prompt = base_prompt.format(
        topic=request.topic,
        tone=tone,
        audience=audience,
        values=values,
        style=style,
        industry=industry,
        platform=platform,
        context=request.additional_context or "No additional context provided"
    )
    
    return enhanced_prompt

@router.post("/generate", response_model=ContentResponse)
async def generate_content_endpoint(
    request: ContentRequest,
    current_user: dict = Depends(get_current_user)
):
    """Generate high-quality, brand-specific content using advanced AI prompts"""
    try:
        print(f"✅ Content generation request from user: {current_user['email']}")
        print(f"📝 Template: {request.template}, Topic: {request.topic}")
        
        brand_voice = {
            "tone": request.tone or "professional and engaging",
            "audience": request.target_audience or "general audience",
            "values": "quality, authenticity, value",
            "style": "clear, actionable, and inspiring",
            "industry": request.industry or "general"
        }
        
        enhanced_prompt = build_enhanced_prompt(request.template, request, brand_voice)
        
        generation_config = {
            "temperature": 0.7,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": 8192,
        }
        
        model = genai.GenerativeModel(
            model_name=os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp"),
            generation_config=generation_config
        )
        
        print("🤖 Generating content with Gemini...")
        response = model.generate_content(enhanced_prompt)
        
        if not response or not response.text:
            raise HTTPException(status_code=500, detail="Failed to generate content")
        
        generated_content = response.text
        print(f"✅ Content generated! Length: {len(generated_content)} chars")
        
        # Save to database
        content_doc = {
            "type": "content",
            "user_id": current_user["uid"],
            "user_email": current_user["email"],
            "template": request.template,
            "topic": request.topic,
            "tone": request.tone,
            "content": generated_content,
            "created_at": datetime.utcnow()
        }
        
        result = await content_collection.insert_one(content_doc)
        print(f"💾 Content saved to MongoDB with ID: {result.inserted_id}")
        
        return ContentResponse(
            content=generated_content,
            template=request.template,
            message="High-quality content generated successfully"
        )
        
    except Exception as e:
        print(f"❌ Content generation error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(
            status_code=500,
            detail=f"Content generation failed: {str(e)}"
        )

@router.get("/history")
async def get_history(
    current_user: dict = Depends(get_current_user)
):
    """Get user's content generation history"""
    try:
        print(f"\n{'='*60}")
        print(f"📜 Fetching history for user: {current_user['email']}")
        
        cursor = content_collection.find(
            {"user_id": current_user["uid"]}
        ).sort("created_at", -1)
        
        content_list = await cursor.to_list(length=None)
        
        for item in content_list:
            item["_id"] = str(item["_id"])
            
            print(f"Item ID: {item['_id']}")
            print(f"Item type: {item.get('type', 'NO TYPE')}")
            print(f"Has campaign_name: {bool(item.get('campaign_name'))}")
            print(f"Has flowchart: {bool(item.get('flowchart'))}")
            print(f"All keys: {list(item.keys())}")
            print("-" * 40)
        
        print(f"✅ Found {len(content_list)} items for user")
        print(f"{'='*60}\n")
        
        return {
            "content": content_list,
            "total": len(content_list),
            "message": "History retrieved successfully"
        }
    except Exception as e:
        print(f"❌ History fetch error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{content_id}")
async def delete_content(
    content_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete a content item by ID"""
    try:
        print(f"\n{'='*60}")
        print(f"🗑️  Delete request from: {current_user['email']}")
        print(f"📝 Content ID: {content_id}")
        
        if not ObjectId.is_valid(content_id):
            print(f"❌ Invalid ObjectId format: {content_id}")
            raise HTTPException(status_code=400, detail="Invalid content ID format")
        
        result = await content_collection.delete_one({
            "_id": ObjectId(content_id),
            "user_id": current_user["uid"]
        })
        
        if result.deleted_count == 0:
            print(f"❌ Content not found or unauthorized")
            raise HTTPException(
                status_code=404, 
                detail="Content not found or you don't have permission to delete it"
            )
        
        print(f"✅ Content deleted successfully")
        print(f"{'='*60}\n")
        
        return {
            "message": "Content deleted successfully",
            "deleted_id": content_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Delete error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))
