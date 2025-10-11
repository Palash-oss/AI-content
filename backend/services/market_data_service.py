import asyncio
import aiohttp
from pytrends.request import TrendReq
import pandas as pd
from typing import Dict, List, Optional, Any, Union
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import json
import os
import tweepy
from collections import defaultdict
import requests
import re

@dataclass
class TrendData:
    keyword: str
    interest_score: int  # 0-100
    related_queries: List[str]
    rising_queries: List[str]
    region: str
    timeframe: str
    category: str

@dataclass
class CompetitorInsight:
    domain: str
    brand_name: str
    estimated_traffic: int
    top_keywords: List[str]
    content_themes: List[str]
    social_presence: Dict[str, Any]
    market_share_estimate: float

@dataclass
class MarketSentiment:
    keyword: str
    sentiment_score: float  # -1 to 1
    mention_volume: int
    positive_mentions: int
    negative_mentions: int
    neutral_mentions: int
    top_topics: List[str]
    influencer_sentiment: float

@dataclass
class MarketOpportunity:
    opportunity_type: str
    description: str
    market_size: str
    difficulty_score: float  # 0-10
    recommended_action: str
    expected_roi: str
    timeline: str

class MarketDataService:
    def __init__(self):
        # Google Trends
        self.pytrends = TrendReq(hl='en-US', tz=360)
        
        # Social media APIs
        self.twitter_bearer_token = os.getenv("TWITTER_BEARER_TOKEN")
        self.setup_twitter_client()
        
        # News APIs
        self.news_api_key = os.getenv("NEWS_API_KEY")
        self.serpapi_key = os.getenv("SERPAPI_KEY")
        
        # Analytics APIs
        self.semrush_api_key = os.getenv("SEMRUSH_API_KEY")
        
    def setup_twitter_client(self):
        """Setup Twitter API client for trend analysis"""
        try:
            if self.twitter_bearer_token:
                self.twitter_client = tweepy.Client(bearer_token=self.twitter_bearer_token)
            else:
                self.twitter_client = None
        except Exception as e:
            print(f"Error setting up Twitter client: {str(e)}")
            self.twitter_client = None
    
    async def get_trending_topics(
        self,
        geo: str = 'US',
        timeframe: str = 'today 3-m',
        category: int = 0
    ) -> List[TrendData]:
        """Get trending topics from Google Trends"""
        try:
            trends_data = []
            
            # Get trending searches
            trending_searches = self.pytrends.trending_searches(pn=geo)
            
            for keyword in trending_searches[0][:20]:  # Top 20 trends
                try:
                    # Build payload for the keyword
                    self.pytrends.build_payload([keyword], cat=category, timeframe=timeframe, geo=geo)
                    
                    # Get interest over time
                    interest_over_time = self.pytrends.interest_over_time()
                    current_interest = 0
                    if not interest_over_time.empty:
                        current_interest = int(interest_over_time[keyword].iloc[-1])
                    
                    # Get related queries
                    related_queries = self.pytrends.related_queries()
                    related_list = []
                    rising_list = []
                    
                    if keyword in related_queries:
                        if related_queries[keyword]['top'] is not None:
                            related_list = related_queries[keyword]['top']['query'].tolist()[:10]
                        if related_queries[keyword]['rising'] is not None:
                            rising_list = related_queries[keyword]['rising']['query'].tolist()[:10]
                    
                    trend_data = TrendData(
                        keyword=keyword,
                        interest_score=current_interest,
                        related_queries=related_list,
                        rising_queries=rising_list,
                        region=geo,
                        timeframe=timeframe,
                        category=self._get_category_name(category)
                    )
                    
                    trends_data.append(trend_data)
                    
                    # Small delay to avoid rate limiting
                    await asyncio.sleep(0.5)
                
                except Exception as e:
                    print(f"Error processing keyword {keyword}: {str(e)}")
                    continue
            
            return trends_data
            
        except Exception as e:
            print(f"Error getting trending topics: {str(e)}")
            return []
    
    def _get_category_name(self, category_id: int) -> str:
        """Convert category ID to name"""
        categories = {
            0: 'All Categories',
            7: 'Arts & Entertainment',
            3: 'Autos & Vehicles',
            10: 'Beauty & Fitness',
            12: 'Books & Literature',
            4: 'Business & Industrial',
            6: 'Computers & Electronics',
            8: 'Finance',
            9: 'Food & Drink',
            11: 'Games',
            5: 'Health',
            13: 'Hobbies & Leisure',
            2: 'Home & Garden',
            14: 'Internet & Telecom',
            15: 'Jobs & Education',
            16: 'Law & Government',
            17: 'News',
            18: 'Online Communities',
            19: 'People & Society',
            20: 'Pets & Animals',
            21: 'Real Estate',
            22: 'Reference',
            23: 'Science',
            24: 'Shopping',
            25: 'Sports',
            26: 'Travel'
        }
        return categories.get(category_id, 'Unknown')
    
    async def analyze_keyword_trends(
        self,
        keywords: List[str],
        timeframe: str = 'today 3-m',
        geo: str = 'US'
    ) -> Dict[str, TrendData]:
        """Analyze trends for specific keywords"""
        keyword_trends = {}
        
        try:
            # Process keywords in batches of 5 (Google Trends limit)
            for i in range(0, len(keywords), 5):
                batch = keywords[i:i+5]
                
                self.pytrends.build_payload(batch, timeframe=timeframe, geo=geo)
                
                # Get interest over time
                interest_over_time = self.pytrends.interest_over_time()
                
                for keyword in batch:
                    if keyword in interest_over_time.columns:
                        current_interest = int(interest_over_time[keyword].iloc[-1])
                        
                        # Get related queries
                        related_queries = self.pytrends.related_queries()
                        related_list = []
                        rising_list = []
                        
                        if keyword in related_queries:
                            if related_queries[keyword]['top'] is not None:
                                related_list = related_queries[keyword]['top']['query'].tolist()[:10]
                            if related_queries[keyword]['rising'] is not None:
                                rising_list = related_queries[keyword]['rising']['query'].tolist()[:10]
                        
                        keyword_trends[keyword] = TrendData(
                            keyword=keyword,
                            interest_score=current_interest,
                            related_queries=related_list,
                            rising_queries=rising_list,
                            region=geo,
                            timeframe=timeframe,
                            category='Specific Analysis'
                        )
                
                # Delay between batches
                await asyncio.sleep(1)
            
        except Exception as e:
            print(f"Error analyzing keyword trends: {str(e)}")
        
        return keyword_trends
    
    async def get_competitor_insights(
        self,
        domains: List[str]
    ) -> List[CompetitorInsight]:
        """Analyze competitors using various data sources"""
        insights = []
        
        for domain in domains:
            try:
                insight = await self._analyze_single_competitor(domain)
                if insight:
                    insights.append(insight)
            except Exception as e:
                print(f"Error analyzing competitor {domain}: {str(e)}")
                continue
        
        return insights
    
    async def _analyze_single_competitor(self, domain: str) -> Optional[CompetitorInsight]:
        """Analyze a single competitor domain"""
        try:
            # Basic domain analysis
            async with aiohttp.ClientSession() as session:
                # Get website content for analysis
                try:
                    async with session.get(f"https://{domain}", timeout=10) as response:
                        if response.status == 200:
                            content = await response.text()
                            content_themes = self._extract_content_themes(content)
                        else:
                            content_themes = []
                except:
                    content_themes = []
                
                # Social presence analysis
                social_presence = await self._analyze_social_presence(domain)
                
                # SEMrush data (if API key available)
                semrush_data = await self._get_semrush_data(domain)
                
                return CompetitorInsight(
                    domain=domain,
                    brand_name=domain.replace('.com', '').replace('.', ' ').title(),
                    estimated_traffic=semrush_data.get('traffic', 0),
                    top_keywords=semrush_data.get('keywords', []),
                    content_themes=content_themes,
                    social_presence=social_presence,
                    market_share_estimate=semrush_data.get('market_share', 0.1)
                )
        
        except Exception as e:
            print(f"Error in competitor analysis for {domain}: {str(e)}")
            return None
    
    def _extract_content_themes(self, content: str) -> List[str]:
        """Extract main themes from website content"""
        try:
            # Simple keyword extraction (could be enhanced with NLP)
            from collections import Counter
            import re
            
            # Clean content
            text = re.sub(r'<[^>]+>', '', content.lower())
            words = re.findall(r'\b[a-zA-Z]{4,}\b', text)
            
            # Filter common words
            stop_words = {'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been', 'were', 'said', 'each', 'which', 'their', 'time', 'about', 'would', 'there', 'could', 'other', 'more', 'very', 'what', 'know', 'just', 'first', 'into', 'over', 'think', 'also', 'back', 'after', 'work', 'well', 'only', 'many', 'where', 'come', 'good', 'much', 'some', 'most', 'want', 'make', 'even', 'take', 'when', 'same', 'page', 'home'}
            
            filtered_words = [word for word in words if word not in stop_words and len(word) > 4]
            
            # Get most common themes
            word_counts = Counter(filtered_words)
            themes = [word for word, count in word_counts.most_common(10) if count > 2]
            
            return themes[:5]  # Return top 5 themes
        
        except Exception as e:
            print(f"Error extracting content themes: {str(e)}")
            return []
    
    async def _analyze_social_presence(self, domain: str) -> Dict[str, Any]:
        """Analyze social media presence of a domain"""
        social_data = {
            'twitter': {'found': False, 'followers': 0, 'handle': ''},
            'instagram': {'found': False, 'followers': 0, 'handle': ''},
            'linkedin': {'found': False, 'followers': 0, 'handle': ''},
            'facebook': {'found': False, 'followers': 0, 'handle': ''}
        }
        
        try:
            brand_name = domain.replace('.com', '').replace('.', '')
            
            # Twitter search
            if self.twitter_client:
                try:
                    users = self.twitter_client.search_users(query=brand_name, count=5)
                    if users.data:
                        for user in users.data:
                            if brand_name.lower() in user.username.lower() or brand_name.lower() in user.name.lower():
                                social_data['twitter'] = {
                                    'found': True,
                                    'followers': user.public_metrics.get('followers_count', 0),
                                    'handle': user.username
                                }
                                break
                except Exception as e:
                    print(f"Error searching Twitter for {brand_name}: {str(e)}")
            
        except Exception as e:
            print(f"Error analyzing social presence for {domain}: {str(e)}")
        
        return social_data
    
    async def _get_semrush_data(self, domain: str) -> Dict[str, Any]:
        """Get SEMrush data if API key is available"""
        if not self.semrush_api_key:
            return {'traffic': 0, 'keywords': [], 'market_share': 0.1}
        
        try:
            # SEMrush API call (simplified)
            url = f"https://api.semrush.com/"
            params = {
                'type': 'domain_overview',
                'key': self.semrush_api_key,
                'domain': domain,
                'database': 'us'
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.text()
                        # Parse SEMrush data (format varies)
                        return self._parse_semrush_data(data)
        
        except Exception as e:
            print(f"Error getting SEMrush data: {str(e)}")
        
        return {'traffic': 0, 'keywords': [], 'market_share': 0.1}
    
    def _parse_semrush_data(self, data: str) -> Dict[str, Any]:
        """Parse SEMrush API response"""
        # Simplified parser - would need to be adapted to actual SEMrush format
        return {
            'traffic': 1000,  # Placeholder
            'keywords': ['marketing', 'business', 'software'],
            'market_share': 0.1
        }
    
    async def analyze_market_sentiment(
        self,
        keywords: List[str],
        days_back: int = 7
    ) -> List[MarketSentiment]:
        """Analyze market sentiment for keywords using social media and news"""
        sentiments = []
        
        for keyword in keywords:
            try:
                sentiment_data = await self._analyze_keyword_sentiment(keyword, days_back)
                sentiments.append(sentiment_data)
            except Exception as e:
                print(f"Error analyzing sentiment for {keyword}: {str(e)}")
                continue
        
        return sentiments
    
    async def _analyze_keyword_sentiment(self, keyword: str, days_back: int) -> MarketSentiment:
        """Analyze sentiment for a single keyword"""
        try:
            # Twitter sentiment analysis
            twitter_data = await self._get_twitter_sentiment(keyword, days_back)
            
            # News sentiment analysis
            news_data = await self._get_news_sentiment(keyword, days_back)
            
            # Combine sentiment data
            total_mentions = twitter_data['mentions'] + news_data['mentions']
            total_positive = twitter_data['positive'] + news_data['positive']
            total_negative = twitter_data['negative'] + news_data['negative']
            total_neutral = total_mentions - total_positive - total_negative
            
            # Calculate overall sentiment score
            if total_mentions > 0:
                sentiment_score = (total_positive - total_negative) / total_mentions
            else:
                sentiment_score = 0.0
            
            return MarketSentiment(
                keyword=keyword,
                sentiment_score=sentiment_score,
                mention_volume=total_mentions,
                positive_mentions=total_positive,
                negative_mentions=total_negative,
                neutral_mentions=max(total_neutral, 0),
                top_topics=twitter_data['topics'] + news_data['topics'],
                influencer_sentiment=twitter_data.get('influencer_sentiment', 0.0)
            )
        
        except Exception as e:
            print(f"Error analyzing sentiment for {keyword}: {str(e)}")
            return MarketSentiment(
                keyword=keyword,
                sentiment_score=0.0,
                mention_volume=0,
                positive_mentions=0,
                negative_mentions=0,
                neutral_mentions=0,
                top_topics=[],
                influencer_sentiment=0.0
            )
    
    async def _get_twitter_sentiment(self, keyword: str, days_back: int) -> Dict[str, Any]:
        """Get Twitter sentiment for a keyword"""
        if not self.twitter_client:
            return {'mentions': 0, 'positive': 0, 'negative': 0, 'topics': [], 'influencer_sentiment': 0.0}
        
        try:
            # Search recent tweets
            end_time = datetime.utcnow()
            start_time = end_time - timedelta(days=days_back)
            
            tweets = tweepy.Paginator(
                self.twitter_client.search_recent_tweets,
                query=f"{keyword} -is:retweet",
                start_time=start_time,
                end_time=end_time,
                max_results=100
            ).flatten(limit=1000)
            
            # Simple sentiment analysis (could be enhanced with NLP libraries)
            positive_words = ['good', 'great', 'awesome', 'amazing', 'excellent', 'love', 'best', 'wonderful', 'fantastic', 'perfect']
            negative_words = ['bad', 'terrible', 'awful', 'hate', 'worst', 'horrible', 'disappointing', 'useless', 'pathetic', 'disgusting']
            
            mentions = 0
            positive = 0
            negative = 0
            topics = []
            
            for tweet in tweets:
                mentions += 1
                text = tweet.text.lower()
                
                # Simple sentiment scoring
                pos_score = sum(1 for word in positive_words if word in text)
                neg_score = sum(1 for word in negative_words if word in text)
                
                if pos_score > neg_score:
                    positive += 1
                elif neg_score > pos_score:
                    negative += 1
                
                # Extract hashtags as topics
                hashtags = re.findall(r'#\w+', text)
                topics.extend(hashtags[:3])
            
            return {
                'mentions': mentions,
                'positive': positive,
                'negative': negative,
                'topics': list(set(topics))[:10],
                'influencer_sentiment': 0.5  # Placeholder
            }
        
        except Exception as e:
            print(f"Error getting Twitter sentiment: {str(e)}")
            return {'mentions': 0, 'positive': 0, 'negative': 0, 'topics': [], 'influencer_sentiment': 0.0}
    
    async def _get_news_sentiment(self, keyword: str, days_back: int) -> Dict[str, Any]:
        """Get news sentiment for a keyword"""
        if not self.news_api_key:
            return {'mentions': 0, 'positive': 0, 'negative': 0, 'topics': []}
        
        try:
            from_date = (datetime.utcnow() - timedelta(days=days_back)).strftime('%Y-%m-%d')
            
            url = "https://newsapi.org/v2/everything"
            params = {
                'q': keyword,
                'from': from_date,
                'apiKey': self.news_api_key,
                'language': 'en',
                'sortBy': 'relevancy',
                'pageSize': 100
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        articles = data.get('articles', [])
                        
                        # Simple sentiment analysis on headlines and descriptions
                        positive_words = ['breakthrough', 'success', 'growth', 'innovation', 'positive', 'gain', 'improvement', 'advancement']
                        negative_words = ['crisis', 'decline', 'loss', 'problem', 'issue', 'controversy', 'scandal', 'failure']
                        
                        mentions = len(articles)
                        positive = 0
                        negative = 0
                        topics = []
                        
                        for article in articles:
                            text = (article.get('title', '') + ' ' + article.get('description', '')).lower()
                            
                            pos_score = sum(1 for word in positive_words if word in text)
                            neg_score = sum(1 for word in negative_words if word in text)
                            
                            if pos_score > neg_score:
                                positive += 1
                            elif neg_score > pos_score:
                                negative += 1
                            
                            # Extract topics from source names
                            source = article.get('source', {}).get('name', '')
                            if source:
                                topics.append(source.split('.')[0])
                        
                        return {
                            'mentions': mentions,
                            'positive': positive,
                            'negative': negative,
                            'topics': list(set(topics))[:10]
                        }
        
        except Exception as e:
            print(f"Error getting news sentiment: {str(e)}")
        
        return {'mentions': 0, 'positive': 0, 'negative': 0, 'topics': []}
    
    async def identify_market_opportunities(
        self,
        industry: str,
        trends: List[TrendData],
        competitors: List[CompetitorInsight]
    ) -> List[MarketOpportunity]:
        """Identify market opportunities based on trend and competitor analysis"""
        opportunities = []
        
        try:
            # Analyze trending keywords with low competition
            high_interest_low_competition = []
            for trend in trends:
                if trend.interest_score > 50:  # High interest
                    # Check if competitors are not heavily targeting this
                    competitor_coverage = sum(
                        1 for comp in competitors 
                        for keyword in comp.top_keywords 
                        if keyword.lower() in trend.keyword.lower()
                    )
                    
                    if competitor_coverage < 2:  # Low competition
                        high_interest_low_competition.append(trend)
            
            # Create opportunities for high interest, low competition trends
            for trend in high_interest_low_competition[:5]:
                opportunity = MarketOpportunity(
                    opportunity_type="Content Gap",
                    description=f"High search interest ({trend.interest_score}/100) for '{trend.keyword}' with minimal competitor coverage",
                    market_size="Medium",
                    difficulty_score=3.0,
                    recommended_action=f"Create comprehensive content targeting '{trend.keyword}' and related queries",
                    expected_roi="High",
                    timeline="2-3 months"
                )
                opportunities.append(opportunity)
            
            # Analyze rising queries for emerging opportunities
            all_rising_queries = []
            for trend in trends:
                all_rising_queries.extend(trend.rising_queries)
            
            # Find most mentioned rising queries
            from collections import Counter
            rising_counter = Counter(all_rising_queries)
            
            for query, count in rising_counter.most_common(3):
                if count >= 2:  # Mentioned in multiple trends
                    opportunity = MarketOpportunity(
                        opportunity_type="Emerging Trend",
                        description=f"Rising query '{query}' appearing across multiple trend categories",
                        market_size="Small but growing",
                        difficulty_score=2.0,
                        recommended_action=f"Early content creation and positioning for '{query}'",
                        expected_roi="Medium",
                        timeline="1-2 months"
                    )
                    opportunities.append(opportunity)
            
            # Competitor gap analysis
            if competitors:
                all_competitor_themes = []
                for comp in competitors:
                    all_competitor_themes.extend(comp.content_themes)
                
                theme_counter = Counter(all_competitor_themes)
                underserved_themes = [theme for theme, count in theme_counter.items() if count == 1]
                
                for theme in underserved_themes[:3]:
                    opportunity = MarketOpportunity(
                        opportunity_type="Competitor Gap",
                        description=f"Content theme '{theme}' is underserved by competitors",
                        market_size="Medium",
                        difficulty_score=4.0,
                        recommended_action=f"Develop authoritative content around '{theme}' to capture market share",
                        expected_roi="Medium",
                        timeline="3-4 months"
                    )
                    opportunities.append(opportunity)
        
        except Exception as e:
            print(f"Error identifying market opportunities: {str(e)}")
        
        return opportunities
    
    async def get_comprehensive_market_analysis(
        self,
        keywords: List[str],
        competitors: List[str],
        industry: str,
        geo: str = 'US'
    ) -> Dict[str, Any]:
        """Get comprehensive market analysis combining all data sources"""
        try:
            # Run all analyses concurrently
            tasks = [
                self.get_trending_topics(geo=geo),
                self.analyze_keyword_trends(keywords, geo=geo),
                self.get_competitor_insights(competitors),
                self.analyze_market_sentiment(keywords)
            ]
            
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            trending_topics = results[0] if not isinstance(results[0], Exception) else []
            keyword_trends = results[1] if not isinstance(results[1], Exception) else {}
            competitor_insights = results[2] if not isinstance(results[2], Exception) else []
            market_sentiment = results[3] if not isinstance(results[3], Exception) else []
            
            # Identify opportunities
            opportunities = await self.identify_market_opportunities(
                industry, trending_topics, competitor_insights
            )
            
            return {
                'trending_topics': [asdict(trend) for trend in trending_topics],
                'keyword_trends': {k: asdict(v) for k, v in keyword_trends.items()},
                'competitor_insights': [asdict(comp) for comp in competitor_insights],
                'market_sentiment': [asdict(sent) for sent in market_sentiment],
                'opportunities': [asdict(opp) for opp in opportunities],
                'analysis_timestamp': datetime.utcnow().isoformat(),
                'data_sources': ['Google Trends', 'Twitter', 'News API', 'Web Scraping'],
                'summary': {
                    'total_trends_analyzed': len(trending_topics),
                    'competitors_analyzed': len(competitor_insights),
                    'opportunities_identified': len(opportunities),
                    'overall_market_sentiment': sum(s.sentiment_score for s in market_sentiment) / len(market_sentiment) if market_sentiment else 0.0
                }
            }
        
        except Exception as e:
            print(f"Error in comprehensive market analysis: {str(e)}")
            return {
                'error': str(e),
                'analysis_timestamp': datetime.utcnow().isoformat()
            }

# Singleton instance
market_data_service = MarketDataService()