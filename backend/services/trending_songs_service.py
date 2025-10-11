"""
Note: This service uses a simulated music database. For production, integrate with:
- Spotify Web API: https://developer.spotify.com/documentation/web-api
- Apple Music API: https://developer.apple.com/documentation/applemusicapi
- Last.fm API: https://www.last.fm/api
"""
Trending Songs Service - Provides trending songs data for 2025
"""
from typing import List, Dict, Any

class TrendingSongsService:
    def __init__(self):
        # Simulated trending songs for 2025
        self.trending_songs_2025 = [
            {
                "id": 1,
                "title": "Echoes in the Digital Rain",
                "artist": "Nova Pulse",
                "genre": "Electronic Pop",
                "popularity": 98,
                "releaseDate": "2025-01-15"
            },
            {
                "id": 2,
                "title": "Midnight City Lights",
                "artist": "Luna Wave",
                "genre": "Indie Pop",
                "popularity": 96,
                "releaseDate": "2025-02-03"
            },
            {
                "id": 3,
                "title": "Quantum Dreams",
                "artist": "The Synth Collective",
                "genre": "Synthwave",
                "popularity": 94,
                "releaseDate": "2025-01-28"
            },
            {
                "id": 4,
                "title": "Neon Paradise",
                "artist": "Crystal Echo",
                "genre": "Pop",
                "popularity": 93,
                "releaseDate": "2025-03-12"
            },
            {
                "id": 5,
                "title": "Future Nostalgia 2.0",
                "artist": "Aria Sterling",
                "genre": "Dance Pop",
                "popularity": 92,
                "releaseDate": "2025-02-18"
            },
            {
                "id": 6,
                "title": "Electric Heartbeat",
                "artist": "The Volt Brothers",
                "genre": "EDM",
                "popularity": 91,
                "releaseDate": "2025-04-05"
            },
            {
                "id": 7,
                "title": "Starlight Serenade",
                "artist": "Celeste Moon",
                "genre": "R&B",
                "popularity": 90,
                "releaseDate": "2025-03-22"
            },
            {
                "id": 8,
                "title": "Virtual Reality",
                "artist": "Cyber Phoenix",
                "genre": "Hip Hop",
                "popularity": 89,
                "releaseDate": "2025-05-01"
            },
            {
                "id": 9,
                "title": "Golden Hour Groove",
                "artist": "Sunset Collective",
                "genre": "Funk",
                "popularity": 88,
                "releaseDate": "2025-04-17"
            },
            {
                "id": 10,
                "title": "Ocean of Dreams",
                "artist": "Marina Blue",
                "genre": "Alternative",
                "popularity": 87,
                "releaseDate": "2025-06-08"
            },
            {
                "id": 11,
                "title": "Rhythm of Tomorrow",
                "artist": "Future Funk",
                "genre": "Funk Pop",
                "popularity": 86,
                "releaseDate": "2025-05-23"
            },
            {
                "id": 12,
                "title": "Cosmic Connection",
                "artist": "Stellar Vibes",
                "genre": "Space Pop",
                "popularity": 85,
                "releaseDate": "2025-07-14"
            },
            {
                "id": 13,
                "title": "Summer Nights Forever",
                "artist": "The Breeze",
                "genre": "Tropical House",
                "popularity": 84,
                "releaseDate": "2025-06-30"
            },
            {
                "id": 14,
                "title": "Prism of Emotions",
                "artist": "Kaleidoscope",
                "genre": "Indie Rock",
                "popularity": 83,
                "releaseDate": "2025-08-02"
            },
            {
                "id": 15,
                "title": "Digital Love Story",
                "artist": "Pixel Hearts",
                "genre": "Electro Pop",
                "popularity": 82,
                "releaseDate": "2025-07-19"
            },
            {
                "id": 16,
                "title": "Gravity",
                "artist": "Aurora Sky",
                "genre": "Pop Rock",
                "popularity": 81,
                "releaseDate": "2025-08-26"
            },
            {
                "id": 17,
                "title": "Paradise Paradigm",
                "artist": "Dreamstate",
                "genre": "Trance",
                "popularity": 80,
                "releaseDate": "2025-09-11"
            },
            {
                "id": 18,
                "title": "Wildfire",
                "artist": "Ember Rose",
                "genre": "Pop",
                "popularity": 79,
                "releaseDate": "2025-09-28"
            },
            {
                "id": 19,
                "title": "Time Traveler's Anthem",
                "artist": "Chrono Band",
                "genre": "Progressive Rock",
                "popularity": 78,
                "releaseDate": "2025-10-05"
            },
            {
                "id": 20,
                "title": "Infinite Loop",
                "artist": "The Algorithm",
                "genre": "Techno",
                "popularity": 77,
                "releaseDate": "2025-10-18"
            }
        ]
    
    def get_trending_songs(self, limit: int = 20) -> List[Dict[str, Any]]:
        """Get trending songs for 2025"""
        return self.trending_songs_2025[:limit]
    
    def get_song_by_id(self, song_id: int) -> Dict[str, Any]:
        """Get a specific song by ID"""
        for song in self.trending_songs_2025:
            if song["id"] == song_id:
                return song
        return None
    
    def search_songs(self, query: str) -> List[Dict[str, Any]]:
        """Search songs by title or artist"""
        query_lower = query.lower()
        results = [
            song for song in self.trending_songs_2025
            if query_lower in song["title"].lower() or query_lower in song["artist"].lower()
        ]
        return results

# Singleton instance
trending_songs_service = TrendingSongsService()
