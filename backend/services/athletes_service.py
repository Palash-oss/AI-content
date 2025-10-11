"""
Athletes Service
Provides athlete data for sponsorship partnerships
"""
from typing import List, Dict, Any, Optional

class AthletesService:
    def __init__(self):
        """Initialize with comprehensive athlete database"""
        self.athletes = self._initialize_athletes_database()
        self.sports = list(set(athlete["sport"] for athlete in self.athletes))
        self.cities = list(set(athlete["city"] for athlete in self.athletes))
        self.countries = list(set(athlete["country"] for athlete in self.athletes))
        
    def _initialize_athletes_database(self) -> List[Dict[str, Any]]:
        """Initialize athlete database with diverse profiles"""
        athletes = [
            # Marathon Runners - USA
            {
                "id": 1,
                "name": "Sarah Mitchell",
                "sport": "Marathon Running",
                "city": "New York",
                "country": "USA",
                "age": 28,
                "achievements": ["NYC Marathon Winner 2024", "Boston Marathon Top 3", "Olympic Trials Qualifier"],
                "socialMedia": {"instagram": "850K", "twitter": "420K", "tiktok": "1.2M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$50,000 - $150,000/year",
                "specialties": ["Long distance", "Endurance", "Speed training"],
                "brandFit": ["Athletic wear", "Nutrition", "Wellness"],
                "tier": "Elite"
            },
            {
                "id": 2,
                "name": "Marcus Johnson",
                "sport": "Marathon Running",
                "city": "Chicago",
                "country": "USA",
                "age": 32,
                "achievements": ["Chicago Marathon Champion", "World Marathon Record Holder", "3x Olympian"],
                "socialMedia": {"instagram": "1.5M", "twitter": "890K", "youtube": "500K"},
                "sponsorshipStatus": "Limited availability",
                "partnershipCost": "$200,000 - $500,000/year",
                "specialties": ["Marathon", "Track", "Coaching"],
                "brandFit": ["Premium sportswear", "Energy drinks", "Technology"],
                "tier": "Premier"
            },
            
            # Basketball Players - USA
            {
                "id": 3,
                "name": "DeAndre Williams",
                "sport": "Basketball",
                "city": "Los Angeles",
                "country": "USA",
                "age": 24,
                "achievements": ["NBA Draft 2023", "College All-American", "Street Ball Legend"],
                "socialMedia": {"instagram": "2.3M", "twitter": "1.1M", "tiktok": "3.5M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$100,000 - $300,000/year",
                "specialties": ["Urban basketball", "Youth mentorship", "Social media"],
                "brandFit": ["Sneakers", "Urban wear", "Gaming"],
                "tier": "Rising Star"
            },
            {
                "id": 4,
                "name": "Jasmine Carter",
                "sport": "Basketball",
                "city": "Miami",
                "country": "USA",
                "age": 26,
                "achievements": ["WNBA All-Star", "NCAA Champion", "Olympic Gold Medalist"],
                "socialMedia": {"instagram": "1.8M", "twitter": "950K", "youtube": "600K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$150,000 - $400,000/year",
                "specialties": ["Women's basketball", "Youth development", "Leadership"],
                "brandFit": ["Women's sportswear", "Empowerment brands", "Health"],
                "tier": "Elite"
            },
            
            # Soccer Players - International
            {
                "id": 5,
                "name": "Diego Rodriguez",
                "sport": "Soccer",
                "city": "Houston",
                "country": "USA",
                "age": 22,
                "achievements": ["MLS Rising Star", "US Youth National Team", "Golden Boot Winner"],
                "socialMedia": {"instagram": "900K", "twitter": "450K", "tiktok": "1.5M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$75,000 - $200,000/year",
                "specialties": ["Youth soccer", "Latino community", "Technical skills"],
                "brandFit": ["Soccer gear", "Latino brands", "Youth products"],
                "tier": "Rising Star"
            },
            {
                "id": 6,
                "name": "Emma Thompson",
                "sport": "Soccer",
                "city": "Seattle",
                "country": "USA",
                "age": 29,
                "achievements": ["NWSL Champion", "World Cup Participant", "Team Captain"],
                "socialMedia": {"instagram": "1.2M", "twitter": "680K", "facebook": "400K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$100,000 - $250,000/year",
                "specialties": ["Women's soccer", "Leadership", "Advocacy"],
                "brandFit": ["Women's sports", "Equality brands", "Athletic wear"],
                "tier": "Elite"
            },
            
            # Tennis Players
            {
                "id": 7,
                "name": "Alexandra Petrov",
                "sport": "Tennis",
                "city": "New York",
                "country": "USA",
                "age": 25,
                "achievements": ["Grand Slam Semi-finalist", "Top 20 WTA", "Olympic Medalist"],
                "socialMedia": {"instagram": "2.1M", "twitter": "890K", "facebook": "650K"},
                "sponsorshipStatus": "Limited availability",
                "partnershipCost": "$250,000 - $600,000/year",
                "specialties": ["Professional tennis", "Luxury lifestyle", "Fashion"],
                "brandFit": ["Luxury brands", "Tennis equipment", "Fashion"],
                "tier": "Premier"
            },
            {
                "id": 8,
                "name": "Tyler Brooks",
                "sport": "Tennis",
                "city": "Atlanta",
                "country": "USA",
                "age": 27,
                "achievements": ["ATP Tour Winner", "Davis Cup Player", "College Champion"],
                "socialMedia": {"instagram": "750K", "twitter": "420K", "youtube": "300K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$80,000 - $200,000/year",
                "specialties": ["Grassroots tennis", "Youth coaching", "Regional events"],
                "brandFit": ["Tennis gear", "Regional brands", "Coaching platforms"],
                "tier": "Professional"
            },
            
            # Extreme Sports Athletes
            {
                "id": 9,
                "name": "Jake Morrison",
                "sport": "Skateboarding",
                "city": "San Diego",
                "country": "USA",
                "age": 23,
                "achievements": ["X Games Gold", "Street League Champion", "YouTube Sensation"],
                "socialMedia": {"instagram": "3.2M", "youtube": "2.5M", "tiktok": "5.1M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$150,000 - $400,000/year",
                "specialties": ["Skateboarding", "Content creation", "Youth culture"],
                "brandFit": ["Action sports", "Energy drinks", "Tech brands"],
                "tier": "Premier"
            },
            {
                "id": 10,
                "name": "Chloe Martinez",
                "sport": "Snowboarding",
                "city": "Denver",
                "country": "USA",
                "age": 21,
                "achievements": ["Olympic Bronze", "X Games Medalist", "Rising Star"],
                "socialMedia": {"instagram": "1.4M", "tiktok": "2.8M", "youtube": "800K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$100,000 - $250,000/year",
                "specialties": ["Snowboarding", "Adventure", "Women's sports"],
                "brandFit": ["Outdoor gear", "Adventure brands", "Women's empowerment"],
                "tier": "Rising Star"
            },
            
            # Track & Field Athletes
            {
                "id": 11,
                "name": "Michael Foster",
                "sport": "Track & Field",
                "city": "Eugene",
                "country": "USA",
                "age": 26,
                "achievements": ["100m Olympic Gold", "World Record Holder", "Diamond League Champion"],
                "socialMedia": {"instagram": "2.8M", "twitter": "1.5M", "facebook": "900K"},
                "sponsorshipStatus": "Limited availability",
                "partnershipCost": "$500,000 - $1,500,000/year",
                "specialties": ["Sprinting", "Speed training", "Performance"],
                "brandFit": ["Premium athletic wear", "Performance tech", "Global brands"],
                "tier": "Elite"
            },
            {
                "id": 12,
                "name": "Nina Washington",
                "sport": "Track & Field",
                "city": "Los Angeles",
                "country": "USA",
                "age": 24,
                "achievements": ["Long Jump Champion", "NCAA Record", "Olympic Qualifier"],
                "socialMedia": {"instagram": "980K", "twitter": "450K", "tiktok": "1.3M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$70,000 - $180,000/year",
                "specialties": ["Jumping events", "Youth athletics", "Training programs"],
                "brandFit": ["Athletic brands", "Youth programs", "Training equipment"],
                "tier": "Professional"
            },
            
            # Cycling Athletes
            {
                "id": 13,
                "name": "Lucas Anderson",
                "sport": "Cycling",
                "city": "San Francisco",
                "country": "USA",
                "age": 30,
                "achievements": ["Tour de France Stage Winner", "US National Champion", "Olympic Cyclist"],
                "socialMedia": {"instagram": "1.1M", "twitter": "620K", "strava": "500K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$120,000 - $300,000/year",
                "specialties": ["Road cycling", "Endurance", "Lifestyle"],
                "brandFit": ["Cycling gear", "Outdoor brands", "Health products"],
                "tier": "Elite"
            },
            {
                "id": 14,
                "name": "Sophie Chen",
                "sport": "Mountain Biking",
                "city": "Denver",
                "country": "USA",
                "age": 27,
                "achievements": ["World Cup Medalist", "National Champion", "Adventure Athlete"],
                "socialMedia": {"instagram": "850K", "youtube": "450K", "tiktok": "1.1M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$60,000 - $150,000/year",
                "specialties": ["Mountain biking", "Adventure sports", "Environmental advocacy"],
                "brandFit": ["Outdoor gear", "Eco-friendly brands", "Adventure travel"],
                "tier": "Professional"
            },
            
            # Swimming Athletes
            {
                "id": 15,
                "name": "Ryan Martinez",
                "sport": "Swimming",
                "city": "Indianapolis",
                "country": "USA",
                "age": 22,
                "achievements": ["Olympic Gold Medalist", "World Record Holder", "NCAA Champion"],
                "socialMedia": {"instagram": "1.6M", "twitter": "780K", "tiktok": "2.1M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$150,000 - $400,000/year",
                "specialties": ["Competitive swimming", "Youth programs", "Technique"],
                "brandFit": ["Swimwear", "Nutrition", "Youth sports"],
                "tier": "Elite"
            },
            
            # Triathlon Athletes
            {
                "id": 16,
                "name": "Amanda Roberts",
                "sport": "Triathlon",
                "city": "Phoenix",
                "country": "USA",
                "age": 31,
                "achievements": ["Ironman World Champion", "Olympic Triathlete", "Endurance Icon"],
                "socialMedia": {"instagram": "920K", "youtube": "400K", "twitter": "380K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$100,000 - $250,000/year",
                "specialties": ["Endurance sports", "Training", "Nutrition"],
                "brandFit": ["Endurance brands", "Nutrition products", "Tech gear"],
                "tier": "Elite"
            },
            
            # CrossFit Athletes
            {
                "id": 17,
                "name": "Brett Taylor",
                "sport": "CrossFit",
                "city": "Austin",
                "country": "USA",
                "age": 28,
                "achievements": ["CrossFit Games Top 5", "Regional Champion", "Fitness Influencer"],
                "socialMedia": {"instagram": "1.3M", "youtube": "950K", "tiktok": "2.4M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$80,000 - $200,000/year",
                "specialties": ["Functional fitness", "Online coaching", "Content"],
                "brandFit": ["Fitness brands", "Supplements", "Coaching platforms"],
                "tier": "Professional"
            },
            
            # E-Sports Athletes
            {
                "id": 18,
                "name": "Alex Kim",
                "sport": "E-Sports",
                "city": "Los Angeles",
                "country": "USA",
                "age": 20,
                "achievements": ["World Championship Winner", "Streaming Sensation", "Team Captain"],
                "socialMedia": {"twitch": "3.5M", "youtube": "2.1M", "twitter": "1.8M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$200,000 - $500,000/year",
                "specialties": ["Gaming", "Streaming", "Gen Z audience"],
                "brandFit": ["Gaming gear", "Energy drinks", "Tech brands"],
                "tier": "Premier"
            },
            
            # International Athletes
            {
                "id": 19,
                "name": "Carlos Silva",
                "sport": "Soccer",
                "city": "Miami",
                "country": "USA",
                "age": 25,
                "achievements": ["International Player", "Liga MX Star", "Community Leader"],
                "socialMedia": {"instagram": "1.8M", "twitter": "920K", "facebook": "750K"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$120,000 - $300,000/year",
                "specialties": ["International soccer", "Latino market", "Youth development"],
                "brandFit": ["Global brands", "Latino market", "Community programs"],
                "tier": "Elite"
            },
            {
                "id": 20,
                "name": "Yuki Tanaka",
                "sport": "Skateboarding",
                "city": "San Francisco",
                "country": "USA",
                "age": 19,
                "achievements": ["Olympic Skateboarder", "Youth Icon", "Social Media Star"],
                "socialMedia": {"instagram": "2.5M", "tiktok": "4.2M", "youtube": "1.1M"},
                "sponsorshipStatus": "Available",
                "partnershipCost": "$100,000 - $250,000/year",
                "specialties": ["Youth skateboarding", "Asian market", "Style"],
                "brandFit": ["Youth brands", "Fashion", "Asian market"],
                "tier": "Rising Star"
            }
        ]
        
        return athletes
    
    def get_all_athletes(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get all athletes"""
        return self.athletes[:limit]
    
    def search_athletes(self, query: str = "", limit: int = 50) -> List[Dict[str, Any]]:
        """Search athletes by name, sport, city, or specialty"""
        if not query or not query.strip():
            return self.get_all_athletes(limit)
        
        query_lower = query.lower().strip()
        results = []
        
        for athlete in self.athletes:
            if (query_lower in athlete["name"].lower() or
                query_lower in athlete["sport"].lower() or
                query_lower in athlete["city"].lower() or
                query_lower in athlete["country"].lower() or
                any(query_lower in spec.lower() for spec in athlete["specialties"])):
                results.append(athlete)
        
        return results[:limit]
    
    def get_athletes_by_city(self, city: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get athletes in a specific city"""
        filtered = [a for a in self.athletes if a["city"].lower() == city.lower()]
        return filtered[:limit]
    
    def get_athletes_by_country(self, country: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get athletes by country"""
        filtered = [a for a in self.athletes if a["country"].lower() == country.lower()]
        return filtered[:limit]
    
    def get_athletes_by_sport(self, sport: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get athletes by sport"""
        filtered = [a for a in self.athletes if a["sport"].lower() == sport.lower()]
        return filtered[:limit]
    
    def get_athletes_by_tier(self, tier: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get athletes by tier"""
        filtered = [a for a in self.athletes if a["tier"].lower() == tier.lower()]
        return filtered[:limit]
    
    def get_athlete_by_id(self, athlete_id: int) -> Optional[Dict[str, Any]]:
        """Get specific athlete by ID"""
        for athlete in self.athletes:
            if athlete["id"] == athlete_id:
                return athlete
        return None
    
    def get_all_sports(self) -> List[str]:
        """Get list of all sports"""
        return sorted(self.sports)
    
    def get_all_cities(self) -> List[str]:
        """Get list of all cities"""
        return sorted(self.cities)
    
    def get_all_countries(self) -> List[str]:
        """Get list of all countries"""
        return sorted(self.countries)
    
    def get_elite_athletes(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get elite tier athletes"""
        elite = [a for a in self.athletes if a["tier"] in ["Elite", "Premier"]]
        return elite[:limit]

# Singleton instance
athletes_service = AthletesService()
