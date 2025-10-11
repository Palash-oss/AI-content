from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, time
from enum import Enum
import json
import asyncio
from services.gemini_service import gemini_service
import calendar

class Platform(Enum):
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"
    TWITTER = "twitter"
    LINKEDIN = "linkedin"
    YOUTUBE = "youtube"
    TIKTOK = "tiktok"
    PINTEREST = "pinterest"

class ContentType(Enum):
    IMAGE = "image"
    VIDEO = "video"
    CAROUSEL = "carousel"
    STORY = "story"
    REEL = "reel"
    BLOG_POST = "blog_post"
    POLL = "poll"
    LIVE_VIDEO = "live_video"

class AudienceType(Enum):
    B2B = "b2b"
    B2C = "b2c"
    MIXED = "mixed"

@dataclass
class AudienceInsight:
    age_groups: Dict[str, float]  # {"18-24": 0.25, "25-34": 0.35, ...}
    gender_distribution: Dict[str, float]  # {"male": 0.45, "female": 0.55}
    locations: Dict[str, float]  # {"US": 0.60, "UK": 0.20, ...}
    interests: List[str]
    active_hours: Dict[str, List[int]]  # {"monday": [9, 10, 11, 18, 19, 20], ...}
    time_zones: Dict[str, float]  # {"UTC-5": 0.40, "UTC-8": 0.25, ...}
    device_usage: Dict[str, float]  # {"mobile": 0.70, "desktop": 0.30}
    engagement_patterns: Dict[str, float]  # {"morning": 0.35, "afternoon": 0.25, ...}

@dataclass
class PlatformBestPractices:
    platform: Platform
    optimal_times: List[Dict[str, Any]]  # [{"day": "monday", "time": "09:00", "engagement_score": 85}]
    post_frequency: Dict[str, int]  # {"daily": 2, "weekly": 14, "monthly": 60}
    content_mix: Dict[ContentType, float]  # {ContentType.IMAGE: 0.40, ContentType.VIDEO: 0.30, ...}
    hashtag_recommendations: Dict[str, int]  # {"recommended": 10, "max": 30}
    character_limits: Dict[str, int]  # {"caption": 2200, "title": 100}
    engagement_windows: List[int]  # Hours when engagement is highest

@dataclass
class ScheduleRecommendation:
    datetime: datetime
    platform: Platform
    content_type: ContentType
    priority_score: float  # 0-100
    expected_reach: int
    expected_engagement_rate: float
    reasoning: str
    optimal_hashtags: List[str]
    caption_suggestions: List[str]

@dataclass
class PostingSchedule:
    schedule_id: str
    brand_name: str
    date_range: Tuple[datetime, datetime]
    platforms: List[Platform]
    recommendations: List[ScheduleRecommendation]
    content_calendar: Dict[str, List[ScheduleRecommendation]]  # {"2024-01-15": [rec1, rec2, ...]}
    analytics_predictions: Dict[str, Any]
    created_at: datetime

class ScheduleService:
    def __init__(self):
        self.platform_best_practices = self._load_platform_best_practices()
        
    def _load_platform_best_practices(self) -> Dict[Platform, PlatformBestPractices]:
        """Load platform-specific best practices and optimal posting times"""
        return {
            Platform.INSTAGRAM: PlatformBestPractices(
                platform=Platform.INSTAGRAM,
                optimal_times=[
                    {"day": "monday", "time": "06:00", "engagement_score": 75},
                    {"day": "monday", "time": "12:00", "engagement_score": 85},
                    {"day": "tuesday", "time": "05:00", "engagement_score": 80},
                    {"day": "tuesday", "time": "12:00", "engagement_score": 90},
                    {"day": "wednesday", "time": "05:00", "engagement_score": 78},
                    {"day": "wednesday", "time": "11:00", "engagement_score": 88},
                    {"day": "thursday", "time": "05:00", "engagement_score": 82},
                    {"day": "thursday", "time": "11:00", "engagement_score": 87},
                    {"day": "friday", "time": "05:00", "engagement_score": 85},
                    {"day": "friday", "time": "13:00", "engagement_score": 92},
                    {"day": "saturday", "time": "10:00", "engagement_score": 70},
                    {"day": "sunday", "time": "10:00", "engagement_score": 68}
                ],
                post_frequency={"daily": 1, "weekly": 7, "monthly": 30},
                content_mix={
                    ContentType.IMAGE: 0.35,
                    ContentType.VIDEO: 0.25,
                    ContentType.CAROUSEL: 0.20,
                    ContentType.STORY: 0.15,
                    ContentType.REEL: 0.05
                },
                hashtag_recommendations={"recommended": 20, "max": 30},
                character_limits={"caption": 2200, "title": 100},
                engagement_windows=[5, 6, 11, 12, 13, 18, 19, 20]
            ),
            
            Platform.FACEBOOK: PlatformBestPractices(
                platform=Platform.FACEBOOK,
                optimal_times=[
                    {"day": "tuesday", "time": "09:00", "engagement_score": 85},
                    {"day": "tuesday", "time": "13:00", "engagement_score": 88},
                    {"day": "wednesday", "time": "09:00", "engagement_score": 87},
                    {"day": "wednesday", "time": "13:00", "engagement_score": 90},
                    {"day": "thursday", "time": "09:00", "engagement_score": 82},
                    {"day": "thursday", "time": "13:00", "engagement_score": 85},
                    {"day": "friday", "time": "13:00", "engagement_score": 78},
                    {"day": "saturday", "time": "15:00", "engagement_score": 65},
                    {"day": "sunday", "time": "15:00", "engagement_score": 62}
                ],
                post_frequency={"daily": 1, "weekly": 5, "monthly": 22},
                content_mix={
                    ContentType.IMAGE: 0.30,
                    ContentType.VIDEO: 0.35,
                    ContentType.CAROUSEL: 0.15,
                    ContentType.BLOG_POST: 0.20
                },
                hashtag_recommendations={"recommended": 3, "max": 5},
                character_limits={"caption": 63206, "title": 255},
                engagement_windows=[9, 10, 13, 14, 15, 20, 21]
            ),
            
            Platform.TWITTER: PlatformBestPractices(
                platform=Platform.TWITTER,
                optimal_times=[
                    {"day": "monday", "time": "08:00", "engagement_score": 80},
                    {"day": "monday", "time": "12:00", "engagement_score": 85},
                    {"day": "tuesday", "time": "08:00", "engagement_score": 88},
                    {"day": "tuesday", "time": "12:00", "engagement_score": 92},
                    {"day": "wednesday", "time": "08:00", "engagement_score": 85},
                    {"day": "wednesday", "time": "12:00", "engagement_score": 90},
                    {"day": "thursday", "time": "09:00", "engagement_score": 82},
                    {"day": "friday", "time": "09:00", "engagement_score": 75},
                    {"day": "saturday", "time": "12:00", "engagement_score": 60},
                    {"day": "sunday", "time": "12:00", "engagement_score": 58}
                ],
                post_frequency={"daily": 3, "weekly": 21, "monthly": 90},
                content_mix={
                    ContentType.IMAGE: 0.45,
                    ContentType.VIDEO: 0.30,
                    ContentType.POLL: 0.15,
                    ContentType.BLOG_POST: 0.10
                },
                hashtag_recommendations={"recommended": 2, "max": 2},
                character_limits={"caption": 280, "title": 280},
                engagement_windows=[8, 9, 12, 13, 17, 18, 19]
            ),
            
            Platform.LINKEDIN: PlatformBestPractices(
                platform=Platform.LINKEDIN,
                optimal_times=[
                    {"day": "tuesday", "time": "10:00", "engagement_score": 88},
                    {"day": "tuesday", "time": "12:00", "engagement_score": 85},
                    {"day": "wednesday", "time": "10:00", "engagement_score": 92},
                    {"day": "wednesday", "time": "12:00", "engagement_score": 90},
                    {"day": "thursday", "time": "09:00", "engagement_score": 87},
                    {"day": "thursday", "time": "10:00", "engagement_score": 95},
                    {"day": "friday", "time": "09:00", "engagement_score": 78},
                    {"day": "saturday", "time": "10:00", "engagement_score": 45},
                    {"day": "sunday", "time": "10:00", "engagement_score": 40}
                ],
                post_frequency={"daily": 1, "weekly": 5, "monthly": 20},
                content_mix={
                    ContentType.BLOG_POST: 0.40,
                    ContentType.IMAGE: 0.25,
                    ContentType.VIDEO: 0.20,
                    ContentType.CAROUSEL: 0.15
                },
                hashtag_recommendations={"recommended": 5, "max": 10},
                character_limits={"caption": 3000, "title": 150},
                engagement_windows=[9, 10, 11, 12, 17, 18]
            ),
            
            Platform.YOUTUBE: PlatformBestPractices(
                platform=Platform.YOUTUBE,
                optimal_times=[
                    {"day": "tuesday", "time": "14:00", "engagement_score": 85},
                    {"day": "wednesday", "time": "14:00", "engagement_score": 90},
                    {"day": "thursday", "time": "14:00", "engagement_score": 88},
                    {"day": "friday", "time": "14:00", "engagement_score": 85},
                    {"day": "saturday", "time": "12:00", "engagement_score": 92},
                    {"day": "sunday", "time": "12:00", "engagement_score": 95}
                ],
                post_frequency={"daily": 0.2, "weekly": 2, "monthly": 8},
                content_mix={
                    ContentType.VIDEO: 1.0
                },
                hashtag_recommendations={"recommended": 10, "max": 15},
                character_limits={"caption": 5000, "title": 100},
                engagement_windows=[12, 13, 14, 15, 19, 20, 21]
            ),
            
            Platform.TIKTOK: PlatformBestPractices(
                platform=Platform.TIKTOK,
                optimal_times=[
                    {"day": "monday", "time": "06:00", "engagement_score": 82},
                    {"day": "tuesday", "time": "09:00", "engagement_score": 88},
                    {"day": "wednesday", "time": "07:00", "engagement_score": 85},
                    {"day": "thursday", "time": "09:00", "engagement_score": 90},
                    {"day": "friday", "time": "05:00", "engagement_score": 92},
                    {"day": "saturday", "time": "11:00", "engagement_score": 85},
                    {"day": "sunday", "time": "07:00", "engagement_score": 80}
                ],
                post_frequency={"daily": 2, "weekly": 14, "monthly": 60},
                content_mix={
                    ContentType.VIDEO: 1.0
                },
                hashtag_recommendations={"recommended": 5, "max": 10},
                character_limits={"caption": 150, "title": 150},
                engagement_windows=[5, 6, 7, 9, 11, 19, 20, 21]
            )
        }
    
    async def generate_posting_schedule(
        self,
        brand_name: str,
        platforms: List[Platform],
        audience_insights: Optional[AudienceInsight] = None,
        content_types: List[ContentType] = None,
        start_date: datetime = None,
        duration_days: int = 30,
        audience_type: AudienceType = AudienceType.B2C,
        industry: str = "general",
        goals: List[str] = None
    ) -> PostingSchedule:
        """Generate comprehensive posting schedule with AI recommendations"""
        
        if start_date is None:
            start_date = datetime.utcnow()
        
        end_date = start_date + timedelta(days=duration_days)
        
        # Generate AI-enhanced schedule recommendations
        recommendations = await self._generate_schedule_recommendations(
            platforms, audience_insights, content_types, start_date, 
            duration_days, audience_type, industry, goals
        )
        
        # Organize recommendations into calendar format
        content_calendar = self._create_content_calendar(recommendations)
        
        # Generate analytics predictions
        analytics_predictions = await self._generate_analytics_predictions(
            recommendations, audience_insights, brand_name
        )
        
        schedule_id = f"schedule_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
        
        return PostingSchedule(
            schedule_id=schedule_id,
            brand_name=brand_name,
            date_range=(start_date, end_date),
            platforms=platforms,
            recommendations=recommendations,
            content_calendar=content_calendar,
            analytics_predictions=analytics_predictions,
            created_at=datetime.utcnow()
        )
    
    async def _generate_schedule_recommendations(
        self,
        platforms: List[Platform],
        audience_insights: Optional[AudienceInsight],
        content_types: List[ContentType],
        start_date: datetime,
        duration_days: int,
        audience_type: AudienceType,
        industry: str,
        goals: List[str]
    ) -> List[ScheduleRecommendation]:
        """Generate schedule recommendations using AI and best practices"""
        
        recommendations = []
        
        for platform in platforms:
            platform_recommendations = await self._generate_platform_schedule(
                platform, audience_insights, content_types, start_date,
                duration_days, audience_type, industry, goals
            )
            recommendations.extend(platform_recommendations)
        
        # Sort by priority score and datetime
        recommendations.sort(key=lambda x: (x.datetime, -x.priority_score))
        
        return recommendations
    
    async def _generate_platform_schedule(
        self,
        platform: Platform,
        audience_insights: Optional[AudienceInsight],
        content_types: List[ContentType],
        start_date: datetime,
        duration_days: int,
        audience_type: AudienceType,
        industry: str,
        goals: List[str]
    ) -> List[ScheduleRecommendation]:
        """Generate schedule for a specific platform"""
        
        platform_practices = self.platform_best_practices.get(platform)
        if not platform_practices:
            return []
        
        recommendations = []
        current_date = start_date
        
        # Calculate posts per day based on platform best practices
        posts_per_day = platform_practices.post_frequency["daily"]
        
        for day in range(duration_days):
            current_date = start_date + timedelta(days=day)
            day_name = current_date.strftime('%A').lower()
            
            # Get optimal times for this day
            day_optimal_times = [
                time_slot for time_slot in platform_practices.optimal_times
                if time_slot["day"] == day_name
            ]
            
            # Skip weekends for B2B content on professional platforms
            if (audience_type == AudienceType.B2B and 
                platform in [Platform.LINKEDIN] and 
                day_name in ['saturday', 'sunday']):
                continue
            
            # Generate recommendations for this day
            daily_recs = await self._generate_daily_recommendations(
                platform, platform_practices, current_date, day_optimal_times,
                audience_insights, content_types, posts_per_day, industry
            )
            
            recommendations.extend(daily_recs)
        
        return recommendations
    
    async def _generate_daily_recommendations(
        self,
        platform: Platform,
        practices: PlatformBestPractices,
        date: datetime,
        optimal_times: List[Dict[str, Any]],
        audience_insights: Optional[AudienceInsight],
        content_types: List[ContentType],
        posts_per_day: float,
        industry: str
    ) -> List[ScheduleRecommendation]:
        """Generate recommendations for a specific day"""
        
        recommendations = []
        
        # Determine number of posts for this day
        num_posts = max(1, int(posts_per_day))
        if posts_per_day < 1 and date.weekday() % int(1/posts_per_day) != 0:
            return []  # Skip this day for low-frequency posting
        
        # Select best times for posting
        selected_times = sorted(optimal_times, key=lambda x: x["engagement_score"], reverse=True)[:num_posts]
        
        for i, time_slot in enumerate(selected_times):
            # Parse time
            hour, minute = map(int, time_slot["time"].split(":"))
            post_datetime = date.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            # Skip past times
            if post_datetime <= datetime.utcnow():
                continue
            
            # Select content type based on platform mix and variety
            content_type = self._select_content_type(practices, i, content_types)
            
            # Calculate priority score
            priority_score = self._calculate_priority_score(
                time_slot, audience_insights, content_type, platform
            )
            
            # Generate AI-powered recommendations
            ai_recommendations = await self._get_ai_recommendations(
                platform, content_type, post_datetime, industry
            )
            
            recommendation = ScheduleRecommendation(
                datetime=post_datetime,
                platform=platform,
                content_type=content_type,
                priority_score=priority_score,
                expected_reach=ai_recommendations.get("expected_reach", 1000),
                expected_engagement_rate=ai_recommendations.get("engagement_rate", 2.5),
                reasoning=ai_recommendations.get("reasoning", f"Optimal {platform.value} posting time"),
                optimal_hashtags=ai_recommendations.get("hashtags", []),
                caption_suggestions=ai_recommendations.get("captions", [])
            )
            
            recommendations.append(recommendation)
        
        return recommendations
    
    def _select_content_type(
        self,
        practices: PlatformBestPractices,
        post_index: int,
        allowed_types: List[ContentType] = None
    ) -> ContentType:
        """Select appropriate content type based on platform best practices"""
        
        # Filter content mix by allowed types
        if allowed_types:
            filtered_mix = {ct: weight for ct, weight in practices.content_mix.items() 
                          if ct in allowed_types}
        else:
            filtered_mix = practices.content_mix
        
        if not filtered_mix:
            return ContentType.IMAGE  # Fallback
        
        # Use weighted selection with variety
        import random
        
        # Add variety by reducing probability of recently used types
        adjusted_weights = list(filtered_mix.values())
        content_types = list(filtered_mix.keys())
        
        # Simple variety algorithm - could be enhanced
        if post_index > 0:
            # Slightly favor different content types
            for i in range(len(adjusted_weights)):
                adjusted_weights[i] *= (1 + random.uniform(-0.1, 0.1))
        
        selected_type = random.choices(content_types, weights=adjusted_weights)[0]
        return selected_type
    
    def _calculate_priority_score(
        self,
        time_slot: Dict[str, Any],
        audience_insights: Optional[AudienceInsight],
        content_type: ContentType,
        platform: Platform
    ) -> float:
        """Calculate priority score for a posting time"""
        
        base_score = time_slot["engagement_score"]
        
        # Adjust based on audience insights
        if audience_insights:
            day_name = time_slot["day"]
            hour = int(time_slot["time"].split(":")[0])
            
            # Check if time aligns with audience active hours
            if day_name in audience_insights.active_hours:
                if hour in audience_insights.active_hours[day_name]:
                    base_score += 10
            
            # Adjust for engagement patterns
            time_period = self._get_time_period(hour)
            if time_period in audience_insights.engagement_patterns:
                pattern_score = audience_insights.engagement_patterns[time_period]
                base_score += (pattern_score * 20)
        
        # Content type bonus
        if content_type == ContentType.VIDEO:
            base_score += 5  # Video typically gets higher engagement
        elif content_type == ContentType.CAROUSEL:
            base_score += 3
        
        # Platform-specific adjustments
        if platform == Platform.TIKTOK and content_type == ContentType.VIDEO:
            base_score += 10
        elif platform == Platform.LINKEDIN and content_type == ContentType.BLOG_POST:
            base_score += 8
        
        return min(base_score, 100.0)
    
    def _get_time_period(self, hour: int) -> str:
        """Convert hour to time period"""
        if 5 <= hour < 12:
            return "morning"
        elif 12 <= hour < 17:
            return "afternoon"
        elif 17 <= hour < 21:
            return "evening"
        else:
            return "night"
    
    async def _get_ai_recommendations(
        self,
        platform: Platform,
        content_type: ContentType,
        post_datetime: datetime,
        industry: str
    ) -> Dict[str, Any]:
        """Get AI-powered recommendations for posting"""
        
        prompt = f"""
        Generate posting recommendations for {platform.value} on {post_datetime.strftime('%A, %B %d at %I:%M %p')}.
        
        Content Type: {content_type.value}
        Industry: {industry}
        Day of Week: {post_datetime.strftime('%A')}
        Time: {post_datetime.strftime('%I:%M %p')}
        
        Provide recommendations in JSON format with:
        1. expected_reach: estimated reach (number)
        2. engagement_rate: expected engagement rate (percentage as decimal)
        3. reasoning: why this is a good time to post (1-2 sentences)
        4. hashtags: 5-10 relevant hashtags (array)
        5. captions: 3 caption suggestions (array)
        
        Consider platform-specific best practices and current trends.
        """
        
        try:
            response = await gemini_service.generate_content(prompt, max_tokens=600)
            content = response.get('content', '{}')
            
            # Try to parse JSON
            try:
                ai_data = json.loads(content)
                return ai_data
            except json.JSONDecodeError:
                # Fallback to parsing key-value pairs
                return self._parse_ai_recommendations(content, platform, content_type)
        
        except Exception as e:
            print(f"Error getting AI recommendations: {str(e)}")
            return self._get_fallback_recommendations(platform, content_type)
    
    def _parse_ai_recommendations(self, content: str, platform: Platform, content_type: ContentType) -> Dict[str, Any]:
        """Parse AI recommendations when JSON parsing fails"""
        import re
        
        recommendations = {}
        
        # Extract expected reach
        reach_match = re.search(r'expected_reach["\s:]*(\d+)', content, re.IGNORECASE)
        recommendations['expected_reach'] = int(reach_match.group(1)) if reach_match else 1000
        
        # Extract engagement rate
        engagement_match = re.search(r'engagement_rate["\s:]*([0-9.]+)', content, re.IGNORECASE)
        recommendations['engagement_rate'] = float(engagement_match.group(1)) if engagement_match else 2.5
        
        # Extract reasoning
        reasoning_match = re.search(r'reasoning["\s:]*["\']([^"\']+)["\']', content, re.IGNORECASE)
        recommendations['reasoning'] = reasoning_match.group(1) if reasoning_match else f"Good time for {platform.value} {content_type.value}"
        
        # Extract hashtags
        hashtags = re.findall(r'#\w+', content)
        recommendations['hashtags'] = hashtags[:8] if hashtags else [f"#{platform.value}", "#content", "#marketing"]
        
        # Extract captions (simplified)
        recommendations['captions'] = [
            f"Great {content_type.value} content for your feed!",
            f"Don't miss this amazing {content_type.value}!",
            f"New {content_type.value} alert! What do you think?"
        ]
        
        return recommendations
    
    def _get_fallback_recommendations(self, platform: Platform, content_type: ContentType) -> Dict[str, Any]:
        """Fallback recommendations when AI fails"""
        return {
            "expected_reach": 1000,
            "engagement_rate": 2.5,
            "reasoning": f"Optimal posting time for {platform.value} based on general best practices",
            "hashtags": [f"#{platform.value}", "#content", "#marketing", "#socialmedia"],
            "captions": [
                f"Check out this {content_type.value}!",
                f"What do you think about this {content_type.value}?",
                f"New {content_type.value} - let us know your thoughts!"
            ]
        }
    
    def _create_content_calendar(self, recommendations: List[ScheduleRecommendation]) -> Dict[str, List[ScheduleRecommendation]]:
        """Organize recommendations into a calendar format"""
        calendar = {}
        
        for rec in recommendations:
            date_key = rec.datetime.strftime('%Y-%m-%d')
            if date_key not in calendar:
                calendar[date_key] = []
            calendar[date_key].append(rec)
        
        # Sort each day's recommendations by time
        for date_key in calendar:
            calendar[date_key].sort(key=lambda x: x.datetime)
        
        return calendar
    
    async def _generate_analytics_predictions(
        self,
        recommendations: List[ScheduleRecommendation],
        audience_insights: Optional[AudienceInsight],
        brand_name: str
    ) -> Dict[str, Any]:
        """Generate analytics predictions based on schedule"""
        
        total_posts = len(recommendations)
        total_expected_reach = sum(rec.expected_reach for rec in recommendations)
        avg_engagement_rate = sum(rec.expected_engagement_rate for rec in recommendations) / max(total_posts, 1)
        
        # Platform breakdown
        platform_breakdown = {}
        for rec in recommendations:
            platform_name = rec.platform.value
            if platform_name not in platform_breakdown:
                platform_breakdown[platform_name] = {
                    "posts": 0,
                    "expected_reach": 0,
                    "avg_engagement_rate": 0
                }
            
            platform_breakdown[platform_name]["posts"] += 1
            platform_breakdown[platform_name]["expected_reach"] += rec.expected_reach
        
        # Calculate averages
        for platform_name in platform_breakdown:
            posts = platform_breakdown[platform_name]["posts"]
            platform_breakdown[platform_name]["avg_engagement_rate"] = \
                sum(rec.expected_engagement_rate for rec in recommendations 
                   if rec.platform.value == platform_name) / posts
        
        # Content type breakdown
        content_type_breakdown = {}
        for rec in recommendations:
            content_type = rec.content_type.value
            content_type_breakdown[content_type] = content_type_breakdown.get(content_type, 0) + 1
        
        # Best performing times
        best_times = sorted(recommendations, key=lambda x: x.priority_score, reverse=True)[:10]
        best_times_data = [
            {
                "datetime": rec.datetime.isoformat(),
                "platform": rec.platform.value,
                "priority_score": rec.priority_score,
                "expected_engagement_rate": rec.expected_engagement_rate
            }
            for rec in best_times
        ]
        
        return {
            "total_posts": total_posts,
            "total_expected_reach": total_expected_reach,
            "average_engagement_rate": round(avg_engagement_rate, 2),
            "platform_breakdown": platform_breakdown,
            "content_type_breakdown": content_type_breakdown,
            "best_performing_times": best_times_data,
            "estimated_total_engagements": int(total_expected_reach * (avg_engagement_rate / 100)),
            "posting_consistency_score": self._calculate_consistency_score(recommendations),
            "recommendations_summary": {
                "high_priority_posts": len([r for r in recommendations if r.priority_score >= 80]),
                "medium_priority_posts": len([r for r in recommendations if 60 <= r.priority_score < 80]),
                "low_priority_posts": len([r for r in recommendations if r.priority_score < 60])
            }
        }
    
    def _calculate_consistency_score(self, recommendations: List[ScheduleRecommendation]) -> float:
        """Calculate posting consistency score (0-100)"""
        if not recommendations:
            return 0.0
        
        # Check for gaps in posting
        dates = sorted(set(rec.datetime.date() for rec in recommendations))
        
        if len(dates) <= 1:
            return 50.0
        
        # Calculate average gap between posting days
        gaps = [(dates[i] - dates[i-1]).days for i in range(1, len(dates))]
        avg_gap = sum(gaps) / len(gaps)
        
        # Score based on consistency (lower gaps = higher score)
        if avg_gap <= 1:
            return 100.0
        elif avg_gap <= 2:
            return 85.0
        elif avg_gap <= 3:
            return 70.0
        elif avg_gap <= 7:
            return 50.0
        else:
            return 25.0
    
    async def optimize_schedule(
        self,
        schedule: PostingSchedule,
        performance_data: Optional[Dict[str, Any]] = None
    ) -> PostingSchedule:
        """Optimize existing schedule based on performance data"""
        
        # This would analyze performance data and adjust future recommendations
        # For now, return the original schedule with minor optimizations
        
        optimized_recommendations = []
        
        for rec in schedule.recommendations:
            # Skip past posts
            if rec.datetime <= datetime.utcnow():
                optimized_recommendations.append(rec)
                continue
            
            # Apply optimizations based on performance data
            optimized_rec = await self._optimize_single_recommendation(rec, performance_data)
            optimized_recommendations.append(optimized_rec)
        
        # Update the schedule
        schedule.recommendations = optimized_recommendations
        schedule.content_calendar = self._create_content_calendar(optimized_recommendations)
        schedule.analytics_predictions = await self._generate_analytics_predictions(
            optimized_recommendations, None, schedule.brand_name
        )
        
        return schedule
    
    async def _optimize_single_recommendation(
        self,
        rec: ScheduleRecommendation,
        performance_data: Optional[Dict[str, Any]]
    ) -> ScheduleRecommendation:
        """Optimize a single recommendation based on performance data"""
        
        # If no performance data, return original
        if not performance_data:
            return rec
        
        # Simple optimization - adjust priority score based on historical performance
        if rec.platform.value in performance_data:
            platform_performance = performance_data[rec.platform.value]
            avg_engagement = platform_performance.get('avg_engagement_rate', rec.expected_engagement_rate)
            
            # Adjust expected engagement rate
            rec.expected_engagement_rate = (rec.expected_engagement_rate + avg_engagement) / 2
            
            # Adjust priority score
            if avg_engagement > rec.expected_engagement_rate:
                rec.priority_score = min(rec.priority_score + 5, 100)
            else:
                rec.priority_score = max(rec.priority_score - 5, 0)
        
        return rec

# Singleton instance
schedule_service = ScheduleService()