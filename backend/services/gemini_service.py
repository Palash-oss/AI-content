import google.generativeai as genai
import os
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from google.generativeai.types import HarmCategory, HarmBlockThreshold

# Load environment variables
load_dotenv()

# Read configuration
_GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# Use gemini-2.0-flash - more stable and less restrictive than 2.5
_GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

# Configure Gemini API (safe even if key is missing; we'll check later)
genai.configure(api_key=_GEMINI_API_KEY)

class GeminiService:
    def __init__(self):
        self.ready = bool(_GEMINI_API_KEY)
        self.model_name = _GEMINI_MODEL
        self.model = genai.GenerativeModel(self.model_name)
        
    def _ensure_ready(self):
        if not self.ready:
            raise Exception(
                "GEMINI_API_KEY is not set. Add it to backend/.env and restart the server. "
                "Get one at https://makersuite.google.com/app/apikey"
            )
        
    async def generate_content(
        self,
        prompt: str,
        max_tokens: int = 1000,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """Generate content using Gemini API"""
        try:
            self._ensure_ready()
            # Configure generation parameters (dict is accepted by SDK)
            generation_config = {
                "max_output_tokens": max_tokens,
                "temperature": temperature,
            }
            
            # Generate content (synchronous SDK call inside async - acceptable for short calls)
            safety_settings = {
                HarmCategory.HARM_CATEGORY_HARASSMENT: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_HATE_SPEECH: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT: HarmBlockThreshold.BLOCK_NONE,
                HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT: HarmBlockThreshold.BLOCK_NONE,
            }
            
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config,
                safety_settings=safety_settings
            )
            
            # Handle safety blocks or empty response
            if not response or not response.candidates:
                return {
                    "content": "",
                    "error": "No content generated"
                }
            
            # Get text using the simple .text property (may raise ValueError if blocked)
            try:
                text = response.text
            except ValueError as ve:
                # Content was blocked by safety filters
                return {
                    "content": "",
                    "error": f"Content blocked: {str(ve)}"
                }
            
            if not text:
                # Try to extract a reason
                reason = None
                try:
                    if response.candidates:
                        cand = response.candidates[0]
                        if hasattr(cand, 'finish_reason'):
                            reason = str(cand.finish_reason)
                except Exception:
                    pass
                raise Exception(
                    f"Generation returned no text. Finish reason: {reason or 'unknown'}. "
                    "This can happen if content was blocked by safety filters. Try a different prompt."
                )
            
            return {
                "content": text,
                "usage": {
                    "model": self.model_name,
                }
            }
        except Exception as e:
            # Surface a helpful message up to the route layer
            raise Exception(f"Gemini generation failed: {str(e)}")
    
    async def generate_with_template(
        self,
        template_type: str,
        inputs: Dict[str, Any],
        brand_voice: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Generate content using a template"""
        prompt = self._build_prompt(template_type, inputs, brand_voice)
        return await self.generate_content(prompt)
    
    def _build_prompt(
        self,
        template_type: str,
        inputs: Dict[str, Any],
        brand_voice: Optional[Dict[str, Any]] = None
    ) -> str:
        """Build prompt based on template type and inputs"""
        base_prompt = ""
        
        if template_type == "blog_post":
            base_prompt = f"""Write a comprehensive blog post about "{inputs.get('topic', '')}".
            Target audience: {inputs.get('audience', 'general audience')}.
            Tone: {inputs.get('tone', 'professional and engaging')}.
            Include an engaging introduction, main content with subheadings, and a conclusion.
            Make it informative and easy to read. Use markdown headings. Provide actionable insights."""
            
        elif template_type == "social_media":
            base_prompt = f"""Create {inputs.get('platform', 'social media')} content about: {inputs.get('topic', '')}.
            Style: {inputs.get('style', 'engaging and conversational')}.
            Length: {inputs.get('length', 'short and punchy')}.
            Make it attention-grabbing and shareable."""
            
            # Add trending songs if requested
            if inputs.get('includeTrendingSongs') and inputs.get('selectedSongs'):
                import json
                songs = None
                try:
                    songs = json.loads(inputs.get('selectedSongs')) if isinstance(inputs.get('selectedSongs'), str) else inputs.get('selectedSongs')
                except Exception:
                    # If parsing fails or the data is malformed, skip adding trending songs
                    songs = None

                if songs:
                    songs_text = "\n".join([f"- {song['title']} by {song['artist']}" for song in songs])
                    base_prompt += f"""

            🎵 TRENDING SONGS 2025 TO REFERENCE:
            {songs_text}

            Incorporate or reference these trending songs naturally in your content to make it more relevant and engaging.
            """
            
        elif template_type == "email":
            base_prompt = f"""Write a {inputs.get('emailType', 'marketing')} email.
            Subject: {inputs.get('subject', '')}
            Purpose: {inputs.get('purpose', '')}
            Tone: {inputs.get('tone', 'professional and friendly')}.
            Include a compelling subject line and body text."""
            
        elif template_type == "product_description":
            base_prompt = f"""Write a compelling product description for: {inputs.get('productName', '')}.
            Key features: {inputs.get('features', 'innovative and high-quality')}.
            Target audience: {inputs.get('audience', 'general consumers')}.
            Tone: {inputs.get('tone', 'persuasive and informative')}.
            Make it sell the product effectively."""
            
        elif template_type == "ad_copy":
            base_prompt = f"""Create advertising copy for: {inputs.get('product', '')}.
            Platform: {inputs.get('platform', 'digital ads')}.
            Call-to-action: {inputs.get('cta', 'learn more')}.
            Tone: {inputs.get('tone', 'compelling and urgent')}.
            Make it convert viewers into customers."""
            
        elif template_type == "seo_content":
            base_prompt = f"""Create SEO-optimized content.
            Target keywords: {inputs.get('keywords', '')}
            Topic: {inputs.get('topic', '')}
            Word count: {inputs.get('wordCount', '500-700 words')}
            Include keywords naturally and make it search engine friendly."""
            
        elif template_type == "video_script":
            base_prompt = f"""Write a video script about: {inputs.get('topic', '')}.
            Duration: {inputs.get('duration', '2-3')} minutes
            Style: {inputs.get('style', 'educational')}.
            Include hook, main content, and call-to-action."""
            
        elif template_type == "landing_page":
            base_prompt = f"""Create high-converting landing page content for: {inputs.get('product', '')}.
            Key benefits: {inputs.get('benefits', '')}
            Call-to-action: {inputs.get('cta', 'Sign up now')}
            Include headline, benefits, and persuasive copy."""
            
        else:
            base_prompt = inputs.get('prompt', 'Generate creative content.')
        
        # Add brand voice if provided
        if brand_voice:
            base_prompt += f"""
            
            Brand Voice Guidelines:
            - Tone: {brand_voice.get('tone', '')}
            - Style: {brand_voice.get('style', '')}
            - Key messaging: {brand_voice.get('messaging', '')}
            - Target audience: {brand_voice.get('audience', '')}
            - Brand keywords: {brand_voice.get('keywords', '')}
            
            Please maintain this brand voice throughout the content."""
        
        return base_prompt
    
    async def improve_content(
        self,
        content: str,
        instructions: str
    ) -> Dict[str, Any]:
        """Improve existing content based on instructions"""
        prompt = f"""Improve the following content based on these instructions: {instructions}
        
        Original Content:
        {content}
        
        Please provide the improved version."""
        
        return await self.generate_content(prompt)
    
    async def generate_variations(
        self,
        content: str,
        count: int = 3
    ) -> Dict[str, Any]:
        """Generate variations of content"""
        prompt = f"""Generate {count} different variations of the following content.
        Each variation should maintain the same meaning but use different wording and structure.
        Separate each variation with "---VARIATION---"
        
        Original Content:
        {content}"""
        
        return await self.generate_content(prompt, max_tokens=1500)

# Singleton instance
gemini_service = GeminiService()
