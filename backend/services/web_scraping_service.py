import requests
from bs4 import BeautifulSoup
import time
import random
from typing import Dict, List, Optional, Any
import asyncio
import aiohttp
from urllib.parse import urljoin, urlparse
import re
from datetime import datetime, timedelta
import json
import os
from dataclasses import dataclass

@dataclass
class ScrapedData:
    title: str
    content: str
    url: str
    meta_description: str = ""
    keywords: List[str] = None
    publish_date: Optional[datetime] = None
    author: str = ""
    social_shares: Dict[str, int] = None

class WebScrapingService:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1'
        })
        self.rate_limit_delay = (1, 3)  # Random delay between requests
        self.max_retries = 3
        
    def _get_random_delay(self) -> float:
        """Get random delay to avoid rate limiting"""
        return random.uniform(*self.rate_limit_delay)
    
    async def scrape_url(self, url: str) -> Optional[ScrapedData]:
        """Scrape a single URL and extract content"""
        try:
            # Add delay for rate limiting
            await asyncio.sleep(self._get_random_delay())
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=self.session.headers) as response:
                    if response.status != 200:
                        print(f"Failed to fetch {url}: Status {response.status}")
                        return None
                    
                    html = await response.text()
                    soup = BeautifulSoup(html, 'html.parser')
                    
                    # Extract title
                    title_tag = soup.find('title')
                    title = title_tag.get_text().strip() if title_tag else ""
                    
                    # Extract meta description
                    meta_desc = soup.find('meta', attrs={'name': 'description'})
                    meta_description = meta_desc.get('content', '') if meta_desc else ""
                    
                    # Extract keywords
                    meta_keywords = soup.find('meta', attrs={'name': 'keywords'})
                    keywords = []
                    if meta_keywords:
                        keywords = [kw.strip() for kw in meta_keywords.get('content', '').split(',')]
                    
                    # Extract main content
                    content = self._extract_main_content(soup)
                    
                    # Extract author
                    author = self._extract_author(soup)
                    
                    # Extract publish date
                    publish_date = self._extract_publish_date(soup)
                    
                    # Extract social shares (if available)
                    social_shares = self._extract_social_shares(soup)
                    
                    return ScrapedData(
                        title=title,
                        content=content,
                        url=url,
                        meta_description=meta_description,
                        keywords=keywords,
                        publish_date=publish_date,
                        author=author,
                        social_shares=social_shares
                    )
                    
        except Exception as e:
            print(f"Error scraping {url}: {str(e)}")
            return None
    
    def _extract_main_content(self, soup: BeautifulSoup) -> str:
        """Extract main content from the page"""
        # Remove unwanted elements
        for element in soup(['script', 'style', 'nav', 'footer', 'header', 'aside']):
            element.decompose()
        
        # Try to find main content areas
        content_selectors = [
            'article',
            '.content',
            '.post-content',
            '.entry-content',
            '.article-content',
            'main',
            '.main-content',
            '#content'
        ]
        
        content = ""
        for selector in content_selectors:
            content_elem = soup.select_one(selector)
            if content_elem:
                content = content_elem.get_text(separator=' ', strip=True)
                break
        
        # Fallback to body if no specific content area found
        if not content:
            body = soup.find('body')
            if body:
                content = body.get_text(separator=' ', strip=True)
        
        # Clean up the content
        content = ' '.join(content.split())  # Remove extra whitespace
        return content[:5000]  # Limit content length
    
    def _extract_author(self, soup: BeautifulSoup) -> str:
        """Extract author information"""
        author_selectors = [
            '[rel="author"]',
            '.author',
            '.byline',
            '.post-author',
            '[name="author"]'
        ]
        
        for selector in author_selectors:
            author_elem = soup.select_one(selector)
            if author_elem:
                return author_elem.get_text().strip()
        
        return ""
    
    def _extract_publish_date(self, soup: BeautifulSoup) -> Optional[datetime]:
        """Extract publish date"""
        date_selectors = [
            'time[datetime]',
            '[property="article:published_time"]',
            '.date',
            '.publish-date',
            '.post-date'
        ]
        
        for selector in date_selectors:
            date_elem = soup.select_one(selector)
            if date_elem:
                date_str = date_elem.get('datetime') or date_elem.get('content') or date_elem.get_text()
                try:
                    # Try to parse various date formats
                    return datetime.fromisoformat(date_str.replace('Z', '+00:00'))
                except:
                    continue
        
        return None
    
    def _extract_social_shares(self, soup: BeautifulSoup) -> Dict[str, int]:
        """Extract social sharing counts if available"""
        shares = {}
        
        # Look for common social sharing elements
        share_selectors = {
            'facebook': ['.fb-share-count', '.facebook-count'],
            'twitter': ['.twitter-count', '.tweet-count'],
            'linkedin': ['.linkedin-count'],
            'pinterest': ['.pinterest-count']
        }
        
        for platform, selectors in share_selectors.items():
            for selector in selectors:
                elem = soup.select_one(selector)
                if elem:
                    try:
                        count_text = elem.get_text().strip()
                        count = int(''.join(filter(str.isdigit, count_text)))
                        shares[platform] = count
                    except:
                        continue
        
        return shares
    
    async def scrape_multiple_urls(self, urls: List[str], max_concurrent: int = 5) -> List[ScrapedData]:
        """Scrape multiple URLs concurrently with rate limiting"""
        semaphore = asyncio.Semaphore(max_concurrent)
        
        async def scrape_with_semaphore(url):
            async with semaphore:
                return await self.scrape_url(url)
        
        tasks = [scrape_with_semaphore(url) for url in urls]
        results = await asyncio.gather(*tasks)
        
        # Filter out None results
        return [result for result in results if result is not None]
    
    async def search_and_scrape(self, query: str, num_results: int = 10) -> List[ScrapedData]:
        """Search for content and scrape the results"""
        try:
            # Use DuckDuckGo search (respects robots.txt better than Google)
            search_url = f"https://duckduckgo.com/html/?q={query}"
            
            async with aiohttp.ClientSession() as session:
                async with session.get(search_url, headers=self.session.headers) as response:
                    if response.status != 200:
                        return []
                    
                    html = await response.text()
                    soup = BeautifulSoup(html, 'html.parser')
                    
                    # Extract URLs from search results
                    urls = []
                    for link in soup.select('.result__url')[:num_results]:
                        url = link.get('href')
                        if url and url.startswith('http'):
                            urls.append(url)
                    
                    # Scrape the found URLs
                    return await self.scrape_multiple_urls(urls)
        
        except Exception as e:
            print(f"Error in search and scrape: {str(e)}")
            return []
    
    def get_competitor_analysis(self, domain: str) -> Dict[str, Any]:
        """Basic competitor analysis using publicly available data"""
        try:
            url = f"https://{domain}"
            response = self.session.get(url)
            
            if response.status_code != 200:
                return {}
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic SEO information
            title = soup.find('title').get_text() if soup.find('title') else ""
            meta_desc = soup.find('meta', attrs={'name': 'description'})
            meta_description = meta_desc.get('content') if meta_desc else ""
            
            # Count pages (rough estimate)
            internal_links = set()
            for link in soup.find_all('a', href=True):
                href = link['href']
                if href.startswith('/') or domain in href:
                    internal_links.add(href)
            
            # Check for common technologies
            technologies = []
            if soup.find_all(attrs={'class': re.compile(r'.*react.*', re.I)}):
                technologies.append('React')
            if 'wordpress' in response.text.lower():
                technologies.append('WordPress')
            if 'shopify' in response.text.lower():
                technologies.append('Shopify')
            
            return {
                'domain': domain,
                'title': title,
                'meta_description': meta_description,
                'estimated_pages': len(internal_links),
                'technologies': technologies,
                'analyzed_at': datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            print(f"Error analyzing competitor {domain}: {str(e)}")
            return {}
    
    def extract_trending_topics(self, content_list: List[ScrapedData]) -> Dict[str, Any]:
        """Extract trending topics from scraped content"""
        all_content = ' '.join([data.content for data in content_list])
        
        # Simple keyword extraction (could be enhanced with NLP)
        words = re.findall(r'\b[a-zA-Z]{3,}\b', all_content.lower())
        word_freq = {}
        
        # Common stop words to filter out
        stop_words = {'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can', 'her', 'was', 'one', 'our', 'had', 'but', 'words', 'not', 'what', 'all', 'were', 'they', 'we', 'when', 'your', 'said', 'there', 'each', 'which', 'she', 'how', 'will', 'him', 'been', 'has', 'its', 'now', 'more', 'may', 'who', 'oil', 'sit', 'long', 'down', 'day', 'did', 'get', 'come', 'made', 'way', 'too', 'any', 'old', 'see', 'use'}
        
        for word in words:
            if word not in stop_words and len(word) > 3:
                word_freq[word] = word_freq.get(word, 0) + 1
        
        # Get top trending words
        trending_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:20]
        
        return {
            'trending_topics': [{'word': word, 'frequency': freq} for word, freq in trending_words],
            'total_content_analyzed': len(content_list),
            'total_words_processed': len(words),
            'analysis_date': datetime.utcnow().isoformat()
        }

# Singleton instance
web_scraper = WebScrapingService()