from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from services.gemini_service import gemini_service
from services.influencer_service import InfluencerProfile, Platform
from datetime import datetime
import re
import json

@dataclass
class OutreachTemplate:
    id: str
    name: str
    category: str
    tone: str  # professional, casual, friendly, formal
    purpose: str  # collaboration, sponsorship, review, partnership
    template: str
    variables: List[str]

@dataclass
class CampaignContext:
    brand_name: str
    product_service: str
    campaign_goal: str
    campaign_type: str  # product_launch, brand_awareness, lead_generation, etc.
    budget_range: Optional[str] = None
    timeline: Optional[str] = None
    key_message: Optional[str] = None
    compensation_type: str = "negotiable"  # monetary, product, commission, etc.
    target_audience: Optional[str] = None
    campaign_hashtags: List[str] = None

@dataclass
class OutreachMessage:
    subject: str
    message: str
    follow_up_message: str
    personalization_score: float
    template_used: str
    generated_at: datetime
    platform_specific_notes: List[str]

class OutreachService:
    def __init__(self):
        self.templates = self._load_outreach_templates()
        
    def _load_outreach_templates(self) -> List[OutreachTemplate]:
        """Load predefined outreach templates"""
        return [
            OutreachTemplate(
                id="collaboration_casual",
                name="Casual Collaboration Request",
                category="collaboration",
                tone="casual",
                purpose="collaboration",
                template="Hi {influencer_name}! 👋\n\nI hope you're doing well! I've been following your {platform} and absolutely love your content about {niche}. Your recent post about {recent_topic} was amazing!\n\nI'm reaching out from {brand_name} because we'd love to collaborate with you on {campaign_description}. We think your audience would really connect with {product_service}.\n\nWe're offering {compensation} and would love to hear your thoughts! Are you open to a quick chat about this?\n\nBest,\n{sender_name}",
                variables=["influencer_name", "platform", "niche", "recent_topic", "brand_name", "campaign_description", "product_service", "compensation", "sender_name"]
            ),
            OutreachTemplate(
                id="professional_sponsorship",
                name="Professional Sponsorship Offer",
                category="sponsorship",
                tone="professional",
                purpose="sponsorship",
                template="Dear {influencer_name},\n\nI hope this message finds you well. My name is {sender_name}, and I represent {brand_name}.\n\nWe have been impressed by your {platform} presence and the quality of your content in the {niche} space. Your engagement rates and authentic connection with your audience of {followers_count} followers align perfectly with our brand values.\n\nWe would like to propose a sponsored partnership for our {product_service}. This collaboration would involve {campaign_details} over a period of {timeline}.\n\nIn return, we are prepared to offer {compensation} along with {additional_benefits}.\n\nI would be delighted to discuss this opportunity further at your convenience. Please let me know if you would be interested in exploring this partnership.\n\nBest regards,\n{sender_name}\n{brand_name}",
                variables=["influencer_name", "sender_name", "brand_name", "platform", "niche", "followers_count", "product_service", "campaign_details", "timeline", "compensation", "additional_benefits"]
            ),
            OutreachTemplate(
                id="product_review",
                name="Product Review Request",
                category="review",
                tone="friendly",
                purpose="review",
                template="Hi {influencer_name}!\n\nI'm {sender_name} from {brand_name}, and I've been following your {platform} content. Your reviews in the {niche} category are always so thorough and helpful!\n\nWe just launched {product_service} and think it would be perfect for your audience. We'd love to send you a complimentary {product_service} in exchange for an honest review.\n\nNo strings attached - if you don't love it, you don't have to post about it! We're just confident that you and your {followers_count} followers will find it valuable.\n\nWould you be interested? I can have it shipped out to you this week!\n\nCheers,\n{sender_name}",
                variables=["influencer_name", "sender_name", "brand_name", "platform", "niche", "product_service", "followers_count"]
            ),
            OutreachTemplate(
                id="long_term_partnership",
                name="Long-term Partnership Proposal",
                category="partnership",
                tone="professional",
                purpose="partnership",
                template="Dear {influencer_name},\n\nI am writing to you on behalf of {brand_name} to propose a long-term partnership opportunity.\n\nYour consistent, high-quality content in the {niche} space and your engaged community of {followers_count} followers make you an ideal partner for our brand's growth strategy.\n\nWe are looking to establish a {timeline} partnership that would include:\n• Monthly sponsored content\n• Exclusive product access\n• Performance-based bonuses\n• Your own discount code for your audience\n\nThis partnership would provide you with {compensation} monthly, plus additional performance incentives.\n\nWe believe this collaboration would be mutually beneficial and would love to discuss the details further.\n\nPlease let me know your thoughts on this opportunity.\n\nWarm regards,\n{sender_name}\nPartnership Manager, {brand_name}",
                variables=["influencer_name", "brand_name", "niche", "followers_count", "timeline", "compensation", "sender_name"]
            )
        ]
    
    async def generate_personalized_outreach(
        self,
        influencer: InfluencerProfile,
        campaign_context: CampaignContext,
        template_preference: Optional[str] = None,
        sender_name: str = "Marketing Team"
    ) -> OutreachMessage:
        """Generate a personalized outreach message for an influencer"""
        
        # Select the best template
        template = self._select_best_template(
            influencer, campaign_context, template_preference
        )
        
        # Generate personalized content using AI
        personalized_content = await self._generate_ai_personalization(
            influencer, campaign_context, template
        )
        
        # Create the outreach message
        subject = await self._generate_subject_line(influencer, campaign_context)
        message = await self._create_personalized_message(
            template, personalized_content, influencer, campaign_context, sender_name
        )
        follow_up = await self._generate_follow_up_message(
            influencer, campaign_context, sender_name
        )
        
        # Calculate personalization score
        personalization_score = self._calculate_personalization_score(
            message, influencer, personalized_content
        )
        
        # Generate platform-specific notes
        platform_notes = self._generate_platform_specific_notes(influencer.platform)
        
        return OutreachMessage(
            subject=subject,
            message=message,
            follow_up_message=follow_up,
            personalization_score=personalization_score,
            template_used=template.id,
            generated_at=datetime.utcnow(),
            platform_specific_notes=platform_notes
        )
    
    def _select_best_template(
        self,
        influencer: InfluencerProfile,
        campaign_context: CampaignContext,
        template_preference: Optional[str] = None
    ) -> OutreachTemplate:
        """Select the best template based on influencer and campaign context"""
        
        if template_preference:
            for template in self.templates:
                if template.id == template_preference:
                    return template
        
        # Score templates based on context
        scored_templates = []
        
        for template in self.templates:
            score = 0
            
            # Match purpose with campaign goal
            if campaign_context.campaign_goal.lower() in template.purpose:
                score += 3
            
            # Match tone with influencer style
            if influencer.followers_count < 10000 and template.tone == "casual":
                score += 2
            elif influencer.followers_count > 100000 and template.tone == "professional":
                score += 2
            elif template.tone == "friendly":
                score += 1
            
            # Verified influencers often prefer professional approach
            if influencer.verified and template.tone == "professional":
                score += 1
            
            scored_templates.append((template, score))
        
        # Return the highest scoring template
        return max(scored_templates, key=lambda x: x[1])[0]
    
    async def _generate_ai_personalization(
        self,
        influencer: InfluencerProfile,
        campaign_context: CampaignContext,
        template: OutreachTemplate
    ) -> Dict[str, str]:
        """Use AI to generate personalized content elements"""
        
        prompt = f"""
        Generate personalized outreach content for an influencer collaboration.
        
        Influencer Profile:
        - Name: {influencer.display_name}
        - Platform: {influencer.platform.value}
        - Followers: {influencer.followers_count:,}
        - Niche: {', '.join(influencer.niche)}
        - Bio: {influencer.bio[:200]}
        - Engagement Rate: {influencer.engagement_rate}%
        - Verified: {influencer.verified}
        
        Campaign Context:
        - Brand: {campaign_context.brand_name}
        - Product/Service: {campaign_context.product_service}
        - Goal: {campaign_context.campaign_goal}
        - Target Audience: {campaign_context.target_audience or 'Not specified'}
        - Budget Range: {campaign_context.budget_range or 'Not specified'}
        - Timeline: {campaign_context.timeline or 'Flexible'}
        
        Template Type: {template.name} ({template.tone} tone)
        
        Generate the following personalized elements:
        1. A compelling reason why this influencer is perfect for the campaign (2-3 sentences)
        2. A recent content topic the influencer might have posted about (infer from their niche)
        3. Specific benefits this collaboration would bring to their audience
        4. An appropriate compensation mention based on their follower count and engagement
        5. A campaign description that matches their content style
        
        Format as JSON with keys: reason, recent_topic, benefits, compensation, campaign_description
        Keep it authentic and avoid overly promotional language.
        """
        
        try:
            response = await gemini_service.generate_content(prompt, max_tokens=800)
            content = response.get('content', '')
            
            # Try to parse as JSON
            try:
                personalized_content = json.loads(content)
            except json.JSONDecodeError:
                # Fallback to manual parsing if JSON parsing fails
                personalized_content = self._parse_ai_response(content)
            
            return personalized_content
            
        except Exception as e:
            print(f"Error generating AI personalization: {str(e)}")
            return self._get_fallback_personalization(influencer, campaign_context)
    
    def _parse_ai_response(self, content: str) -> Dict[str, str]:
        """Parse AI response when JSON parsing fails"""
        personalized_content = {}
        
        # Extract content using regex patterns
        patterns = {
            'reason': r'reason["\s:]*([^"}]+)',
            'recent_topic': r'recent_topic["\s:]*([^"}]+)',
            'benefits': r'benefits["\s:]*([^"}]+)',
            'compensation': r'compensation["\s:]*([^"}]+)',
            'campaign_description': r'campaign_description["\s:]*([^"}]+)'
        }
        
        for key, pattern in patterns.items():
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                personalized_content[key] = match.group(1).strip()
        
        return personalized_content
    
    def _get_fallback_personalization(
        self,
        influencer: InfluencerProfile,
        campaign_context: CampaignContext
    ) -> Dict[str, str]:
        """Provide fallback personalization when AI generation fails"""
        niche_str = ', '.join(influencer.niche)
        
        compensation = "competitive compensation"
        if influencer.followers_count < 10000:
            compensation = "product gifts and monetary compensation"
        elif influencer.followers_count < 100000:
            compensation = "$200-500 per post plus products"
        else:
            compensation = "premium compensation package"
        
        return {
            'reason': f"Your expertise in {niche_str} and strong engagement with {influencer.followers_count:,} followers makes you an ideal partner for our campaign.",
            'recent_topic': f"latest {niche_str} trends",
            'benefits': f"exclusive access to our {campaign_context.product_service} before public release",
            'compensation': compensation,
            'campaign_description': f"authentic content showcasing {campaign_context.product_service} to your {niche_str} audience"
        }
    
    async def _generate_subject_line(
        self,
        influencer: InfluencerProfile,
        campaign_context: CampaignContext
    ) -> str:
        """Generate an engaging subject line"""
        
        subject_templates = [
            f"Partnership Opportunity with {campaign_context.brand_name}",
            f"Collaboration Proposal - {campaign_context.brand_name}",
            f"Love Your {', '.join(influencer.niche)} Content - Let's Collaborate!",
            f"Exclusive Partnership Opportunity",
            f"{campaign_context.brand_name} x {influencer.display_name}?",
        ]
        
        # Use AI to generate a more personalized subject line
        prompt = f"""
        Generate 3 engaging email subject lines for an influencer outreach campaign.
        
        Influencer: {influencer.display_name} ({', '.join(influencer.niche)} content creator)
        Brand: {campaign_context.brand_name}
        Product: {campaign_context.product_service}
        Goal: {campaign_context.campaign_goal}
        
        Subject lines should be:
        - Under 60 characters
        - Personalized but professional
        - Likely to get opened
        - Not overly promotional
        
        Return just the 3 subject lines, one per line.
        """
        
        try:
            response = await gemini_service.generate_content(prompt, max_tokens=200)
            ai_subjects = response.get('content', '').strip().split('\n')
            
            if ai_subjects and ai_subjects[0]:
                # Return the first AI-generated subject line
                return ai_subjects[0].strip().strip('"').strip("'")
        except Exception as e:
            print(f"Error generating AI subject line: {str(e)}")
        
        # Fallback to template-based subject
        return subject_templates[0]
    
    async def _create_personalized_message(
        self,
        template: OutreachTemplate,
        personalized_content: Dict[str, str],
        influencer: InfluencerProfile,
        campaign_context: CampaignContext,
        sender_name: str
    ) -> str:
        """Create the final personalized message"""
        
        # Create a mapping of all variables
        variable_map = {
            'influencer_name': influencer.display_name,
            'sender_name': sender_name,
            'brand_name': campaign_context.brand_name,
            'platform': influencer.platform.value.capitalize(),
            'niche': ', '.join(influencer.niche),
            'followers_count': f"{influencer.followers_count:,}",
            'product_service': campaign_context.product_service,
            'campaign_description': personalized_content.get('campaign_description', campaign_context.campaign_goal),
            'compensation': personalized_content.get('compensation', campaign_context.compensation_type),
            'timeline': campaign_context.timeline or 'flexible timeline',
            'recent_topic': personalized_content.get('recent_topic', f"your {', '.join(influencer.niche)} content"),
            'campaign_details': f"create {campaign_context.campaign_type} content featuring {campaign_context.product_service}",
            'additional_benefits': personalized_content.get('benefits', 'exclusive early access to new products')
        }
        
        # Replace variables in template
        message = template.template
        for var, value in variable_map.items():
            placeholder = f"{{{var}}}"
            if placeholder in message:
                message = message.replace(placeholder, str(value))
        
        return message
    
    async def _generate_follow_up_message(
        self,
        influencer: InfluencerProfile,
        campaign_context: CampaignContext,
        sender_name: str
    ) -> str:
        """Generate a follow-up message"""
        
        follow_up_template = f"""Hi {influencer.display_name},
        
I wanted to follow up on my previous message about the {campaign_context.brand_name} collaboration opportunity.

I understand you must receive many partnership requests, but I genuinely believe this collaboration would be valuable for both your audience and our brand.

Would you be available for a quick 15-minute call this week to discuss the details? I'm flexible with timing and can work around your schedule.

Looking forward to hearing from you!

Best regards,
{sender_name}"""

        return follow_up_template
    
    def _calculate_personalization_score(
        self,
        message: str,
        influencer: InfluencerProfile,
        personalized_content: Dict[str, str]
    ) -> float:
        """Calculate how personalized the message is (0-10 scale)"""
        score = 0.0
        
        # Check for influencer name usage
        if influencer.display_name.lower() in message.lower():
            score += 2.0
        
        # Check for niche mentions
        niche_mentions = sum(1 for niche in influencer.niche if niche.lower() in message.lower())
        score += min(niche_mentions * 1.5, 3.0)
        
        # Check for follower count mention
        if str(influencer.followers_count) in message or f"{influencer.followers_count:,}" in message:
            score += 1.0
        
        # Check for platform mention
        if influencer.platform.value.lower() in message.lower():
            score += 1.0
        
        # Check for personalized content usage
        if personalized_content:
            score += len(personalized_content) * 0.5
        
        # Bonus for verified influencers (shows research)
        if influencer.verified and "verified" in message.lower():
            score += 1.0
        
        return min(score, 10.0)
    
    def _generate_platform_specific_notes(self, platform: Platform) -> List[str]:
        """Generate platform-specific outreach notes"""
        notes = {
            Platform.TWITTER: [
                "Consider reaching out via DM first",
                "Keep initial message under 280 characters",
                "Mention their most engaging recent tweet",
                "Use relevant hashtags in your outreach"
            ],
            Platform.INSTAGRAM: [
                "Instagram business emails are often in bio",
                "Stories collaborations have high engagement",
                "Consider Instagram Reels for product demos",
                "Tag them in related posts to get noticed first"
            ],
            Platform.YOUTUBE: [
                "YouTube creators prefer email for business",
                "Mention their most popular recent video",
                "Consider sponsoring specific video series",
                "Allow creative freedom for authentic integration"
            ],
            Platform.TIKTOK: [
                "TikTok moves fast - be concise and clear",
                "Trending audio/effects integration opportunities",
                "Consider challenge-based campaigns",
                "Young audience - keep tone casual and fun"
            ],
            Platform.LINKEDIN: [
                "Professional tone is essential",
                "B2B opportunities work well",
                "Industry expertise and thought leadership",
                "Connection requests with personalized notes"
            ]
        }
        
        return notes.get(platform, ["Customize approach based on platform best practices"])
    
    async def generate_bulk_outreach(
        self,
        influencers: List[InfluencerProfile],
        campaign_context: CampaignContext,
        sender_name: str = "Marketing Team"
    ) -> List[OutreachMessage]:
        """Generate personalized outreach messages for multiple influencers"""
        
        messages = []
        for influencer in influencers:
            try:
                message = await self.generate_personalized_outreach(
                    influencer, campaign_context, None, sender_name
                )
                messages.append(message)
            except Exception as e:
                print(f"Error generating outreach for {influencer.username}: {str(e)}")
                continue
        
        return messages

# Singleton instance
outreach_service = OutreachService()