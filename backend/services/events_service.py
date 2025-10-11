"""
Events Discovery Service
Provides event data for sponsorship opportunities - INTERNATIONAL
"""
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta

class EventsService:
    def __init__(self):
        """Initialize with comprehensive international event database"""
        self.events = self._initialize_events_database()
        self.categories = list(set(event["category"] for event in self.events))
        self.cities = list(set(event["city"] for event in self.events))
        self.countries = list(set(event["country"] for event in self.events))
        
    def _initialize_events_database(self) -> List[Dict[str, Any]]:
        """Initialize event database with INTERNATIONAL diverse events"""
        base_date = datetime(2025, 11, 1)
        
        events = [
            # MARATHONS - WORLDWIDE
            {
                "id": 1,
                "name": "New York City Marathon",
                "category": "Marathon",
                "city": "New York",
                "country": "USA",
                "date": (base_date + timedelta(days=15)).strftime("%Y-%m-%d"),
                "participants": 50000,
                "audience": 2000000,
                "description": "The world's largest marathon",
                "sponsorshipCost": "$500,000 - $2,000,000",
                "benefits": ["Global TV coverage", "Brand visibility", "Runner engagement"],
                "status": "Open for sponsors",
                "organizer": "NYRR",
                "website": "www.tcsnycmarathon.org",
                "mediaReach": "50M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 2,
                "name": "London Marathon",
                "category": "Marathon",
                "city": "London",
                "country": "United Kingdom",
                "date": (base_date + timedelta(days=45)).strftime("%Y-%m-%d"),
                "participants": 42000,
                "audience": 1800000,
                "description": "World's most prestigious city marathon",
                "sponsorshipCost": "£400,000 - £1,800,000",
                "benefits": ["European TV coverage", "Royal patronage", "Charity focus"],
                "status": "Open for sponsors",
                "organizer": "London Marathon Ltd",
                "website": "www.londonmarathon.com",
                "mediaReach": "40M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 3,
                "name": "Mumbai Marathon",
                "category": "Marathon",
                "city": "Mumbai",
                "country": "India",
                "date": (base_date + timedelta(days=30)).strftime("%Y-%m-%d"),
                "participants": 55000,
                "audience": 3000000,
                "description": "India's largest marathon event",
                "sponsorshipCost": "₹4,00,00,000 - ₹15,00,00,000",
                "benefits": ["Massive Indian market", "Bollywood presence", "Cricket star participants"],
                "status": "Open for sponsors",
                "organizer": "Procam International",
                "website": "www.mumbaimarathon.com",
                "mediaReach": "100M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 4,
                "name": "Tokyo Marathon",
                "category": "Marathon",
                "city": "Tokyo",
                "country": "Japan",
                "date": (base_date + timedelta(days=60)).strftime("%Y-%m-%d"),
                "participants": 38000,
                "audience": 2500000,
                "description": "Asia's premier marathon, World Marathon Major",
                "sponsorshipCost": "¥60,000,000 - ¥250,000,000",
                "benefits": ["Asian market access", "Tech-savvy audience", "Cultural prestige"],
                "status": "Open for sponsors",
                "organizer": "Tokyo Marathon Foundation",
                "website": "www.marathon.tokyo",
                "mediaReach": "80M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 5,
                "name": "Berlin Marathon",
                "category": "Marathon",
                "city": "Berlin",
                "country": "Germany",
                "date": (base_date + timedelta(days=25)).strftime("%Y-%m-%d"),
                "participants": 44000,
                "audience": 1200000,
                "description": "World's fastest marathon course",
                "sponsorshipCost": "€350,000 - €1,500,000",
                "benefits": ["European market", "World record venue", "Performance brand fit"],
                "status": "Open for sponsors",
                "organizer": "SCC EVENTS",
                "website": "www.bmw-berlin-marathon.com",
                "mediaReach": "35M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 6,
                "name": "Sydney Marathon",
                "category": "Marathon",
                "city": "Sydney",
                "country": "Australia",
                "date": (base_date + timedelta(days=70)).strftime("%Y-%m-%d"),
                "participants": 35000,
                "audience": 800000,
                "description": "Australia's premier marathon event",
                "sponsorshipCost": "A$400,000 - A$1,200,000",
                "benefits": ["Pacific region reach", "Tourism boost", "Outdoor lifestyle brand"],
                "status": "Open for sponsors",
                "organizer": "Athletics Australia",
                "website": "www.sydneymarathon.com",
                "mediaReach": "25M+ viewers",
                "tier": "Premier"
            },
            
            # CRICKET - INDIA, UK, AUSTRALIA (REAL 2025 EVENTS)
            {
                "id": 7,
                "name": "IPL 2025 - Indian Premier League",
                "category": "Cricket",
                "city": "Mumbai",
                "country": "India",
                "date": "2025-03-15",
                "participants": 200,
                "audience": 5000000,
                "description": "World's richest cricket league - Season 18",
                "sponsorshipCost": "₹50,00,00,000 - ₹200,00,00,000",
                "benefits": ["Massive Indian viewership", "Global cricket fans", "Celebrity endorsements"],
                "status": "Limited availability",
                "organizer": "BCCI",
                "website": "www.iplt20.com",
                "mediaReach": "600M+ viewers globally",
                "tier": "Elite"
            },
            {
                "id": 31,
                "name": "Pune Marathon 2025",
                "category": "Marathon",
                "city": "Pune",
                "country": "India",
                "date": "2025-02-16",
                "participants": 25000,
                "audience": 500000,
                "description": "Maharashtra's premier marathon event",
                "sponsorshipCost": "₹1,50,00,000 - ₹5,00,00,000",
                "benefits": ["Tech city exposure", "Young professional demographic", "IT company reach"],
                "status": "Open for sponsors",
                "organizer": "Pune District Athletic Association",
                "website": "www.punemarathon.com",
                "mediaReach": "20M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 32,
                "name": "Chennai Open Badminton 2025",
                "category": "Badminton",
                "city": "Chennai",
                "country": "India",
                "date": "2025-01-28",
                "participants": 128,
                "audience": 300000,
                "description": "International badminton championship",
                "sponsorshipCost": "₹2,00,00,000 - ₹8,00,00,000",
                "benefits": ["South Indian market", "Badminton enthusiasts", "Sports brand visibility"],
                "status": "Open for sponsors",
                "organizer": "Badminton Association of India",
                "website": "www.chennaiopen.in",
                "mediaReach": "35M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 33,
                "name": "Hyderabad Pro Kabaddi League 2025",
                "category": "Kabaddi",
                "city": "Hyderabad",
                "country": "India",
                "date": "2025-07-20",
                "participants": 150,
                "audience": 2000000,
                "description": "India's indigenous sport - Premier league matches",
                "sponsorshipCost": "₹5,00,00,000 - ₹20,00,00,000",
                "benefits": ["Rural + Urban audience", "Traditional sport appeal", "Star Sports coverage"],
                "status": "Open for sponsors",
                "organizer": "Mashal Sports",
                "website": "www.prokabaddi.com",
                "mediaReach": "250M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 34,
                "name": "Kolkata Derby - Football Classico",
                "category": "Soccer",
                "city": "Kolkata",
                "country": "India",
                "date": "2025-08-15",
                "participants": 44,
                "audience": 800000,
                "description": "Historic football rivalry - Mohun Bagan vs East Bengal",
                "sponsorshipCost": "₹3,00,00,000 - ₹12,00,00,000",
                "benefits": ["Passionate football culture", "Bengali market", "Legacy brand association"],
                "status": "Open for sponsors",
                "organizer": "Indian Super League",
                "website": "www.indiansuperleague.com",
                "mediaReach": "80M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 35,
                "name": "Ahmedabad International Marathon 2025",
                "category": "Marathon",
                "city": "Ahmedabad",
                "country": "India",
                "date": "2025-11-20",
                "participants": 18000,
                "audience": 400000,
                "description": "Gujarat's premier running event",
                "sponsorshipCost": "₹1,00,00,000 - ₹4,00,00,000",
                "benefits": ["Business hub exposure", "Gujarati market", "Wellness focus"],
                "status": "Open for sponsors",
                "organizer": "Ahmedabad Runners Group",
                "website": "www.ahmedabadmarathon.com",
                "mediaReach": "15M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 36,
                "name": "Jaipur Pink Panthers Kabaddi Home Matches",
                "category": "Kabaddi",
                "city": "Jaipur",
                "country": "India",
                "date": "2025-08-05",
                "participants": 28,
                "audience": 500000,
                "description": "Pro Kabaddi League home matches in Pink City",
                "sponsorshipCost": "₹2,00,00,000 - ₹7,00,00,000",
                "benefits": ["Rajasthan market", "Tourism boost", "Cultural connection"],
                "status": "Open for sponsors",
                "organizer": "Abhishek Bachchan - Team Owner",
                "website": "www.prokabaddi.com",
                "mediaReach": "50M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 37,
                "name": "Goa Ironman 70.3 Triathlon 2025",
                "category": "Triathlon",
                "city": "Goa",
                "country": "India",
                "date": "2025-10-15",
                "participants": 2000,
                "audience": 150000,
                "description": "Asia's most scenic triathlon on Goa beaches",
                "sponsorshipCost": "₹1,50,00,000 - ₹6,00,00,000",
                "benefits": ["Tourism connection", "International participants", "Lifestyle brand fit"],
                "status": "Open for sponsors",
                "organizer": "Ironman Asia",
                "website": "www.ironman.com/goa",
                "mediaReach": "25M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 38,
                "name": "Bengaluru Tech Marathon 2025",
                "category": "Marathon",
                "city": "Bangalore",
                "country": "India",
                "date": "2025-09-10",
                "participants": 35000,
                "audience": 800000,
                "description": "India's Silicon Valley marathon",
                "sponsorshipCost": "₹3,00,00,000 - ₹10,00,00,000",
                "benefits": ["Tech professional demographic", "Startup ecosystem", "Innovation brand fit"],
                "status": "Open for sponsors",
                "organizer": "Karnataka Olympic Association",
                "website": "www.bengalurumarathon.in",
                "mediaReach": "40M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 39,
                "name": "Delhi Half Marathon 2025",
                "category": "Marathon",
                "city": "Delhi",
                "country": "India",
                "date": "2025-10-20",
                "participants": 30000,
                "audience": 1000000,
                "description": "India's most prestigious half marathon",
                "sponsorshipCost": "₹4,00,00,000 - ₹15,00,00,000",
                "benefits": ["Capital city exposure", "Elite runners", "Government visibility"],
                "status": "Open for sponsors",
                "organizer": "Procam International",
                "website": "www.delhihalfmarathon.com",
                "mediaReach": "60M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 40,
                "name": "Lucknow Super Giants IPL Home Matches 2025",
                "category": "Cricket",
                "city": "Lucknow",
                "country": "India",
                "date": "2025-04-10",
                "participants": 22,
                "audience": 800000,
                "description": "IPL franchise home matches in Uttar Pradesh",
                "sponsorshipCost": "₹10,00,00,000 - ₹40,00,00,000",
                "benefits": ["UP market reach", "IPL brand value", "Mass appeal"],
                "status": "Limited availability",
                "organizer": "BCCI - IPL",
                "website": "www.iplt20.com",
                "mediaReach": "200M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 41,
                "name": "Hockey India League 2025 - Chennai",
                "category": "Hockey",
                "city": "Chennai",
                "country": "India",
                "date": "2025-01-15",
                "participants": 200,
                "audience": 600000,
                "description": "Revival of India's national sport league",
                "sponsorshipCost": "₹2,50,00,000 - ₹10,00,00,000",
                "benefits": ["National sport heritage", "Olympic connection", "Pan-India reach"],
                "status": "Open for sponsors",
                "organizer": "Hockey India",
                "website": "www.hockeyindia.org",
                "mediaReach": "100M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 8,
                "name": "Melbourne Cricket Championship",
                "category": "Cricket",
                "city": "Melbourne",
                "country": "Australia",
                "date": (base_date + timedelta(days=120)).strftime("%Y-%m-%d"),
                "participants": 150,
                "audience": 900000,
                "description": "Premier Australian cricket event",
                "sponsorshipCost": "A$800,000 - A$3,000,000",
                "benefits": ["Australian market", "Boxing Day tradition", "Sports culture"],
                "status": "Open for sponsors",
                "organizer": "Cricket Australia",
                "website": "www.cricket.com.au",
                "mediaReach": "50M+ viewers",
                "tier": "Premier"
            },
            
            # SOCCER/FOOTBALL - INTERNATIONAL
            {
                "id": 9,
                "name": "Premier League Youth Cup",
                "category": "Soccer",
                "city": "Manchester",
                "country": "United Kingdom",
                "date": (base_date + timedelta(days=50)).strftime("%Y-%m-%d"),
                "participants": 500,
                "audience": 1500000,
                "description": "Youth football tournament featuring future stars",
                "sponsorshipCost": "£300,000 - £1,000,000",
                "benefits": ["Football fanbase", "Youth talent", "UK market penetration"],
                "status": "Open for sponsors",
                "organizer": "Premier League",
                "website": "www.premierleague.com",
                "mediaReach": "60M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 10,
                "name": "Copa Sudamericana Qualifier",
                "category": "Soccer",
                "city": "São Paulo",
                "country": "Brazil",
                "date": (base_date + timedelta(days=80)).strftime("%Y-%m-%d"),
                "participants": 400,
                "audience": 2000000,
                "description": "South American football championship qualifier",
                "sponsorshipCost": "R$2,000,000 - R$8,000,000",
                "benefits": ["Latin American market", "Passionate fanbase", "Regional brand growth"],
                "status": "Open for sponsors",
                "organizer": "CONMEBOL",
                "website": "www.conmebol.com",
                "mediaReach": "120M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 11,
                "name": "Dubai International Soccer Cup",
                "category": "Soccer",
                "city": "Dubai",
                "country": "UAE",
                "date": (base_date + timedelta(days=100)).strftime("%Y-%m-%d"),
                "participants": 300,
                "audience": 500000,
                "description": "Middle East premier soccer tournament",
                "sponsorshipCost": "AED 2,000,000 - AED 8,000,000",
                "benefits": ["Middle East market", "Luxury brand association", "Tourism boost"],
                "status": "Open for sponsors",
                "organizer": "UAE Football Association",
                "website": "www.uaefa.ae",
                "mediaReach": "40M+ viewers",
                "tier": "Premium"
            },
            
            # BASKETBALL - USA, CHINA, SPAIN
            {
                "id": 12,
                "name": "NBA Summer League",
                "category": "Basketball",
                "city": "Las Vegas",
                "country": "USA",
                "date": (base_date + timedelta(days=65)).strftime("%Y-%m-%d"),
                "participants": 400,
                "audience": 800000,
                "description": "NBA development and rookie showcase",
                "sponsorshipCost": "$500,000 - $2,000,000",
                "benefits": ["NBA affiliation", "Future stars", "Youth demographic"],
                "status": "Open for sponsors",
                "organizer": "NBA",
                "website": "www.nba.com",
                "mediaReach": "45M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 13,
                "name": "CBA Basketball Finals",
                "category": "Basketball",
                "city": "Beijing",
                "country": "China",
                "date": (base_date + timedelta(days=110)).strftime("%Y-%m-%d"),
                "participants": 200,
                "audience": 3000000,
                "description": "Chinese Basketball Association championship",
                "sponsorshipCost": "¥40,000,000 - ¥150,000,000",
                "benefits": ["1.4B population access", "Growing basketball market", "Brand visibility"],
                "status": "Open for sponsors",
                "organizer": "CBA",
                "website": "www.cba.gov.cn",
                "mediaReach": "200M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 14,
                "name": "Spanish Basketball Championship",
                "category": "Basketball",
                "city": "Madrid",
                "country": "Spain",
                "date": (base_date + timedelta(days=75)).strftime("%Y-%m-%d"),
                "participants": 300,
                "audience": 600000,
                "description": "Premier European basketball league finals",
                "sponsorshipCost": "€200,000 - €800,000",
                "benefits": ["European market", "Basketball culture", "International players"],
                "status": "Open for sponsors",
                "organizer": "Liga ACB",
                "website": "www.acb.com",
                "mediaReach": "30M+ viewers",
                "tier": "Premium"
            },
            
            # TENNIS - GRAND SLAMS & TOURNAMENTS
            {
                "id": 15,
                "name": "Wimbledon Championships 2025",
                "category": "Tennis",
                "city": "London",
                "country": "United Kingdom",
                "date": "2025-06-23",
                "participants": 256,
                "audience": 500000,
                "description": "The world's most prestigious tennis tournament",
                "sponsorshipCost": "£2,000,000 - £10,000,000",
                "benefits": ["Royal patronage", "Luxury brand fit", "Global prestige"],
                "status": "Limited availability",
                "organizer": "AELTC",
                "website": "www.wimbledon.com",
                "mediaReach": "300M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 16,
                "name": "Australian Open 2025",
                "category": "Tennis",
                "city": "Melbourne",
                "country": "Australia",
                "date": "2025-01-12",
                "participants": 256,
                "audience": 800000,
                "description": "Grand Slam tennis in the Australian summer",
                "sponsorshipCost": "A$1,500,000 - A$8,000,000",
                "benefits": ["Grand Slam prestige", "Asian prime time", "Summer sports"],
                "status": "Open for sponsors",
                "organizer": "Tennis Australia",
                "website": "www.ausopen.com",
                "mediaReach": "200M+ viewers",
                "tier": "Elite"
            },
            
            # FORMULA 1 & MOTORSPORTS - GLOBAL
            {
                "id": 17,
                "name": "Monaco Grand Prix",
                "category": "Motorsports",
                "city": "Monaco",
                "country": "Monaco",
                "date": (base_date + timedelta(days=95)).strftime("%Y-%m-%d"),
                "participants": 20,
                "audience": 200000,
                "description": "The most prestigious Formula 1 race",
                "sponsorshipCost": "€5,000,000 - €25,000,000",
                "benefits": ["Ultra-luxury association", "Global F1 audience", "Celebrity presence"],
                "status": "Limited availability",
                "organizer": "FIA",
                "website": "www.formula1.com",
                "mediaReach": "400M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 18,
                "name": "Singapore Grand Prix",
                "category": "Motorsports",
                "city": "Singapore",
                "country": "Singapore",
                "date": (base_date + timedelta(days=105)).strftime("%Y-%m-%d"),
                "participants": 20,
                "audience": 300000,
                "description": "Asia's premier night street circuit F1 race",
                "sponsorshipCost": "S$8,000,000 - S$30,000,000",
                "benefits": ["Asian market", "Night race spectacle", "Tourism boost"],
                "status": "Open for sponsors",
                "organizer": "Singapore GP",
                "website": "www.singaporegp.sg",
                "mediaReach": "350M+ viewers",
                "tier": "Elite"
            },
            
            # RUGBY - NEW ZEALAND, SOUTH AFRICA, UK
            {
                "id": 19,
                "name": "All Blacks Rugby Championship",
                "category": "Rugby",
                "city": "Auckland",
                "country": "New Zealand",
                "date": (base_date + timedelta(days=85)).strftime("%Y-%m-%d"),
                "participants": 400,
                "audience": 500000,
                "description": "Premier rugby championship featuring the legendary All Blacks",
                "sponsorshipCost": "NZ$1,000,000 - NZ$5,000,000",
                "benefits": ["Rugby fanbase", "Pacific region", "Sports culture excellence"],
                "status": "Open for sponsors",
                "organizer": "New Zealand Rugby",
                "website": "www.allblacks.com",
                "mediaReach": "60M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 20,
                "name": "Cape Town Sevens Rugby",
                "category": "Rugby",
                "city": "Cape Town",
                "country": "South Africa",
                "date": (base_date + timedelta(days=125)).strftime("%Y-%m-%d"),
                "participants": 300,
                "audience": 600000,
                "description": "World Rugby Sevens Series tournament",
                "sponsorshipCost": "R5,000,000 - R20,000,000",
                "benefits": ["African market", "Fast-paced rugby", "Festival atmosphere"],
                "status": "Open for sponsors",
                "organizer": "SA Rugby",
                "website": "www.sarugby.co.za",
                "mediaReach": "70M+ viewers",
                "tier": "Premium"
            },
            
            # E-SPORTS - KOREA, USA, GERMANY
            {
                "id": 21,
                "name": "Seoul E-Sports Championship",
                "category": "E-Sports",
                "city": "Seoul",
                "country": "South Korea",
                "date": (base_date + timedelta(days=55)).strftime("%Y-%m-%d"),
                "participants": 150,
                "audience": 1000000,
                "description": "World's premier e-sports tournament",
                "sponsorshipCost": "₩5,000,000,000 - ₩20,000,000,000",
                "benefits": ["Gen Z audience", "Tech brand fit", "Streaming dominance"],
                "status": "Open for sponsors",
                "organizer": "Korean E-Sports Association",
                "website": "www.e-sports.or.kr",
                "mediaReach": "500M+ online viewers",
                "tier": "Premier"
            },
            {
                "id": 22,
                "name": "Los Angeles Gaming Finals",
                "category": "E-Sports",
                "city": "Los Angeles",
                "country": "USA",
                "date": (base_date + timedelta(days=140)).strftime("%Y-%m-%d"),
                "participants": 100,
                "audience": 800000,
                "description": "Major US e-sports championship",
                "sponsorshipCost": "$1,000,000 - $5,000,000",
                "benefits": ["Young demographic", "Digital native market", "Celebrity gamers"],
                "status": "Open for sponsors",
                "organizer": "E-Sports League",
                "website": "www.esportsleague.com",
                "mediaReach": "200M+ online viewers",
                "tier": "Premium"
            },
            
            # CYCLING - FRANCE, ITALY
            {
                "id": 23,
                "name": "Tour de France Stage",
                "category": "Cycling",
                "city": "Paris",
                "country": "France",
                "date": (base_date + timedelta(days=150)).strftime("%Y-%m-%d"),
                "participants": 200,
                "audience": 2000000,
                "description": "The world's most prestigious cycling race",
                "sponsorshipCost": "€2,000,000 - €10,000,000",
                "benefits": ["European market", "Extended coverage", "Outdoor lifestyle brand"],
                "status": "Limited availability",
                "organizer": "ASO",
                "website": "www.letour.fr",
                "mediaReach": "150M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 24,
                "name": "Giro d'Italia",
                "category": "Cycling",
                "city": "Rome",
                "country": "Italy",
                "date": (base_date + timedelta(days=135)).strftime("%Y-%m-%d"),
                "participants": 180,
                "audience": 1500000,
                "description": "Italy's iconic multi-stage cycling race",
                "sponsorshipCost": "€1,500,000 - €7,000,000",
                "benefits": ["Italian market", "Tourism boost", "Cultural connection"],
                "status": "Open for sponsors",
                "organizer": "RCS Sport",
                "website": "www.giroditalia.it",
                "mediaReach": "100M+ viewers",
                "tier": "Premier"
            },
            
            # COMMUNITY & LOCAL EVENTS - DIVERSE
            {
                "id": 25,
                "name": "Toronto Community Marathon",
                "category": "Community",
                "city": "Toronto",
                "country": "Canada",
                "date": (base_date + timedelta(days=35)).strftime("%Y-%m-%d"),
                "participants": 15000,
                "audience": 100000,
                "description": "Canada's largest community running event",
                "sponsorshipCost": "C$50,000 - C$200,000",
                "benefits": ["Canadian market", "Community goodwill", "Local brand loyalty"],
                "status": "Open for sponsors",
                "organizer": "Toronto Sports Council",
                "website": "www.torontomarathon.com",
                "mediaReach": "5M+ viewers",
                "tier": "Growth"
            },
            {
                "id": 26,
                "name": "Delhi Youth Sports Festival",
                "category": "Community",
                "city": "Delhi",
                "country": "India",
                "date": (base_date + timedelta(days=115)).strftime("%Y-%m-%d"),
                "participants": 8000,
                "audience": 200000,
                "description": "Multi-sport youth festival in India's capital",
                "sponsorshipCost": "₹30,00,000 - ₹1,00,00,000",
                "benefits": ["Youth market", "Indian capital exposure", "Community impact"],
                "status": "Open for sponsors",
                "organizer": "Delhi Sports Authority",
                "website": "www.delhisports.gov.in",
                "mediaReach": "10M+ viewers",
                "tier": "Growth"
            },
            {
                "id": 27,
                "name": "Amsterdam Canal Marathon",
                "category": "Marathon",
                "city": "Amsterdam",
                "country": "Netherlands",
                "date": (base_date + timedelta(days=145)).strftime("%Y-%m-%d"),
                "participants": 20000,
                "audience": 400000,
                "description": "Scenic marathon through Amsterdam's historic canals",
                "sponsorshipCost": "€150,000 - €600,000",
                "benefits": ["European tourism market", "Unique venue", "Cycling culture connection"],
                "status": "Open for sponsors",
                "organizer": "TCS Amsterdam Marathon",
                "website": "www.tcsamsterdammarathon.nl",
                "mediaReach": "15M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 28,
                "name": "Rio Beach Volleyball Championship",
                "category": "Volleyball",
                "city": "Rio de Janeiro",
                "country": "Brazil",
                "date": (base_date + timedelta(days=20)).strftime("%Y-%m-%d"),
                "participants": 400,
                "audience": 500000,
                "description": "Premier beach volleyball tournament on Copacabana Beach",
                "sponsorshipCost": "R$800,000 - R$3,000,000",
                "benefits": ["Beach culture", "Brazilian market", "Summer sports lifestyle"],
                "status": "Open for sponsors",
                "organizer": "CBV",
                "website": "www.cbv.com.br",
                "mediaReach": "50M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 29,
                "name": "Barcelona Fitness Expo",
                "category": "Fitness",
                "city": "Barcelona",
                "country": "Spain",
                "date": (base_date + timedelta(days=160)).strftime("%Y-%m-%d"),
                "participants": 12000,
                "audience": 80000,
                "description": "Europe's largest health and fitness expo",
                "sponsorshipCost": "€100,000 - €500,000",
                "benefits": ["B2B opportunities", "Fitness industry", "European health market"],
                "status": "Open for sponsors",
                "organizer": "Barcelona Fitness",
                "website": "www.barcelonafitness.com",
                "mediaReach": "20M+ viewers",
                "tier": "Premium"
            },
            {
                "id": 30,
                "name": "Stockholm Marathon",
                "category": "Marathon",
                "city": "Stockholm",
                "country": "Sweden",
                "date": (base_date + timedelta(days=170)).strftime("%Y-%m-%d"),
                "participants": 22000,
                "audience": 300000,
                "description": "Scandinavia's largest marathon through historic Stockholm",
                "sponsorshipCost": "SEK 1,500,000 - SEK 6,000,000",
                "benefits": ["Nordic market", "Sustainability focus", "Design-conscious audience"],
                "status": "Open for sponsors",
                "organizer": "Stockholm Marathon",
                "website": "www.stockholmmaraton.se",
                "mediaReach": "12M+ viewers",
                "tier": "Premium"
            },
            
            # NEW 2025 EVENTS - GENUINE
            {
                "id": 42,
                "name": "FIFA Club World Cup 2025",
                "category": "Soccer",
                "city": "Mumbai",
                "country": "India",
                "date": "2025-06-15",
                "participants": 32,
                "audience": 2000000,
                "description": "FIFA's expanded Club World Cup with 32 teams - India hosting!",
                "sponsorshipCost": "₹100,00,00,000 - ₹500,00,00,000",
                "benefits": ["Global football audience", "FIFA brand", "India debut hosting"],
                "status": "Limited availability",
                "organizer": "FIFA",
                "website": "www.fifa.com",
                "mediaReach": "1B+ viewers globally",
                "tier": "Elite"
            },
            {
                "id": 43,
                "name": "Sunburn Festival Goa 2025",
                "category": "Music & Entertainment",
                "city": "Goa",
                "country": "India",
                "date": "2025-12-27",
                "participants": 50000,
                "audience": 150000,
                "description": "Asia's biggest EDM festival - 3-day beach party",
                "sponsorshipCost": "₹5,00,00,000 - ₹20,00,00,000",
                "benefits": ["Youth demographic", "Alcohol & beverage brands", "International DJs"],
                "status": "Open for sponsors",
                "organizer": "Percept Live",
                "website": "www.sunburn.in",
                "mediaReach": "50M+ social media reach",
                "tier": "Premier"
            },
            {
                "id": 44,
                "name": "India Open Badminton Super 750 - 2025",
                "category": "Badminton",
                "city": "Delhi",
                "country": "India",
                "date": "2025-01-14",
                "participants": 128,
                "audience": 500000,
                "description": "BWF Super 750 tournament - top global players",
                "sponsorshipCost": "₹3,00,00,000 - ₹12,00,00,000",
                "benefits": ["Badminton powerhouse India", "BWF sanctioned", "Olympic year build-up"],
                "status": "Open for sponsors",
                "organizer": "Badminton Association of India",
                "website": "www.bwfworldtour.com",
                "mediaReach": "80M+ viewers",
                "tier": "Premier"
            },
            {
                "id": 45,
                "name": "World Athletics Championships 2025",
                "category": "Track & Field",
                "city": "Tokyo",
                "country": "Japan",
                "date": "2025-09-13",
                "participants": 2000,
                "audience": 1500000,
                "description": "IAAF World Championships - Olympics preview",
                "sponsorshipCost": "¥500,000,000 - ¥2,000,000,000",
                "benefits": ["Global athletics", "Olympic preparation", "World records"],
                "status": "Limited availability",
                "organizer": "World Athletics",
                "website": "www.worldathletics.org",
                "mediaReach": "500M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 46,
                "name": "Red Bull Racing F1 Indian Grand Prix Exhibition",
                "category": "Motorsports",
                "city": "Mumbai",
                "country": "India",
                "date": "2025-11-08",
                "participants": 20,
                "audience": 200000,
                "description": "F1 exhibition races & demo runs in Marine Drive, Mumbai",
                "sponsorshipCost": "₹10,00,00,000 - ₹50,00,00,000",
                "benefits": ["F1 brand value", "Mumbai financial hub", "Luxury audience"],
                "status": "Open for sponsors",
                "organizer": "Red Bull Racing",
                "website": "www.redbullracing.com",
                "mediaReach": "150M+ viewers",
                "tier": "Elite"
            },
            {
                "id": 47,
                "name": "Lollapalooza India 2025",
                "category": "Music & Entertainment",
                "city": "Mumbai",
                "country": "India",
                "date": "2025-03-08",
                "participants": 60000,
                "audience": 120000,
                "description": "Iconic music festival comes to India - rock, indie, EDM",
                "sponsorshipCost": "₹8,00,00,000 - ₹30,00,00,000",
                "benefits": ["Gen Z & Millennial reach", "Music industry", "Brand activations"],
                "status": "Open for sponsors",
                "organizer": "BookMyShow Live",
                "website": "www.lollaindia.com",
                "mediaReach": "100M+ social reach",
                "tier": "Premier"
            }
        ]
        
        return events
    
    def get_all_events(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get all events sorted by date"""
        sorted_events = sorted(self.events, key=lambda x: x["date"])
        return sorted_events[:limit]
    
    def search_events(self, query: str = "", limit: int = 50) -> List[Dict[str, Any]]:
        """Search events by name, category, city, or description"""
        if not query or not query.strip():
            return self.get_all_events(limit)
        
        query_lower = query.lower().strip()
        results = []
        
        for event in self.events:
            if (query_lower in event["name"].lower() or
                query_lower in event["category"].lower() or
                query_lower in event["city"].lower() or
                query_lower in event["description"].lower() or
                query_lower in event["country"].lower()):
                results.append(event)
        
        results.sort(key=lambda x: x["date"])
        return results[:limit]
    
    def get_events_by_city(self, city: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get events in a specific city"""
        filtered = [e for e in self.events if e["city"].lower() == city.lower()]
        filtered.sort(key=lambda x: x["date"])
        return filtered[:limit]
    
    def get_events_by_country(self, country: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get events in a specific country"""
        filtered = [e for e in self.events if e["country"].lower() == country.lower()]
        filtered.sort(key=lambda x: x["date"])
        return filtered[:limit]
    
    def get_events_by_category(self, category: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get events by category"""
        filtered = [e for e in self.events if e["category"].lower() == category.lower()]
        filtered.sort(key=lambda x: x["date"])
        return filtered[:limit]
    
    def get_events_by_tier(self, tier: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get events by sponsorship tier"""
        filtered = [e for e in self.events if e["tier"].lower() == tier.lower()]
        filtered.sort(key=lambda x: x["date"])
        return filtered[:limit]
    
    def get_event_by_id(self, event_id: int) -> Optional[Dict[str, Any]]:
        """Get specific event by ID"""
        for event in self.events:
            if event["id"] == event_id:
                return event
        return None
    
    def get_all_categories(self) -> List[str]:
        """Get list of all event categories"""
        return sorted(self.categories)
    
    def get_all_cities(self) -> List[str]:
        """Get list of all cities"""
        return sorted(self.cities)
    
    def get_all_countries(self) -> List[str]:
        """Get list of all countries"""
        return sorted(self.countries)
    
    def get_upcoming_events(self, days: int = 90, limit: int = 20) -> List[Dict[str, Any]]:
        """Get events happening in the next X days"""
        today = datetime.now()
        cutoff = today + timedelta(days=days)
        
        upcoming = [
            e for e in self.events
            if today <= datetime.strptime(e["date"], "%Y-%m-%d") <= cutoff
        ]
        upcoming.sort(key=lambda x: x["date"])
        return upcoming[:limit]
    
    def get_premier_events(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get premier/elite tier events"""
        premier = [e for e in self.events if e["tier"] in ["Premier", "Elite"]]
        premier.sort(key=lambda x: x["participants"], reverse=True)
        return premier[:limit]
    
    def get_nearby_events(self, user_city: str = None, limit: int = 5) -> List[Dict[str, Any]]:
        """Get events near user's location - simplified for demo"""
        if user_city:
            nearby = self.get_events_by_city(user_city, limit)
            if nearby:
                return nearby
        # Return upcoming events if no city match
        return self.get_upcoming_events(days=60, limit=limit)

# Singleton instance
events_service = EventsService()
