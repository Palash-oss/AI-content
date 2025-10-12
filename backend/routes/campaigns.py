from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from utils.auth import get_current_user
from database import get_content_collection
import google.generativeai as genai
import os
from datetime import datetime
import re

router = APIRouter()

class CampaignRequest(BaseModel):
    prompt: str

class CampaignResponse(BaseModel):
    campaign_name: str
    overview: str
    strategy: str
    timeline: str
    touchpoints: str
    content_assets: str
    metrics: str
    flowchart: str

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def clean_mermaid_syntax(mermaid_code: str) -> str:
    """Clean and validate Mermaid syntax"""
    try:
        # Remove any existing code block markers
        mermaid_code = re.sub(r'```mermaid\s*', '', mermaid_code)
        mermaid_code = re.sub(r'```\s*$', '', mermaid_code)
        
        # Split into lines
        lines = mermaid_code.strip().split('\n')
        cleaned_lines = []
        
        for line in lines:
            # Skip empty lines
            if not line.strip():
                continue
                
            # Keep the graph declaration
            if line.strip().startswith('graph'):
                cleaned_lines.append(line.strip())
                continue
            
            # Clean node definitions and connections
            # Replace problematic characters in labels
            line = line.strip()
            
            # Find all text within brackets and quotes, and clean them
            def clean_label(match):
                label = match.group(1)
                # Remove or replace special characters that break Mermaid
                label = label.replace('(', '').replace(')', '')
                label = label.replace('[', '').replace(']', '')
                label = label.replace('{', '').replace('}', '')
                label = label.replace(',', ' -')
                label = label.replace(':', ' -')
                label = label.replace(';', '')
                # Limit length
                if len(label) > 50:
                    label = label[:47] + '...'
                return f'[{label}]'
            
            # Clean labels in square brackets
            line = re.sub(r'\[([^\]]+)\]', clean_label, line)
            
            # Clean labels in quotes
            line = re.sub(r'"([^"]+)"', lambda m: f'"{clean_label(m)[1:-1]}"', line)
            
            cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    except Exception as e:
        print(f"Error cleaning Mermaid syntax: {e}")
        # Return a simple default flowchart
        return """graph LR
    A[Campaign Start] --> B[Awareness]
    B --> C[Consideration]
    C --> D[Conversion]
    D --> E[Retention]"""

@router.post("/generate", response_model=CampaignResponse)
async def generate_campaign(
    request: CampaignRequest,
    current_user: dict = Depends(get_current_user)
):
    """Generate a comprehensive marketing campaign with Mermaid flowchart"""
    try:
        print(f"\n{'='*60}")
        print(f"🚀 Campaign generation request from: {current_user['email']}")
        print(f"📝 Prompt: {request.prompt}")
        print(f"{'='*60}\n")
        
        campaign_prompt = f"""You are an expert marketing strategist and campaign planner. Create a comprehensive, professional marketing campaign based on this request:

"{request.prompt}"

Generate a detailed campaign plan with the following sections:

1. CAMPAIGN NAME: Create a catchy, memorable campaign name (max 50 characters)

2. OVERVIEW: 2-3 sentences describing the campaign's core concept and value proposition

3. STRATEGY: Detailed strategic approach including:
   - Target audience analysis
   - Key messaging pillars
   - Competitive positioning
   - Channel strategy
   - Budget considerations

4. TIMELINE: Week-by-week breakdown of campaign phases:
   - Pre-launch (2 weeks)
   - Launch week
   - Growth phase (4 weeks)
   - Optimization phase (2 weeks)
   
5. KEY TOUCHPOINTS: List all customer touchpoints across the journey:
   - Awareness stage
   - Consideration stage
   - Conversion stage
   - Retention stage

6. CONTENT ASSETS NEEDED: Comprehensive list of content to create:
   - Blog posts
   - Social media content
   - Email sequences
   - Video content
   - Landing pages
   - Ad creatives

7. SUCCESS METRICS: KPIs and measurement framework:
   - Primary metrics
   - Secondary metrics
   - Tracking methods

8. MERMAID FLOWCHART: Create a simple, clean Mermaid.js flowchart showing the campaign journey. 

IMPORTANT FLOWCHART RULES:
- Use ONLY simple node labels (max 30 characters each)
- NO special characters like ()[]{{}}:;, in labels
- Use simple words only
- Maximum 15 nodes
- Keep it clean and readable
- Use format: A[Simple Label] --> B[Next Step]

Example format:
```mermaid
graph LR
    A[Campaign Start] --> B[Social Media]
    A --> C[Email Marketing]
    B --> D[Website Visit]
    C --> D
    D --> E[Lead Form]
    E --> F[Nurture Sequence]
    F --> G[Purchase]
    G --> H[Onboarding]
    H --> I[Retention]
```

Format your response EXACTLY like this:

CAMPAIGN_NAME: [Name here]

OVERVIEW: [Overview here]

STRATEGY:
[Strategy here]

TIMELINE:
[Timeline here]

TOUCHPOINTS:
[Touchpoints here]

CONTENT_ASSETS:
[Assets here]

METRICS:
[Metrics here]

FLOWCHART:
```mermaid
graph LR
    A[Start] --> B[Next]
    B --> C[End]
```

Make it professional, actionable, and campaign-ready. Keep flowchart labels SHORT and SIMPLE."""

        model = genai.GenerativeModel(
            model_name=os.getenv("GEMINI_MODEL", "gemini-2.0-flash-exp"),
            generation_config={
                "temperature": 0.7,
                "top_p": 0.95,
                "max_output_tokens": 8192,
            }
        )
        
        print("🤖 Generating campaign with Gemini AI...")
        response = model.generate_content(campaign_prompt)
        
        if not response or not response.text:
            raise HTTPException(status_code=500, detail="Failed to generate campaign")
        
        content = response.text
        print(f"✅ Campaign generated! Length: {len(content)} characters")
        
        # Parse the response
        def extract_section(text, start_marker, end_marker=None):
            try:
                start_idx = text.find(start_marker)
                if start_idx == -1:
                    return ""
                start_idx += len(start_marker)
                
                if end_marker:
                    end_idx = text.find(end_marker, start_idx)
                    if end_idx == -1:
                        return text[start_idx:].strip()
                    return text[start_idx:end_idx].strip()
                return text[start_idx:].strip()
            except:
                return ""
        
        campaign_name = extract_section(content, "CAMPAIGN_NAME:", "OVERVIEW:").strip()
        overview = extract_section(content, "OVERVIEW:", "STRATEGY:").strip()
        strategy = extract_section(content, "STRATEGY:", "TIMELINE:").strip()
        timeline = extract_section(content, "TIMELINE:", "TOUCHPOINTS:").strip()
        touchpoints = extract_section(content, "TOUCHPOINTS:", "CONTENT_ASSETS:").strip()
        content_assets = extract_section(content, "CONTENT_ASSETS:", "METRICS:").strip()
        metrics = extract_section(content, "METRICS:", "FLOWCHART:").strip()
        
        # Extract and clean Mermaid flowchart
        flowchart_start = content.find("```mermaid")
        flowchart_end = content.find("```", flowchart_start + 10)
        
        if flowchart_start != -1 and flowchart_end != -1:
            raw_flowchart = content[flowchart_start:flowchart_end + 3]
            # Clean the flowchart syntax
            cleaned_code = clean_mermaid_syntax(raw_flowchart)
            flowchart = f"```mermaid\n{cleaned_code}\n```"
            print(f"✅ Flowchart extracted and cleaned")
        else:
            # Default flowchart if parsing fails
            flowchart = """```mermaid
graph LR
    A[Campaign Launch] --> B[Awareness Phase]
    B --> C[Social Media]
    B --> D[Content Marketing]
    C --> E[Engagement]
    D --> E
    E --> F[Lead Generation]
    F --> G[Nurture Sequence]
    G --> H[Conversion]
    H --> I[Onboarding]
    I --> J[Retention]
    J --> K[Advocacy]
```"""
            print("⚠️ Using default flowchart")
        
        # Save to database with type field
        campaign_doc = {
            "type": "campaign",
            "user_id": current_user["uid"],
            "user_email": current_user["email"],
            "prompt": request.prompt,
            "campaign_name": campaign_name,
            "overview": overview,
            "strategy": strategy,
            "timeline": timeline,
            "touchpoints": touchpoints,
            "content_assets": content_assets,
            "metrics": metrics,
            "flowchart": flowchart,
            "full_content": content,
            "created_at": datetime.utcnow()
        }
        
        print(f"💾 Saving campaign document:")
        print(f"   Type: {campaign_doc['type']}")
        print(f"   Campaign Name: {campaign_doc['campaign_name']}")
        print(f"   Has Flowchart: {bool(campaign_doc['flowchart'])}")
        print(f"   Keys: {list(campaign_doc.keys())}")
        
        content_collection = get_content_collection()
        result = await content_collection.insert_one(campaign_doc)
        print(f"✅ Campaign saved with ID: {result.inserted_id}")
        
        return CampaignResponse(
            campaign_name=campaign_name or "Marketing Campaign",
            overview=overview or "Campaign overview not available",
            strategy=strategy,
            timeline=timeline,
            touchpoints=touchpoints,
            content_assets=content_assets,
            metrics=metrics,
            flowchart=flowchart
        )
        
    except Exception as e:
        print(f"❌ Campaign generation error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(
            status_code=500,
            detail=f"Campaign generation failed: {str(e)}"
        )