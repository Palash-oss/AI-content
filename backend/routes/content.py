from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from utils.auth import get_current_user
from database import get_content_collection, db
from bson import ObjectId
import google.generativeai as genai
import os
from datetime import datetime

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

# Enhanced Advanced Prompt Templates with Proper Markdown Formatting
ADVANCED_PROMPTS = {
    "blog": """You are an expert content writer specializing in {industry} with deep knowledge of SEO and audience engagement.

**Brand Voice Context:**
- Tone: {tone}
- Target Audience: {audience}
- Key Values: {values}
- Writing Style: {style}

**Task:** Write a comprehensive, engaging blog post about "{topic}"

**Requirements:**

1. **Structure & Format:**
   - Use ## for main headings (not #)
   - Use ### for subheadings
   - Use **bold text** for emphasis (not ++)
   - Use bullet points with - or *
   - Separate paragraphs with blank lines
   - Include compelling headline
   - Engaging introduction with a hook
   - 4-6 well-researched main sections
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
   - Clear heading hierarchy (##, ###)
   - Meta description at the end
   - Internal linking suggestions

4. **Brand Alignment:**
   - Match the {tone} tone consistently
   - Speak directly to {audience}
   - Reflect brand values: {values}
   - Use the {style} writing style

**Additional Context:** {context}

**Target Length:** 1500-2000 words

**CRITICAL FORMATTING RULES:**
- Start with ## for the main title (not #)
- Use ## for major sections
- Use ### for subsections
- Use **text** for bold (never use ++)
- Use - or * for bullet points
- Use numbered lists: 1. 2. 3.
- Separate all paragraphs with a blank line

Write ONLY in proper Markdown format. No other formatting symbols allowed.""",

    "social": """You are a social media expert specializing in {platform} content that drives engagement and conversions.

**Brand Voice:**
- Tone: {tone}
- Target Audience: {audience}
- Key Values: {values}
- Style: {style}

**Task:** Create highly engaging {platform} posts about "{topic}"

**Requirements:**

1. **Platform Best Practices for {platform}:**
   - Optimal post length for the platform
   - Strategic hashtag usage (5-10 relevant tags)
   - Engaging hooks in first 3 words
   - Clear call-to-action
   - Appropriate emoji usage

2. **Engagement Optimization:**
   - Question-based hooks
   - Curiosity gaps or pattern interrupts
   - Value propositions upfront
   - Conversation starters
   - Share-worthy content elements

3. **Brand Consistency:**
   - Maintain {tone} voice throughout
   - Address {audience} pain points
   - Reflect values: {values}
   - Follow {style} guidelines

4. **Content Variations:**
   - Create 3-5 different post variations
   - Each with unique angle or approach
   - Test different hooks and CTAs

**Additional Context:** {context}

**FORMATTING REQUIREMENTS:**
- Use ## for each post number (## Post 1:)
- Use **bold** for emphasis
- Include hook, body, CTA clearly separated
- Add hashtags at the end
- Separate posts with blank lines

Write in clean Markdown format.""",

    "email": """You are an expert email marketing copywriter with a track record of high open and conversion rates.

**Brand Identity:**
- Tone: {tone}
- Audience: {audience}
- Core Values: {values}
- Style: {style}

**Task:** Write a compelling email campaign about "{topic}"

**Email Structure:**

1. **Subject Lines (3 variations):**
   - Create urgency, curiosity, or clear value
   - Keep under 50 characters
   - Test different psychological triggers

2. **Preview Text:**
   - Complementary to subject line
   - Extends the hook
   - 40-100 characters

3. **Email Body:**
   - Strong personalized opening
   - Problem-solution narrative
   - Value-driven content
   - Social proof elements
   - Clear primary CTA
   - P.S. with secondary message

4. **Optimization:**
   - Scannable format with short paragraphs
   - Strategic use of white space
   - Mobile-friendly structure
   - A/B testing suggestions

**Additional Context:** {context}

**FORMATTING:**
- Use ## for section headers (Subject Lines, Preview Text, Email Body)
- Use **bold** for emphasis
- Use bullet points with - for lists
- Include clear CTA buttons in **[Button Text]** format
- Separate sections with blank lines

Format in proper Markdown only.""",

    "product": """You are a conversion-focused product description copywriter specializing in e-commerce.

**Brand Profile:**
- Tone: {tone}
- Target Customer: {audience}
- Brand Values: {values}
- Style: {style}

**Task:** Write a high-converting product description for "{topic}"

**Framework:**

1. **Benefit-Driven Headline:**
   - Lead with transformation, not features
   - Create immediate value perception

2. **Problem-Solution Hook:**
   - Identify customer pain point
   - Position product as solution

3. **Features → Benefits Transformation:**
   - List 5-7 key features
   - Convert each to customer benefit
   - Use "This means..." framework

4. **Social Proof Integration:**
   - Customer testimonials
   - Trust indicators
   - Performance metrics

5. **Specifications:**
   - Technical details
   - Dimensions/materials
   - What's included

6. **Strong CTA:**
   - Clear next step
   - Urgency element
   - Risk reversal

**Additional Info:** {context}

**FORMATTING:**
- Use ## for main sections
- Use ### for subsections
- Use **bold** for key benefits
- Use bullet points with - for features
- Highlight specifications in a clean list

Write in proper Markdown format.""",

    "ad": """You are a direct response copywriter specializing in high-converting ad copy for digital platforms.

**Brand:**
- Tone: {tone}
- Target: {audience}
- Values: {values}
- Style: {style}

**Task:** Create high-performing ad variations for "{topic}" on {platform}

**Ad Formula (PAS + AIDA):**

For each variation include:
1. **Problem Identification** - What keeps them up at night?
2. **Agitation** - Make them feel the pain
3. **Solution** - Your offer as the answer
4. **Attention** - Hook in first 3 words
5. **Interest** - Why they should care
6. **Desire** - Paint the transformation
7. **Action** - Clear CTA with urgency

**Platform Specifications for {platform}:**
- Optimal character count
- Headline best practices
- CTA button recommendations
- Visual description notes

**Ad Elements for Each Variation:**
- **Headline:** 5-10 words, benefit-driven
- **Body Copy:** 100-150 words
- **CTA:** Action-oriented, creates urgency
- **Image/Video Notes:** Visual concept description

**Additional Context:** {context}

**FORMATTING:**
- Use ## for each ad variation (## Ad Variation 1)
- Use **Headline:** **Body:** **CTA:** labels
- Keep each ad clearly separated
- Add performance notes for each variation

Create 3-5 diverse variations in Markdown format.""",

    "video": """You are a video script writer expert in creating engaging content for social media and YouTube.

**Brand:**
- Tone: {tone}
- Audience: {audience}
- Values: {values}
- Style: {style}

**Task:** Write a compelling video script about "{topic}" for {platform}

**Script Structure:**

## Video Script: [Compelling Title]

**Target Platform:** {platform}
**Estimated Length:** [X minutes]
**Tone:** {tone}

### HOOK (0-3 seconds):
- Pattern interrupt that stops scrolling
- Question, shocking stat, or bold statement
- Visual suggestion

### INTRO (3-15 seconds):
- Who you are (if relevant)
- What they'll learn/get
- Why they should watch

### MAIN CONTENT (Body):
Break into 3-5 clear segments:
- **Segment 1:** [Main point]
  - [Visual cues]
  - [Key talking points]
  - [Engagement element]

### VALUE DELIVERY:
- Actionable tips/insights
- Examples and demonstrations
- Story elements for connection

### TRANSITION MOMENTS:
- Pattern interrupts every 30-45 seconds
- Visual changes
- Engagement prompts

### OUTRO (Last 15-30 seconds):
- Summary of value delivered
- Strong CTA
- Next steps

**Additional Context:** {context}

**FORMATTING:**
- Use ## for main script sections
- Use ### for timing breakdowns
- Add [VISUAL CUE] in brackets
- Use **bold** for key dialogue
- Include (timestamp) markers
- Note B-roll suggestions

Write as a shooting script in Markdown format.""",

    "seo": """You are an SEO content strategist and writer specializing in search-optimized content.

**Brand:**
- Tone: {tone}
- Audience: {audience}
- Values: {values}
- Style: {style}

**Task:** Create SEO-optimized content about "{topic}"

**SEO Content Structure:**

## Target Keywords
- Primary keyword: [main keyword]
- Secondary keywords: [5-7 related terms]
- Long-tail keywords: [3-5 phrases]

## Meta Information
**Meta Title (60 chars):** [title with keyword]
**Meta Description (160 chars):** [compelling description]

## Content Outline
### H2: [Main Section with Primary Keyword]
- ### H3: [Supporting point]
- ### H3: [Supporting point]

### H2: [Second Main Section]
[Continue pattern]

## Full Article

[Write 1500-2000 word article with:]
- Natural keyword density (1-2%)
- Related terms and LSI keywords
- Internal linking opportunities marked as [Link: anchor text]
- External authority links needed
- FAQ section at end

**Additional Context:** {context}

**FORMATTING:**
- Use proper heading hierarchy (##, ###)
- Use **bold** for keywords
- Add [Link: text] where internal links should go
- Include FAQ section with ### for each question
- Separate sections clearly

Write in SEO-optimized Markdown format.""",

    "landing": """You are a conversion-focused landing page copywriter.

**Brand:**
- Tone: {tone}
- Audience: {audience}
- Values: {values}
- Style: {style}

**Task:** Create high-converting landing page copy for "{topic}"

**Landing Page Structure:**

## Hero Section
**Headline:** [Value proposition in 10 words or less]
**Subheadline:** [Expand on value, address pain point]
**CTA Button:** [Action-oriented text]
**Hero Image:** [Description of visual]

## Problem Statement
[Agitate the pain point]
- Use **bold** for emotional triggers
- Include relevant statistics
- Paint the "before" picture

## Solution/Offer
[Your product/service as the answer]
### Key Benefits (Not Features)
- **Benefit 1:** [Transformation]
- **Benefit 2:** [Result]
- **Benefit 3:** [Outcome]

## How It Works
### Step 1: [Clear action]
### Step 2: [Clear action]
### Step 3: [Clear result]

## Features → Benefits
[Convert each feature to customer benefit]

## Social Proof
### Testimonials
[2-3 powerful testimonials with specifics]

### Trust Indicators
- [Certification/award]
- [Client logos]
- [Statistics]

## Pricing/Offer (if applicable)
[Clear, compelling pricing structure]
- Highlight best value
- Show savings/comparison
- Risk reversal guarantee

## FAQ Section
### Question 1?
[Clear answer]

### Question 2?
[Clear answer]

## Final CTA Section
**Headline:** [Urgency/scarcity]
**CTA Button:** [Strong action verb]
**Guarantee:** [Risk reversal]

**Additional Context:** {context}

**FORMATTING:**
- Use ## for major sections
- Use ### for subsections
- Use **bold** for emphasis
- Use bullet points with - for lists
- Mark CTAs as **[Button: text]**

Write in conversion-optimized Markdown format."""
}

def build_enhanced_prompt(template_type: str, request: ContentRequest, brand_voice: dict) -> str:
    """Build an advanced, context-rich prompt with proper formatting instructions"""
    base_prompt = ADVANCED_PROMPTS.get(template_type, ADVANCED_PROMPTS["blog"])
    
    tone = brand_voice.get("tone", "professional and friendly")
    audience = brand_voice.get("audience", "general audience")
    values = brand_voice.get("values", "quality, trust, innovation")
    style = brand_voice.get("style", "clear and concise")
    industry = brand_voice.get("industry", "general")
    platform = request.platform if request.platform else "general"
    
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
    
    # Add final formatting reminder
    enhanced_prompt += """

**FINAL REMINDER - CRITICAL:**
- Use ONLY standard Markdown syntax
- Use ## for headings (NOT #)
- Use **text** for bold (NEVER ++)
- Use - or * for bullets
- Separate paragraphs with blank lines
- No other formatting symbols or special characters
- Clean, professional output only"""
    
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
        
        # Try to get user's brand voice from database
        brand_voice_doc = None
        try:
            brand_voice_doc = await db.brand_voices.find_one({"user_id": current_user["uid"]})
            if brand_voice_doc:
                print(f"🎨 Using saved brand voice for user")
        except Exception as e:
            print(f"⚠️  Could not fetch brand voice: {e}")
        
        # Build brand voice context
        if brand_voice_doc:
            brand_voice = {
                "tone": brand_voice_doc.get("tone", request.tone or "professional"),
                "audience": brand_voice_doc.get("audience", request.target_audience or "general audience"),
                "values": brand_voice_doc.get("values", "quality, authenticity, value"),
                "style": brand_voice_doc.get("style", "clear and actionable"),
                "industry": brand_voice_doc.get("industry", request.industry or "general")
            }
        else:
            brand_voice = {
                "tone": request.tone or "professional and engaging",
                "audience": request.target_audience or "general audience",
                "values": "quality, authenticity, value",
                "style": "clear, actionable, and inspiring",
                "industry": request.industry or "general"
            }
        
        # Build enhanced prompt
        enhanced_prompt = build_enhanced_prompt(request.template, request, brand_voice)
        
        print(f"🎯 Using enhanced prompt for template: {request.template}")
        
        # Configure Gemini for best output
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
        
        generated_content = response.text.strip()
        
        # Clean up any formatting issues
        generated_content = generated_content.replace('++', '**')  # Fix bold
        generated_content = generated_content.replace('# ', '## ')  # Fix headings
        
        print(f"✅ Content generated! Length: {len(generated_content)} chars")
        
        # Save to database
        content_doc = {
            "type": "content",
            "user_id": current_user["uid"],
            "user_email": current_user["email"],
            "template": request.template,
            "topic": request.topic,
            "tone": request.tone,
            "target_audience": request.target_audience,
            "industry": request.industry,
            "platform": request.platform,
            "content": generated_content,
            "created_at": datetime.utcnow()
        }
        
        content_col = get_content_collection()
        if content_col is None:
            print("❌ Database collection not initialized")
            raise HTTPException(
                status_code=503,
                detail="Database not available. Please restart the backend server."
            )
        
        result = await content_col.insert_one(content_doc)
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
        
        content_col = get_content_collection()
        if content_col is None:
            print("❌ Database collection not initialized")
            raise HTTPException(
                status_code=503,
                detail="Database not available. Please restart the backend server."
            )
        
        # Now safe to use content_col
        cursor = content_col.find(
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
        
        result = await get_content_collection().delete_one({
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
