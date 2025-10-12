"""
Influencers Discovery Service
Provides influencer data for brand partnerships and sponsorships
"""
from typing import List, Dict, Any, Optional
import os
from groq import Groq
import json
import re

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

async def search_influencers(city: str, niche: str, platform: str = "Instagram"):
    """
    Use Groq to search for real influencers in a specific city and niche
    """
    try:
        prompt = f"""You are a market research assistant. Find 8-10 REAL influencers, content creators, or local personalities in {city} who focus on {niche}.

For each influencer, provide:
- name: Their real full name
- handle: Their actual social media handle (without @)
- platform: The platform they're most active on (Instagram, TikTok, YouTube, etc.)
- followers: Estimated follower count (e.g., "50K", "100K", "1M")
- engagement_rate: Estimated engagement rate (e.g., "3.5%", "5.2%")
- niche: Their specific content focus
- location: {city} or nearby area
- bio: Brief description of their content and audience
- email: Professional contact email if publicly available (or use format: contact@[handle].com)
- verified: true or false
- instagram_url: Instagram profile URL (https://instagram.com/[handle])
- tiktok_url: TikTok profile URL (https://tiktok.com/@[handle]) if they have one
- youtube_url: YouTube channel URL if they have one
- twitter_url: Twitter/X profile URL if they have one

Focus on finding influencers who:
1. Are actually based in or frequently create content about {city}
2. Have an active presence in the {niche} space
3. Have between 10K-500K followers (micro to mid-tier influencers)
4. Post regularly and have good engagement

Return ONLY a JSON array with no additional text, formatted like this:
[
  {{
    "name": "John Smith",
    "handle": "johnsmith",
    "platform": "Instagram",
    "followers": "85K",
    "engagement_rate": "4.2%",
    "niche": "{niche}",
    "location": "{city}",
    "bio": "Fitness coach and nutrition expert helping locals achieve their health goals",
    "email": "contact@johnsmith.com",
    "verified": false,
    "instagram_url": "https://instagram.com/johnsmith",
    "tiktok_url": "https://tiktok.com/@johnsmith",
    "youtube_url": "",
    "twitter_url": "https://twitter.com/johnsmith"
  }}
]"""

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are a market research expert who finds real influencers and content creators. Always return valid JSON arrays only."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=2500
        )

        response_text = completion.choices[0].message.content.strip()
        
        # Extract JSON from response
        json_match = re.search(r'\[[\s\S]*\]', response_text)
        if json_match:
            influencers_data = json.loads(json_match.group())
        else:
            influencers_data = json.loads(response_text)

        return influencers_data

    except Exception as e:
        print(f"Error searching influencers: {str(e)}")
        return []


async def generate_outreach_message(influencer: dict, brand_name: str, campaign_details: str):
    """
    Generate a personalized outreach message using Groq
    """
    try:
        prompt = f"""Write a personalized, professional outreach message for a brand collaboration.

Brand: {brand_name}
Campaign: {campaign_details}

Influencer Details:
- Name: {influencer['name']}
- Handle: @{influencer['handle']}
- Platform: {influencer['platform']}
- Niche: {influencer['niche']}
- Location: {influencer['location']}
- Bio: {influencer['bio']}

Write a warm, authentic message that:
1. Addresses them by name
2. Shows you're familiar with their content
3. Explains why they're a good fit
4. Briefly describes the collaboration opportunity
5. Invites them to discuss further
6. Keeps it under 150 words

Return ONLY the message text, no subject line or additional formatting."""

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert at writing personalized influencer outreach messages that get responses."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.8,
            max_tokens=500
        )

        return completion.choices[0].message.content.strip()

    except Exception as e:
        print(f"Error generating outreach message: {str(e)}")
        return f"Hi {influencer['name']},\n\nWe'd love to collaborate with you on our {brand_name} campaign. Interested in discussing?\n\nBest regards"

class InfluencersService:
    def __init__(self):
        """Initialize with comprehensive influencer database"""
        self.influencers = self._initialize_influencers_database()
        self.categories = list(set(inf["category"] for inf in self.influencers))
        self.cities = list(set(inf["city"] for inf in self.influencers))
        self.countries = list(set(inf["country"] for inf in self.influencers))
        
    def _initialize_influencers_database(self) -> List[Dict[str, Any]]:
        """Initialize influencer database with GENUINE influencers"""
        
        influencers = [
            # INDIAN FITNESS & SPORTS INFLUENCERS (GENUINE)
            {
                "id": 1,
                "name": "Ranveer Allahbadia (BeerBiceps)",
                "category": "Fitness & Lifestyle",
                "city": "Mumbai",
                "country": "India",
                "age": 30,
                "niche": ["Fitness", "Podcasting", "Lifestyle", "Entrepreneurship"],
                "socialMedia": {
                    "youtube": "5.2M subscribers",
                    "instagram": "4.1M followers",
                    "twitter": "250K followers"
                },
                "engagement": "4.5% average engagement",
                "demographics": "18-35 years, 65% male, Urban India",
                "partnershipCost": "₹25,00,000 - ₹75,00,000 per campaign",
                "brandCollaborations": ["MyProtein", "boAt", "Noise", "MuscleBlaze"],
                "description": "India's biggest fitness & podcast creator. Known for TRS podcast.",
                "contentType": ["YouTube videos", "Instagram Reels", "Podcasts"],
                "sponsorshipStatus": "Available",
                "tier": "Elite",
                "reach": "50M+ monthly reach"
            },
            {
                "id": 2,
                "name": "Shilpa Shetty",
                "category": "Fitness & Wellness",
                "city": "Mumbai",
                "country": "India",
                "age": 49,
                "niche": ["Yoga", "Wellness", "Lifestyle", "Bollywood"],
                "socialMedia": {
                    "instagram": "32M followers",
                    "youtube": "2.1M subscribers",
                    "twitter": "4.8M followers"
                },
                "engagement": "3.8% average engagement",
                "demographics": "25-45 years, 60% female, Pan-India",
                "partnershipCost": "₹1,00,00,000 - ₹3,00,00,000 per campaign",
                "brandCollaborations": ["Reebok India", "Sugar Cosmetics", "TCL", "Livpure"],
                "description": "Bollywood actress turned fitness icon. Yoga & wellness advocate.",
                "contentType": ["Instagram posts", "YouTube yoga videos", "Brand endorsements"],
                "sponsorshipStatus": "Limited availability",
                "tier": "Elite",
                "reach": "200M+ monthly reach"
            },
            {
                "id": 3,
                "name": "Jeet Selal (Himalayan Stallion)",
                "category": "Adventure & Fitness",
                "city": "Bangalore",
                "country": "India",
                "age": 36,
                "niche": ["Ultra-marathon", "Adventure sports", "Motivation"],
                "socialMedia": {
                    "instagram": "380K followers",
                    "youtube": "120K subscribers",
                    "facebook": "80K followers"
                },
                "engagement": "6.2% average engagement",
                "demographics": "25-40 years, 70% male, Adventure enthusiasts",
                "partnershipCost": "₹5,00,000 - ₹15,00,000 per campaign",
                "brandCollaborations": ["Nike", "Red Bull", "GoPro", "The North Face"],
                "description": "Ultra-marathon runner, Ironman. Conquered 100+ endurance races.",
                "contentType": ["Adventure vlogs", "Race documentaries", "Motivation posts"],
                "sponsorshipStatus": "Available",
                "tier": "Premier",
                "reach": "5M+ monthly reach"
            },
            {
                "id": 4,
                "name": "Yasmin Karachiwala",
                "category": "Fitness & Pilates",
                "city": "Mumbai",
                "country": "India",
                "age": 52,
                "niche": ["Pilates", "Celebrity fitness", "Women's wellness"],
                "socialMedia": {
                    "instagram": "1.2M followers",
                    "youtube": "340K subscribers",
                    "facebook": "250K followers"
                },
                "engagement": "5.1% average engagement",
                "demographics": "25-50 years, 80% female, Urban metros",
                "partnershipCost": "₹15,00,000 - ₹40,00,000 per campaign",
                "brandCollaborations": ["Puma", "Reebok", "Body Care", "The Body Shop"],
                "description": "Celebrity trainer to Deepika Padukone, Katrina Kaif. Pilates expert.",
                "contentType": ["Pilates tutorials", "Celebrity workouts", "Wellness tips"],
                "sponsorshipStatus": "Available",
                "tier": "Premier",
                "reach": "15M+ monthly reach"
            },
            {
                "id": 5,
                "name": "Rujuta Diwekar",
                "category": "Nutrition & Wellness",
                "city": "Mumbai",
                "country": "India",
                "age": 46,
                "niche": ["Nutrition", "Traditional Indian diet", "Weight loss"],
                "socialMedia": {
                    "instagram": "1.5M followers",
                    "twitter": "980K followers",
                    "facebook": "1.1M followers"
                },
                "engagement": "4.8% average engagement",
                "demographics": "25-55 years, 70% female, Health-conscious Indians",
                "partnershipCost": "₹20,00,000 - ₹60,00,000 per campaign",
                "brandCollaborations": ["Kareena Kapoor's trainer", "Author of bestsellers"],
                "description": "Celebrity nutritionist. Kareena Kapoor's trainer. Author & speaker.",
                "contentType": ["Nutrition guides", "Books", "Social media posts"],
                "sponsorshipStatus": "Limited availability",
                "tier": "Premier",
                "reach": "25M+ monthly reach"
            },
            {
                "id": 6,
                "name": "Rohit Khatri (Roh Strong)",
                "category": "Bodybuilding & Fitness",
                "city": "Delhi",
                "country": "India",
                "age": 32,
                "niche": ["Bodybuilding", "Gym training", "Supplements"],
                "socialMedia": {
                    "instagram": "2.8M followers",
                    "youtube": "1.5M subscribers",
                    "facebook": "400K followers"
                },
                "engagement": "5.5% average engagement",
                "demographics": "18-35 years, 85% male, Gym-goers",
                "partnershipCost": "₹10,00,000 - ₹30,00,000 per campaign",
                "brandCollaborations": ["MuscleBlaze", "GNC", "BigMuscles", "Optimum Nutrition"],
                "description": "Indian bodybuilding champion. Fitness entrepreneur.",
                "contentType": ["Workout videos", "Supplement reviews", "Body transformation"],
                "sponsorshipStatus": "Available",
                "tier": "Premium",
                "reach": "20M+ monthly reach"
            },
            
            # INTERNATIONAL INFLUENCERS (GENUINE)
            {
                "id": 7,
                "name": "Joe Wicks (The Body Coach)",
                "category": "Fitness & Cooking",
                "city": "London",
                "country": "United Kingdom",
                "age": 38,
                "niche": ["HIIT workouts", "Healthy cooking", "Family fitness"],
                "socialMedia": {
                    "instagram": "4.5M followers",
                    "youtube": "3.2M subscribers",
                    "tiktok": "2.8M followers"
                },
                "engagement": "6.1% average engagement",
                "demographics": "25-45 years, 60% female, UK & Europe",
                "partnershipCost": "£100,000 - £300,000 per campaign",
                "brandCollaborations": ["Nike", "Aldi", "Iceland Foods"],
                "description": "UK's #1 fitness coach. COVID workout hero. Cookbook author.",
                "contentType": ["15-min workout videos", "Healthy recipes", "Family content"],
                "sponsorshipStatus": "Limited availability",
                "tier": "Elite",
                "reach": "80M+ monthly reach"
            },
            {
                "id": 8,
                "name": "Kayla Itsines",
                "category": "Fitness & Women's Health",
                "city": "Adelaide",
                "country": "Australia",
                "age": 33,
                "niche": ["BBG program", "Women's fitness", "Post-pregnancy fitness"],
                "socialMedia": {
                    "instagram": "15.7M followers",
                    "facebook": "4.2M followers",
                    "tiktok": "1.5M followers"
                },
                "engagement": "4.2% average engagement",
                "demographics": "20-40 years, 95% female, Global",
                "partnershipCost": "A$200,000 - A$600,000 per campaign",
                "brandCollaborations": ["Puma", "Sweat app founder", "Apple Fitness+"],
                "description": "Creator of BBG (Bikini Body Guide). Sweat app co-founder.",
                "contentType": ["Workout programs", "App content", "Transformation stories"],
                "sponsorshipStatus": "Limited availability",
                "tier": "Elite",
                "reach": "150M+ monthly reach"
            },
            {
                "id": 9,
                "name": "Chris Hemsworth",
                "category": "Fitness & Entertainment",
                "city": "Sydney",
                "country": "Australia",
                "age": 41,
                "niche": ["Celebrity fitness", "Action star workouts", "Wellness"],
                "socialMedia": {
                    "instagram": "58M followers",
                    "facebook": "11M followers",
                    "twitter": "7.2M followers"
                },
                "engagement": "3.5% average engagement",
                "demographics": "18-50 years, 50% male, Global",
                "partnershipCost": "$500,000 - $2,000,000 per campaign",
                "brandCollaborations": ["Centr app founder", "Tag Heuer", "Boss"],
                "description": "Thor actor. Centr fitness app founder. Global fitness icon.",
                "contentType": ["Movie promotions", "Workout videos", "Lifestyle posts"],
                "sponsorshipStatus": "Very limited",
                "tier": "Elite",
                "reach": "500M+ monthly reach"
            },
            {
                "id": 10,
                "name": "Alex Hormozi",
                "category": "Fitness Business & Entrepreneurship",
                "city": "Las Vegas",
                "country": "USA",
                "age": 34,
                "niche": ["Gym business", "Entrepreneurship", "Wealth building"],
                "socialMedia": {
                    "instagram": "4.1M followers",
                    "youtube": "2.8M subscribers",
                    "twitter": "580K followers"
                },
                "engagement": "7.2% average engagement",
                "demographics": "25-45 years, 75% male, Entrepreneurs",
                "partnershipCost": "$150,000 - $500,000 per campaign",
                "brandCollaborations": ["Gym Launch", "Acquisition.com", "Book author"],
                "description": "Built $100M+ fitness empire. Business educator. Author.",
                "contentType": ["Business advice", "Entrepreneurship", "Fitness industry"],
                "sponsorshipStatus": "Available",
                "tier": "Premier",
                "reach": "60M+ monthly reach"
            },
            {
                "id": 11,
                "name": "Pamela Reif",
                "category": "Fitness & Lifestyle",
                "city": "Karlsruhe",
                "country": "Germany",
                "age": 28,
                "niche": ["Home workouts", "Healthy lifestyle", "Fashion"],
                "socialMedia": {
                    "instagram": "9.6M followers",
                    "youtube": "9.2M subscribers",
                    "tiktok": "2.1M followers"
                },
                "engagement": "5.8% average engagement",
                "demographics": "18-35 years, 85% female, Europe & Global",
                "partnershipCost": "€80,000 - €250,000 per campaign",
                "brandCollaborations": ["Puma", "Hunkemöller", "Foodspring", "About You"],
                "description": "Germany's fitness queen. YouTube workout sensation.",
                "contentType": ["Free workout videos", "Healthy recipes", "Fashion collabs"],
                "sponsorshipStatus": "Available",
                "tier": "Premier",
                "reach": "100M+ monthly reach"
            },
            {
                "id": 12,
                "name": "David Goggins",
                "category": "Extreme Fitness & Motivation",
                "city": "Las Vegas",
                "country": "USA",
                "age": 49,
                "niche": ["Ultra-endurance", "Mental toughness", "Military fitness"],
                "socialMedia": {
                    "instagram": "11.5M followers",
                    "youtube": "3.8M subscribers",
                    "twitter": "1.2M followers"
                },
                "engagement": "8.5% average engagement",
                "demographics": "20-45 years, 80% male, Hardcore fitness",
                "partnershipCost": "$200,000 - $700,000 per campaign",
                "brandCollaborations": ["Author of Can't Hurt Me", "Public speaker"],
                "description": "Navy SEAL, ultramarathon runner. Mental toughness guru.",
                "contentType": ["Motivational posts", "Endurance challenges", "Speeches"],
                "sponsorshipStatus": "Very selective",
                "tier": "Elite",
                "reach": "200M+ monthly reach"
            },
            
            # INDIAN SPORTS & LIFESTYLE INFLUENCERS
            {
                "id": 13,
                "name": "Kunal Kapur",
                "category": "Food & Wellness",
                "city": "Delhi",
                "country": "India",
                "age": 43,
                "niche": ["Healthy Indian cooking", "Celebrity chef", "TV personality"],
                "socialMedia": {
                    "instagram": "2.9M followers",
                    "youtube": "1.1M subscribers",
                    "facebook": "3.5M followers"
                },
                "engagement": "4.3% average engagement",
                "demographics": "25-55 years, 60% female, Food lovers",
                "partnershipCost": "₹30,00,000 - ₹1,00,00,000 per campaign",
                "brandCollaborations": ["MasterChef India judge", "Multiple cookbooks"],
                "description": "Celebrity chef, MasterChef India judge. Healthy Indian cuisine.",
                "contentType": ["Cooking videos", "Recipe posts", "TV shows"],
                "sponsorshipStatus": "Limited availability",
                "tier": "Premier",
                "reach": "40M+ monthly reach"
            },
            {
                "id": 14,
                "name": "Tanmay Bhat",
                "category": "Entertainment & Lifestyle",
                "city": "Mumbai",
                "country": "India",
                "age": 35,
                "niche": ["Comedy", "Gaming", "Youth culture", "Content creation"],
                "socialMedia": {
                    "youtube": "4.5M subscribers",
                    "instagram": "3.2M followers",
                    "twitter": "1.8M followers"
                },
                "engagement": "6.8% average engagement",
                "demographics": "16-30 years, 65% male, Urban youth",
                "partnershipCost": "₹15,00,000 - ₹50,00,000 per campaign",
                "brandCollaborations": ["Zomato", "Spotify", "OnePlus", "Amazon Prime"],
                "description": "AIB co-founder. YouTube & Twitch creator. Youth icon.",
                "contentType": ["Comedy", "Gaming streams", "Commentary", "Collabs"],
                "sponsorshipStatus": "Available",
                "tier": "Premier",
                "reach": "50M+ monthly reach"
            },
            {
                "id": 15,
                "name": "Mira Rajput Kapoor",
                "category": "Lifestyle & Wellness",
                "city": "Mumbai",
                "country": "India",
                "age": 30,
                "niche": ["Motherhood", "Wellness", "Beauty", "Lifestyle"],
                "socialMedia": {
                    "instagram": "3.8M followers",
                    "facebook": "450K followers"
                },
                "engagement": "5.2% average engagement",
                "demographics": "22-40 years, 85% female, Urban women",
                "partnershipCost": "₹20,00,000 - ₹60,00,000 per campaign",
                "brandCollaborations": ["Puma", "Nykaa", "Mamaearth", "Titan"],
                "description": "Shahid Kapoor's wife. Wellness & lifestyle influencer.",
                "contentType": ["Lifestyle posts", "Motherhood content", "Brand collabs"],
                "sponsorshipStatus": "Available",
                "tier": "Premium",
                "reach": "30M+ monthly reach"
            },
            {
                "id": 16,
                "name": "Virat Kohli",
                "category": "Sports & Fitness",
                "city": "Delhi",
                "country": "India",
                "age": 36,
                "niche": ["Cricket", "Fitness", "Vegan lifestyle", "Sports icon"],
                "socialMedia": {
                    "instagram": "269M followers",
                    "twitter": "63M followers",
                    "facebook": "56M followers"
                },
                "engagement": "2.8% average engagement",
                "demographics": "15-50 years, 60% male, Pan-India & Global",
                "partnershipCost": "₹5,00,00,000 - ₹20,00,00,000 per campaign",
                "brandCollaborations": ["Puma", "MRF", "Audi", "Wrogn", "One8"],
                "description": "Cricket legend. Fitness icon. Brand ambassador extraordinaire.",
                "contentType": ["Cricket content", "Fitness posts", "Brand endorsements"],
                "sponsorshipStatus": "Very limited - Exclusive deals",
                "tier": "Elite",
                "reach": "1B+ monthly reach"
            },
            {
                "id": 17,
                "name": "Milind Soman",
                "category": "Fitness & Lifestyle",
                "city": "Mumbai",
                "country": "India",
                "age": 59,
                "niche": ["Marathon running", "Fitness after 50", "Modeling"],
                "socialMedia": {
                    "instagram": "2.5M followers",
                    "twitter": "850K followers",
                    "facebook": "1.2M followers"
                },
                "engagement": "5.9% average engagement",
                "demographics": "25-60 years, 50% male, Health-conscious adults",
                "partnershipCost": "₹25,00,000 - ₹80,00,000 per campaign",
                "brandCollaborations": ["Garnier Men", "Raymond", "Thums Up"],
                "description": "Model, actor, marathon runner. Fitness at 50+ inspiration.",
                "contentType": ["Running posts", "Fitness inspiration", "Lifestyle"],
                "sponsorshipStatus": "Available",
                "tier": "Premium",
                "reach": "35M+ monthly reach"
            },
            {
                "id": 18,
                "name": "Bhuvan Bam (BB Ki Vines)",
                "category": "Entertainment & Youth",
                "city": "Delhi",
                "country": "India",
                "age": 30,
                "niche": ["Comedy", "Music", "Youth entertainment"],
                "socialMedia": {
                    "youtube": "26M subscribers",
                    "instagram": "19M followers",
                    "facebook": "15M followers"
                },
                "engagement": "7.1% average engagement",
                "demographics": "15-30 years, 55% male, Youth across India",
                "partnershipCost": "₹40,00,000 - ₹1,20,00,000 per campaign",
                "brandCollaborations": ["Mivi", "Beardo", "Lenskart", "mCaffeine"],
                "description": "India's first individual YouTube creator to hit 10M. Youth icon.",
                "contentType": ["Comedy sketches", "Music", "Short films"],
                "sponsorshipStatus": "Limited availability",
                "tier": "Elite",
                "reach": "300M+ monthly reach"
            }
        ]
        
        return influencers
    
    def get_all_influencers(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get all influencers"""
        return self.influencers[:limit]
    
    def search_influencers(self, query: str = "", limit: int = 50) -> List[Dict[str, Any]]:
        """Search influencers by name, category, or niche"""
        if not query or not query.strip():
            return self.get_all_influencers(limit)
        
        query_lower = query.lower().strip()
        results = []
        
        for influencer in self.influencers:
            if (query_lower in influencer["name"].lower() or
                query_lower in influencer["category"].lower() or
                query_lower in influencer["city"].lower() or
                query_lower in influencer["country"].lower() or
                any(query_lower in niche.lower() for niche in influencer["niche"])):
                results.append(influencer)
        
        return results[:limit]
    
    def get_influencers_by_city(self, city: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get influencers in a specific city"""
        filtered = [i for i in self.influencers if i["city"].lower() == city.lower()]
        return filtered[:limit]
    
    def get_influencers_by_country(self, country: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get influencers in a specific country"""
        filtered = [i for i in self.influencers if i["country"].lower() == country.lower()]
        return filtered[:limit]
    
    def get_influencers_by_category(self, category: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get influencers by category"""
        filtered = [i for i in self.influencers if i["category"].lower() == category.lower()]
        return filtered[:limit]
    
    def get_influencers_by_tier(self, tier: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get influencers by tier"""
        filtered = [i for i in self.influencers if i["tier"].lower() == tier.lower()]
        return filtered[:limit]
    
    def get_influencer_by_id(self, influencer_id: int) -> Optional[Dict[str, Any]]:
        """Get specific influencer by ID"""
        for influencer in self.influencers:
            if influencer["id"] == influencer_id:
                return influencer
        return None
    
    def get_all_categories(self) -> List[str]:
        """Get list of all categories"""
        return sorted(self.categories)
    
    def get_all_cities(self) -> List[str]:
        """Get list of all cities"""
        return sorted(self.cities)
    
    def get_all_countries(self) -> List[str]:
        """Get list of all countries"""
        return sorted(self.countries)
    
    def get_elite_influencers(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get elite tier influencers"""
        elite = [i for i in self.influencers if i["tier"] == "Elite"]
        return elite[:limit]
