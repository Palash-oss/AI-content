import tweepy
import requests
import asyncio
import aiohttp
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import os
from enum import Enum
import json
import re
from urllib.parse import quote

class Platform(Enum):
    TWITTER = "twitter"
    INSTAGRAM = "instagram"
    YOUTUBE = "youtube"
    TIKTOK = "tiktok"
    LINKEDIN = "linkedin"

@dataclass
class InfluencerProfile:
    id: str
    username: str
    display_name: str
    platform: Platform
    followers_count: int
    following_count: int
    posts_count: int
    engagement_rate: float
    bio: str
    profile_image_url: str
    verified: bool
    niche: List[str]
    location: Optional[str] = None
    website: Optional[str] = None
    email: Optional[str] = None
    avg_likes: Optional[int] = None
    avg_comments: Optional[int] = None
    last_post_date: Optional[datetime] = None
    estimated_reach: Optional[int] = None
    collaboration_rate: Optional[float] = None

@dataclass
class InfluencerSearchFilters:
    min_followers: int = 1000
    max_followers: int = 10000000
    min_engagement_rate: float = 1.0
    max_engagement_rate: float = 20.0
    niches: List[str] = None
    location: Optional[str] = None
    verified_only: bool = False
    platforms: List[Platform] = None
    active_days: int = 30  # Last activity within N days

class InfluencerService:
    def __init__(self):
        # Twitter API v2 setup
        self.twitter_bearer_token = os.getenv("TWITTER_BEARER_TOKEN")
        self.twitter_api_key = os.getenv("TWITTER_API_KEY")
        self.twitter_api_secret = os.getenv("TWITTER_API_SECRET")
        self.twitter_access_token = os.getenv("TWITTER_ACCESS_TOKEN")
        self.twitter_access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
        
        # Instagram Basic Display API
        self.instagram_access_token = os.getenv("INSTAGRAM_ACCESS_TOKEN")
        
        # YouTube Data API
        self.youtube_api_key = os.getenv("YOUTUBE_API_KEY")
        
        # RapidAPI for additional data
        self.rapidapi_key = os.getenv("RAPIDAPI_KEY")
        
        # Initialize Twitter client
        self.setup_twitter_client()
        
    def setup_twitter_client(self):
        """Setup Twitter API client"""
        try:
            if all([self.twitter_api_key, self.twitter_api_secret, 
                   self.twitter_access_token, self.twitter_access_token_secret]):
                auth = tweepy.OAuth1UserHandler(
                    consumer_key=self.twitter_api_key,
                    consumer_secret=self.twitter_api_secret,
                    access_token=self.twitter_access_token,
                    access_token_secret=self.twitter_access_token_secret
                )
                self.twitter_client = tweepy.API(auth, wait_on_rate_limit=True)
            elif self.twitter_bearer_token:
                self.twitter_client = tweepy.Client(bearer_token=self.twitter_bearer_token)
            else:
                self.twitter_client = None
        except Exception as e:
            print(f"Error setting up Twitter client: {str(e)}")
            self.twitter_client = None
    
    async def search_twitter_influencers(self, query: str, filters: InfluencerSearchFilters) -> List[InfluencerProfile]:
        """Search for Twitter influencers based on query and filters"""
        influencers = []
        
        if not self.twitter_client:
            print("Twitter client not available")
            return influencers
        
        try:
            # Search for users using Twitter API v2
            search_query = f"{query} -is:retweets"
            if filters.verified_only:
                search_query += " is:verified"
            
            tweets = tweepy.Paginator(
                self.twitter_client.search_recent_tweets,
                query=search_query,
                max_results=100,
                expansions=['author_id'],
                user_fields=['created_at', 'description', 'entities', 'id', 'location', 
                           'name', 'pinned_tweet_id', 'profile_image_url', 'protected',
                           'public_metrics', 'url', 'username', 'verified']
            ).flatten(limit=1000)
            
            user_ids = set()
            for tweet in tweets:
                if hasattr(tweet, 'author_id'):
                    user_ids.add(tweet.author_id)
            
            # Get user details
            if user_ids:
                users_response = self.twitter_client.get_users(
                    ids=list(user_ids)[:100],  # API limit
                    user_fields=['created_at', 'description', 'entities', 'id', 'location', 
                               'name', 'pinned_tweet_id', 'profile_image_url', 'protected',
                               'public_metrics', 'url', 'username', 'verified']
                )
                
                if users_response.data:
                    for user in users_response.data:
                        profile = self._create_twitter_profile(user, filters)
                        if profile:
                            influencers.append(profile)
        
        except Exception as e:
            print(f"Error searching Twitter influencers: {str(e)}")
        
        return influencers
    
    def _create_twitter_profile(self, user, filters: InfluencerSearchFilters) -> Optional[InfluencerProfile]:
        """Create InfluencerProfile from Twitter user data"""
        try:
            metrics = user.public_metrics
            followers_count = metrics['followers_count']
            following_count = metrics['following_count']
            tweet_count = metrics['tweet_count']
            listed_count = metrics['listed_count']
            
            # Calculate engagement rate (simplified)
            engagement_rate = self._estimate_twitter_engagement_rate(user)
            
            # Apply filters
            if followers_count < filters.min_followers or followers_count > filters.max_followers:
                return None
            
            if engagement_rate < filters.min_engagement_rate or engagement_rate > filters.max_engagement_rate:
                return None
            
            if filters.verified_only and not user.verified:
                return None
            
            # Extract niches from bio
            niches = self._extract_niches_from_bio(user.description or "")
            
            # Apply niche filter
            if filters.niches and not any(niche.lower() in [n.lower() for n in niches] for niche in filters.niches):
                return None
            
            return InfluencerProfile(
                id=str(user.id),
                username=user.username,
                display_name=user.name,
                platform=Platform.TWITTER,
                followers_count=followers_count,
                following_count=following_count,
                posts_count=tweet_count,
                engagement_rate=engagement_rate,
                bio=user.description or "",
                profile_image_url=user.profile_image_url or "",
                verified=user.verified or False,
                niche=niches,
                location=user.location,
                website=user.url,
                estimated_reach=int(followers_count * 0.1),  # Rough estimate
                collaboration_rate=self._estimate_collaboration_rate(followers_count, engagement_rate)
            )
        
        except Exception as e:
            print(f"Error creating Twitter profile: {str(e)}")
            return None
    
    def _estimate_twitter_engagement_rate(self, user) -> float:
        """Estimate Twitter engagement rate"""
        try:
            # This is a simplified estimation
            # In a real implementation, you'd analyze recent tweets for actual engagement
            followers = user.public_metrics['followers_count']
            if followers == 0:
                return 0.0
            
            # Rough estimation based on follower count
            if followers < 1000:
                return 8.0
            elif followers < 10000:
                return 4.0
            elif followers < 100000:
                return 2.5
            elif followers < 1000000:
                return 1.5
            else:
                return 1.0
        
        except:
            return 2.0  # Default rate
    
    async def search_youtube_influencers(self, query: str, filters: InfluencerSearchFilters) -> List[InfluencerProfile]:
        """Search for YouTube influencers using YouTube Data API"""
        influencers = []
        
        if not self.youtube_api_key:
            print("YouTube API key not available")
            return influencers
        
        try:
            # Search for channels
            search_url = "https://www.googleapis.com/youtube/v3/search"
            params = {
                'part': 'snippet',
                'q': query,
                'type': 'channel',
                'maxResults': 50,
                'key': self.youtube_api_key
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(search_url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        channel_ids = [item['snippet']['channelId'] for item in data.get('items', [])]
                        
                        if channel_ids:
                            # Get detailed channel information
                            channels_url = "https://www.googleapis.com/youtube/v3/channels"
                            channels_params = {
                                'part': 'snippet,statistics,contentDetails',
                                'id': ','.join(channel_ids),
                                'key': self.youtube_api_key
                            }
                            
                            async with session.get(channels_url, params=channels_params) as channels_response:
                                if channels_response.status == 200:
                                    channels_data = await channels_response.json()
                                    
                                    for channel in channels_data.get('items', []):
                                        profile = self._create_youtube_profile(channel, filters)
                                        if profile:
                                            influencers.append(profile)
        
        except Exception as e:
            print(f"Error searching YouTube influencers: {str(e)}")
        
        return influencers
    
    def _create_youtube_profile(self, channel, filters: InfluencerSearchFilters) -> Optional[InfluencerProfile]:
        """Create InfluencerProfile from YouTube channel data"""
        try:
            statistics = channel.get('statistics', {})
            snippet = channel.get('snippet', {})
            
            subscriber_count = int(statistics.get('subscriberCount', 0))
            video_count = int(statistics.get('videoCount', 0))
            view_count = int(statistics.get('viewCount', 0))
            
            # Calculate engagement rate
            if video_count > 0 and subscriber_count > 0:
                avg_views_per_video = view_count / video_count
                engagement_rate = min((avg_views_per_video / subscriber_count) * 100, 100)
            else:
                engagement_rate = 1.0
            
            # Apply filters
            if subscriber_count < filters.min_followers or subscriber_count > filters.max_followers:
                return None
            
            if engagement_rate < filters.min_engagement_rate or engagement_rate > filters.max_engagement_rate:
                return None
            
            # Extract niches from description
            niches = self._extract_niches_from_bio(snippet.get('description', ''))
            
            # Apply niche filter
            if filters.niches and not any(niche.lower() in [n.lower() for n in niches] for niche in filters.niches):
                return None
            
            return InfluencerProfile(
                id=channel['id'],
                username=snippet.get('customUrl', snippet.get('title', '')),
                display_name=snippet.get('title', ''),
                platform=Platform.YOUTUBE,
                followers_count=subscriber_count,
                following_count=0,  # YouTube doesn't expose this
                posts_count=video_count,
                engagement_rate=engagement_rate,
                bio=snippet.get('description', ''),
                profile_image_url=snippet.get('thumbnails', {}).get('default', {}).get('url', ''),
                verified=False,  # Would need additional API call to check verification
                niche=niches,
                location=snippet.get('country'),
                estimated_reach=int(subscriber_count * 0.2),  # Higher reach for YouTube
                collaboration_rate=self._estimate_collaboration_rate(subscriber_count, engagement_rate)
            )
        
        except Exception as e:
            print(f"Error creating YouTube profile: {str(e)}")
            return None
    
    async def search_instagram_influencers(self, hashtag: str, filters: InfluencerSearchFilters) -> List[InfluencerProfile]:
        """Search for Instagram influencers (using third-party APIs due to Instagram API restrictions)"""
        influencers = []
        
        if not self.rapidapi_key:
            print("RapidAPI key not available for Instagram search")
            return influencers
        
        try:
            # Using RapidAPI for Instagram data (example)
            url = "https://instagram-bulk-profile-scrapper.p.rapidapi.com/clients/api/ig/ig_profile"
            
            headers = {
                "X-RapidAPI-Key": self.rapidapi_key,
                "X-RapidAPI-Host": "instagram-bulk-profile-scrapper.p.rapidapi.com"
            }
            
            # This is a simplified example - you would need to implement proper Instagram search
            # using available APIs or services that comply with Instagram's terms
            
        except Exception as e:
            print(f"Error searching Instagram influencers: {str(e)}")
        
        return influencers
    
    def _extract_niches_from_bio(self, bio: str) -> List[str]:
        """Extract potential niches from user bio"""
        # Common niche keywords
        niche_keywords = {
            'tech': ['tech', 'technology', 'developer', 'coding', 'programming', 'ai', 'ml', 'software'],
            'fitness': ['fitness', 'gym', 'workout', 'health', 'nutrition', 'bodybuilding', 'yoga'],
            'fashion': ['fashion', 'style', 'outfit', 'designer', 'model', 'beauty', 'makeup'],
            'food': ['food', 'cooking', 'recipe', 'chef', 'foodie', 'restaurant', 'culinary'],
            'travel': ['travel', 'adventure', 'wanderlust', 'explore', 'tourism', 'vacation'],
            'business': ['entrepreneur', 'business', 'startup', 'ceo', 'marketing', 'sales'],
            'lifestyle': ['lifestyle', 'life', 'inspiration', 'motivation', 'personal'],
            'gaming': ['gaming', 'gamer', 'esports', 'twitch', 'streamer'],
            'music': ['music', 'musician', 'singer', 'artist', 'producer', 'dj'],
            'art': ['art', 'artist', 'creative', 'design', 'photography', 'drawing']
        }
        
        bio_lower = bio.lower()
        detected_niches = []
        
        for niche, keywords in niche_keywords.items():
            if any(keyword in bio_lower for keyword in keywords):
                detected_niches.append(niche)
        
        return detected_niches or ['general']
    
    def _estimate_collaboration_rate(self, followers_count: int, engagement_rate: float) -> float:
        """Estimate collaboration likelihood based on followers and engagement"""
        # Simplified scoring algorithm
        if followers_count < 1000:
            base_rate = 0.8  # High willingness for small accounts
        elif followers_count < 10000:
            base_rate = 0.7
        elif followers_count < 100000:
            base_rate = 0.5
        elif followers_count < 1000000:
            base_rate = 0.3
        else:
            base_rate = 0.1  # Lower willingness for very large accounts
        
        # Adjust based on engagement rate
        engagement_factor = min(engagement_rate / 5.0, 1.0)  # Normalize to 0-1
        
        return min(base_rate + (engagement_factor * 0.3), 1.0)
    
    async def get_influencer_details(self, platform: Platform, user_id: str) -> Optional[InfluencerProfile]:
        """Get detailed information about a specific influencer"""
        try:
            if platform == Platform.TWITTER and self.twitter_client:
                user = self.twitter_client.get_user(id=user_id, 
                    user_fields=['created_at', 'description', 'entities', 'id', 'location', 
                               'name', 'pinned_tweet_id', 'profile_image_url', 'protected',
                               'public_metrics', 'url', 'username', 'verified'])
                
                if user.data:
                    return self._create_twitter_profile(user.data, InfluencerSearchFilters())
            
            elif platform == Platform.YOUTUBE and self.youtube_api_key:
                channels_url = "https://www.googleapis.com/youtube/v3/channels"
                params = {
                    'part': 'snippet,statistics,contentDetails',
                    'id': user_id,
                    'key': self.youtube_api_key
                }
                
                async with aiohttp.ClientSession() as session:
                    async with session.get(channels_url, params=params) as response:
                        if response.status == 200:
                            data = await response.json()
                            channels = data.get('items', [])
                            if channels:
                                return self._create_youtube_profile(channels[0], InfluencerSearchFilters())
        
        except Exception as e:
            print(f"Error getting influencer details: {str(e)}")
        
        return None
    
    async def search_influencers(self, 
                                query: str, 
                                filters: InfluencerSearchFilters,
                                platforms: List[Platform] = None) -> Dict[Platform, List[InfluencerProfile]]:
        """Search for influencers across multiple platforms"""
        if platforms is None:
            platforms = [Platform.TWITTER, Platform.YOUTUBE]
        
        results = {}
        tasks = []
        
        for platform in platforms:
            if platform == Platform.TWITTER:
                tasks.append(self.search_twitter_influencers(query, filters))
            elif platform == Platform.YOUTUBE:
                tasks.append(self.search_youtube_influencers(query, filters))
            # Add more platforms as needed
        
        # Execute searches concurrently
        search_results = await asyncio.gather(*tasks, return_exceptions=True)
        
        for i, platform in enumerate(platforms):
            if i < len(search_results) and not isinstance(search_results[i], Exception):
                results[platform] = search_results[i]
            else:
                results[platform] = []
        
        return results
    
    def rank_influencers(self, 
                        influencers: List[InfluencerProfile], 
                        campaign_budget: float = None,
                        campaign_niche: str = None) -> List[InfluencerProfile]:
        """Rank influencers based on various factors"""
        def calculate_score(influencer: InfluencerProfile) -> float:
            score = 0.0
            
            # Engagement rate weight (40%)
            score += (influencer.engagement_rate / 10.0) * 0.4
            
            # Collaboration rate weight (25%)
            score += influencer.collaboration_rate * 0.25
            
            # Follower count weight (20%) - normalized
            follower_score = min(influencer.followers_count / 100000, 1.0)
            score += follower_score * 0.2
            
            # Niche match weight (15%)
            niche_score = 0.0
            if campaign_niche and influencer.niche:
                if campaign_niche.lower() in [n.lower() for n in influencer.niche]:
                    niche_score = 1.0
                else:
                    # Partial match bonus
                    niche_score = 0.3
            score += niche_score * 0.15
            
            return score
        
        # Sort by score
        ranked = sorted(influencers, key=calculate_score, reverse=True)
        
        # Add score to each influencer for reference
        for i, influencer in enumerate(ranked):
            influencer.rank_score = calculate_score(influencer)
        
        return ranked

# Singleton instance
influencer_service = InfluencerService()