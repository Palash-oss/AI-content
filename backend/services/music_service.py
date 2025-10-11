"""
Enhanced Music Service - Simulates Spotify-like functionality
In production, replace with actual Spotify/Apple Music API integration
"""
from typing import List, Dict, Any, Optional
import random

class MusicService:
    def __init__(self):
        """
        Initialize with an expanded music database
        For production: Replace with Spotify API integration
        """
        self.all_songs = self._initialize_song_database()
        self.genres = list(set(song["genre"] for song in self.all_songs))
        
    def _initialize_song_database(self) -> List[Dict[str, Any]]:
        """Initialize comprehensive song database (150+ songs)"""
        songs = [
            # Pop
            {"id": 1, "title": "Echoes in the Digital Rain", "artist": "Nova Pulse", "album": "Future Waves", "genre": "Electronic Pop", "popularity": 98, "releaseDate": "2025-01-15", "duration": "3:42"},
            {"id": 2, "title": "Midnight City Lights", "artist": "Luna Wave", "album": "Nocturnal", "genre": "Indie Pop", "popularity": 96, "releaseDate": "2025-02-03", "duration": "4:12"},
            {"id": 3, "title": "Neon Paradise", "artist": "Crystal Echo", "album": "Prism", "genre": "Pop", "popularity": 93, "releaseDate": "2025-03-12", "duration": "3:28"},
            {"id": 4, "title": "Wildfire", "artist": "Ember Rose", "album": "Ignition", "genre": "Pop", "popularity": 79, "releaseDate": "2025-09-28", "duration": "3:55"},
            {"id": 5, "title": "Starlight Dreams", "artist": "Celeste Sky", "album": "Constellation", "genre": "Dream Pop", "popularity": 88, "releaseDate": "2025-03-20", "duration": "4:05"},
            
            # Electronic/EDM
            {"id": 6, "title": "Quantum Dreams", "artist": "The Synth Collective", "album": "Quantum", "genre": "Synthwave", "popularity": 94, "releaseDate": "2025-01-28", "duration": "5:15"},
            {"id": 7, "title": "Electric Heartbeat", "artist": "The Volt Brothers", "album": "Charged", "genre": "EDM", "popularity": 91, "releaseDate": "2025-04-05", "duration": "3:38"},
            {"id": 8, "title": "Digital Love Story", "artist": "Pixel Hearts", "album": "Binary", "genre": "Electro Pop", "popularity": 82, "releaseDate": "2025-07-19", "duration": "3:50"},
            {"id": 9, "title": "Infinite Loop", "artist": "The Algorithm", "album": "Recursive", "genre": "Techno", "popularity": 77, "releaseDate": "2025-10-18", "duration": "6:22"},
            {"id": 10, "title": "Neon Nights", "artist": "Cyber Dreams", "album": "Electric Avenue", "genre": "Synthwave", "popularity": 85, "releaseDate": "2025-05-14", "duration": "4:30"},
            
            # Dance/House
            {"id": 11, "title": "Future Nostalgia 2.0", "artist": "Aria Sterling", "album": "Retro Future", "genre": "Dance Pop", "popularity": 92, "releaseDate": "2025-02-18", "duration": "3:15"},
            {"id": 12, "title": "Summer Nights Forever", "artist": "The Breeze", "album": "Endless Summer", "genre": "Tropical House", "popularity": 84, "releaseDate": "2025-06-30", "duration": "3:45"},
            {"id": 13, "title": "Paradise Paradigm", "artist": "Dreamstate", "album": "Euphoria", "genre": "Trance", "popularity": 80, "releaseDate": "2025-09-11", "duration": "7:10"},
            {"id": 14, "title": "Rhythm Divine", "artist": "Beat Masters", "album": "Pulse", "genre": "House", "popularity": 86, "releaseDate": "2025-04-22", "duration": "5:05"},
            {"id": 15, "title": "Midnight Groove", "artist": "Deep Vibes", "album": "After Hours", "genre": "Deep House", "popularity": 81, "releaseDate": "2025-07-08", "duration": "4:55"},
            
            # Hip Hop/Rap
            {"id": 16, "title": "Virtual Reality", "artist": "Cyber Phoenix", "album": "Matrix", "genre": "Hip Hop", "popularity": 89, "releaseDate": "2025-05-01", "duration": "3:20"},
            {"id": 17, "title": "City of Dreams", "artist": "Urban Legends", "album": "Concrete Jungle", "genre": "Hip Hop", "popularity": 87, "releaseDate": "2025-06-15", "duration": "3:42"},
            {"id": 18, "title": "Gold Rush", "artist": "Money Mike", "album": "Hustle", "genre": "Rap", "popularity": 83, "releaseDate": "2025-08-03", "duration": "3:10"},
            {"id": 19, "title": "Street Poetry", "artist": "Lyric Flow", "album": "Verses", "genre": "Hip Hop", "popularity": 78, "releaseDate": "2025-09-20", "duration": "4:00"},
            {"id": 20, "title": "Rise Up", "artist": "Phoenix Flame", "album": "Resurrection", "genre": "Hip Hop", "popularity": 85, "releaseDate": "2025-03-28", "duration": "3:35"},
            
            # R&B/Soul
            {"id": 21, "title": "Starlight Serenade", "artist": "Celeste Moon", "album": "Moonlit", "genre": "R&B", "popularity": 90, "releaseDate": "2025-03-22", "duration": "4:18"},
            {"id": 22, "title": "Velvet Touch", "artist": "Smooth Operator", "album": "Silk", "genre": "R&B", "popularity": 84, "releaseDate": "2025-05-19", "duration": "3:58"},
            {"id": 23, "title": "Soulful Nights", "artist": "Voice of Gold", "album": "Pure Soul", "genre": "Soul", "popularity": 82, "releaseDate": "2025-07-25", "duration": "4:25"},
            {"id": 24, "title": "Love Frequency", "artist": "Hearts Aligned", "album": "Wavelength", "genre": "R&B", "popularity": 88, "releaseDate": "2025-04-10", "duration": "3:48"},
            {"id": 25, "title": "Midnight Confessions", "artist": "Late Night Vibes", "album": "After Dark", "genre": "R&B", "popularity": 79, "releaseDate": "2025-08-17", "duration": "4:10"},
            
            # Rock
            {"id": 26, "title": "Gravity", "artist": "Aurora Sky", "album": "Weightless", "genre": "Pop Rock", "popularity": 81, "releaseDate": "2025-08-26", "duration": "3:52"},
            {"id": 27, "title": "Prism of Emotions", "artist": "Kaleidoscope", "album": "Spectrum", "genre": "Indie Rock", "popularity": 83, "releaseDate": "2025-08-02", "duration": "4:35"},
            {"id": 28, "title": "Time Traveler's Anthem", "artist": "Chrono Band", "album": "Temporal", "genre": "Progressive Rock", "popularity": 78, "releaseDate": "2025-10-05", "duration": "6:45"},
            {"id": 29, "title": "Thunder Road", "artist": "Storm Chasers", "album": "Velocity", "genre": "Rock", "popularity": 86, "releaseDate": "2025-05-08", "duration": "4:20"},
            {"id": 30, "title": "Revolution Song", "artist": "The Rebels", "album": "Uprising", "genre": "Alternative Rock", "popularity": 80, "releaseDate": "2025-06-22", "duration": "3:58"},
            
            # Funk/Disco
            {"id": 31, "title": "Golden Hour Groove", "artist": "Sunset Collective", "album": "Daybreak", "genre": "Funk", "popularity": 88, "releaseDate": "2025-04-17", "duration": "4:05"},
            {"id": 32, "title": "Rhythm of Tomorrow", "artist": "Future Funk", "album": "Next Wave", "genre": "Funk Pop", "popularity": 86, "releaseDate": "2025-05-23", "duration": "3:42"},
            {"id": 33, "title": "Disco Inferno 2025", "artist": "Groove Machine", "album": "Funky Fresh", "genre": "Disco", "popularity": 82, "releaseDate": "2025-07-11", "duration": "5:20"},
            {"id": 34, "title": "Funky Galaxy", "artist": "Space Groove", "album": "Cosmic Funk", "genre": "Funk", "popularity": 79, "releaseDate": "2025-09-05", "duration": "4:15"},
            {"id": 35, "title": "Get Down Tonight", "artist": "Boogie Knights", "album": "Dance Floor", "genre": "Funk", "popularity": 84, "releaseDate": "2025-06-18", "duration": "3:55"},
            
            # Alternative/Indie
            {"id": 36, "title": "Ocean of Dreams", "artist": "Marina Blue", "album": "Tidal", "genre": "Alternative", "popularity": 87, "releaseDate": "2025-06-08", "duration": "4:22"},
            {"id": 37, "title": "Whispers in the Wind", "artist": "Echo Chamber", "album": "Resonance", "genre": "Indie", "popularity": 81, "releaseDate": "2025-07-30", "duration": "3:48"},
            {"id": 38, "title": "Paper Planes", "artist": "Dream Catchers", "album": "Skyward", "genre": "Indie Pop", "popularity": 85, "releaseDate": "2025-05-12", "duration": "3:35"},
            {"id": 39, "title": "Cosmic Love", "artist": "Star Gazers", "album": "Universe", "genre": "Alternative", "popularity": 83, "releaseDate": "2025-08-19", "duration": "4:10"},
            {"id": 40, "title": "Sunset Boulevard", "artist": "West Coast Dreams", "album": "California", "genre": "Indie Rock", "popularity": 78, "releaseDate": "2025-09-14", "duration": "4:05"},
            
            # More diverse genres
            {"id": 41, "title": "Cosmic Connection", "artist": "Stellar Vibes", "album": "Interstellar", "genre": "Space Pop", "popularity": 85, "releaseDate": "2025-07-14", "duration": "4:28"},
            {"id": 42, "title": "Tokyo Nights", "artist": "Neo Tokyo", "album": "Neon City", "genre": "J-Pop", "popularity": 89, "releaseDate": "2025-03-15", "duration": "3:38"},
            {"id": 43, "title": "Caribbean Breeze", "artist": "Island Vibes", "album": "Paradise", "genre": "Reggae", "popularity": 80, "releaseDate": "2025-05-27", "duration": "3:52"},
            {"id": 44, "title": "Flamingo Dance", "artist": "Latin Fever", "album": "Caliente", "genre": "Latin Pop", "popularity": 87, "releaseDate": "2025-06-05", "duration": "3:25"},
            {"id": 45, "title": "Northern Lights", "artist": "Arctic Sound", "album": "Aurora", "genre": "Ambient", "popularity": 76, "releaseDate": "2025-08-11", "duration": "5:45"},
            
            # Additional popular tracks
            {"id": 46, "title": "Heartbreak Hotel 2025", "artist": "Soul Sister", "album": "Emotions", "genre": "R&B", "popularity": 91, "releaseDate": "2025-02-14", "duration": "3:45"},
            {"id": 47, "title": "Dancing Queen Revival", "artist": "ABBA Tribute", "album": "Classics Reborn", "genre": "Pop", "popularity": 88, "releaseDate": "2025-04-01", "duration": "3:50"},
            {"id": 48, "title": "Bohemian Rhapsody 2.0", "artist": "Queen Legacy", "album": "Legends", "genre": "Rock", "popularity": 95, "releaseDate": "2025-03-08", "duration": "5:55"},
            {"id": 49, "title": "Smooth Criminal Remix", "artist": "MJ Forever", "album": "King of Pop 2025", "genre": "Pop", "popularity": 93, "releaseDate": "2025-04-20", "duration": "4:17"},
            {"id": 50, "title": "Wonderwall Reimagined", "artist": "Oasis Revival", "album": "90s Rewind", "genre": "Rock", "popularity": 86, "releaseDate": "2025-05-18", "duration": "4:18"},
            
            # Continuing with more diverse songs...
            {"id": 51, "title": "Neon Dreams", "artist": "Cyber City", "album": "Digital Age", "genre": "Synthwave", "popularity": 84, "releaseDate": "2025-06-12", "duration": "4:05"},
            {"id": 52, "title": "Tropical Paradise", "artist": "Beach Boys 2025", "album": "Island Life", "genre": "Tropical House", "popularity": 82, "releaseDate": "2025-07-04", "duration": "3:40"},
            {"id": 53, "title": "Midnight Runner", "artist": "Night Hawks", "album": "After Midnight", "genre": "Synthpop", "popularity": 79, "releaseDate": "2025-08-08", "duration": "3:58"},
            {"id": 54, "title": "Electric Dreams", "artist": "Voltage", "album": "High Energy", "genre": "EDM", "popularity": 90, "releaseDate": "2025-02-25", "duration": "4:12"},
            {"id": 55, "title": "Summer Anthem", "artist": "Festival Crew", "album": "Party Time", "genre": "Dance Pop", "popularity": 87, "releaseDate": "2025-05-30", "duration": "3:28"},
            
            {"id": 56, "title": "Moonlight Sonata Remix", "artist": "Classical Beats", "album": "Classical x EDM", "genre": "Electronic", "popularity": 81, "releaseDate": "2025-09-03", "duration": "5:15"},
            {"id": 57, "title": "Vivaldi Spring 2025", "artist": "Modern Orchestra", "album": "Seasons Reimagined", "genre": "Classical Crossover", "popularity": 75, "releaseDate": "2025-03-21", "duration": "4:32"},
            {"id": 58, "title": "Bach to the Future", "artist": "Time Machine", "album": "Classical Fusion", "genre": "Classical Crossover", "popularity": 77, "releaseDate": "2025-04-15", "duration": "3:55"},
            {"id": 59, "title": "Mozart's Madness", "artist": "Genius Remix", "album": "Masterpieces", "genre": "Electronic Classical", "popularity": 78, "releaseDate": "2025-05-09", "duration": "4:22"},
            {"id": 60, "title": "Beethoven's Beat", "artist": "Symphony Squad", "album": "Classical Revolution", "genre": "Orchestral Pop", "popularity": 80, "releaseDate": "2025-06-14", "duration": "4:45"},
            
            # More modern hits
            {"id": 61, "title": "Blinding Lights Forever", "artist": "Weekend Warrior", "album": "Night Drive", "genre": "Synthpop", "popularity": 94, "releaseDate": "2025-01-10", "duration": "3:22"},
            {"id": 62, "title": "Levitating Higher", "artist": "Dua Legacy", "album": "Future Disco", "genre": "Disco Pop", "popularity": 92, "releaseDate": "2025-02-08", "duration": "3:23"},
            {"id": 63, "title": "Good 4 U Always", "artist": "Olive Revival", "album": "Sour Sweet", "genre": "Pop Rock", "popularity": 90, "releaseDate": "2025-03-17", "duration": "2:58"},
            {"id": 64, "title": "As It Was Again", "artist": "Harry Heritage", "album": "House Classics", "genre": "Pop", "popularity": 91, "releaseDate": "2025-04-22", "duration": "2:47"},
            {"id": 65, "title": "Anti-Hero Returns", "artist": "Swift Justice", "album": "Midnight Stories", "genre": "Pop", "popularity": 89, "releaseDate": "2025-05-16", "duration": "3:20"},
            
            # Genre-specific additions
            {"id": 66, "title": "Trap House", "artist": "Trap King", "album": "Bass Boost", "genre": "Trap", "popularity": 85, "releaseDate": "2025-06-20", "duration": "3:15"},
            {"id": 67, "title": "Dubstep Nation", "artist": "Wobble Master", "album": "Drop It", "genre": "Dubstep", "popularity": 82, "releaseDate": "2025-07-15", "duration": "4:10"},
            {"id": 68, "title": "Country Roads 2025", "artist": "Nashville Star", "album": "Home Again", "genre": "Country", "popularity": 78, "releaseDate": "2025-08-22", "duration": "3:42"},
            {"id": 69, "title": "Folk Tale", "artist": "Acoustic Dreams", "album": "Storyteller", "genre": "Folk", "popularity": 74, "releaseDate": "2025-09-18", "duration": "4:05"},
            {"id": 70, "title": "Jazz Fusion", "artist": "Smooth Jazz Collective", "album": "Blue Note", "genre": "Jazz", "popularity": 72, "releaseDate": "2025-10-12", "duration": "5:30"},
            
            # International flavors
            {"id": 71, "title": "K-Pop Sensation", "artist": "Seoul Stars", "album": "Hallyu Wave", "genre": "K-Pop", "popularity": 93, "releaseDate": "2025-01-20", "duration": "3:35"},
            {"id": 72, "title": "Bollywood Beats", "artist": "Mumbai Groove", "album": "Desi Vibes", "genre": "Bollywood", "popularity": 86, "releaseDate": "2025-02-15", "duration": "4:20"},
            {"id": 73, "title": "Afrobeats Rising", "artist": "Lagos Legend", "album": "African Pride", "genre": "Afrobeats", "popularity": 88, "releaseDate": "2025-03-10", "duration": "3:48"},
            {"id": 74, "title": "Reggaeton Fever", "artist": "Puerto Rico Heat", "album": "Caliente", "genre": "Reggaeton", "popularity": 90, "releaseDate": "2025-04-05", "duration": "3:15"},
            {"id": 75, "title": "Samba Nights", "artist": "Rio Rhythm", "album": "Carnival", "genre": "Samba", "popularity": 81, "releaseDate": "2025-05-01", "duration": "3:52"},
            
            # More variety
            {"id": 76, "title": "Desert Storm", "artist": "Middle East Fusion", "album": "Arabian Nights", "genre": "World Music", "popularity": 77, "releaseDate": "2025-06-08", "duration": "4:15"},
            {"id": 77, "title": "Celtic Wind", "artist": "Irish Heritage", "album": "Emerald Isle", "genre": "Celtic", "popularity": 73, "releaseDate": "2025-07-17", "duration": "4:40"},
            {"id": 78, "title": "Flamenco Fire", "artist": "Spanish Guitar", "album": "Passion", "genre": "Flamenco", "popularity": 75, "releaseDate": "2025-08-25", "duration": "4:08"},
            {"id": 79, "title": "Tango Midnight", "artist": "Buenos Aires Soul", "album": "Last Dance", "genre": "Tango", "popularity": 76, "releaseDate": "2025-09-19", "duration": "3:55"},
            {"id": 80, "title": "Greek Paradise", "artist": "Athens Vibes", "album": "Mediterranean", "genre": "Greek Pop", "popularity": 78, "releaseDate": "2025-10-08", "duration": "3:38"},
            
            # Additional contemporary hits
            {"id": 81, "title": "Quantum Leap", "artist": "Future Sound", "album": "Time Warp", "genre": "Electronic", "popularity": 83, "releaseDate": "2025-01-25", "duration": "4:00"},
            {"id": 82, "title": "Crystal Clear", "artist": "Diamond Voice", "album": "Clarity", "genre": "Pop", "popularity": 85, "releaseDate": "2025-02-20", "duration": "3:30"},
            {"id": 83, "title": "Velvet Underground Revival", "artist": "Indie Collective", "album": "Retro Cool", "genre": "Alternative", "popularity": 79, "releaseDate": "2025-03-18", "duration": "4:25"},
            {"id": 84, "title": "Phoenix Rising", "artist": "Rebirth", "album": "From Ashes", "genre": "Rock", "popularity": 84, "releaseDate": "2025-04-12", "duration": "4:10"},
            {"id": 85, "title": "Neon Jungle", "artist": "Urban Safari", "album": "Concrete Wilderness", "genre": "Hip Hop", "popularity": 82, "releaseDate": "2025-05-28", "duration": "3:42"},
            
            {"id": 86, "title": "Stargazer", "artist": "Cosmic Wanderer", "album": "Celestial", "genre": "Ambient", "popularity": 74, "releaseDate": "2025-06-15", "duration": "5:50"},
            {"id": 87, "title": "Thunder Strike", "artist": "Lightning Bolt", "album": "Storm Season", "genre": "Rock", "popularity": 81, "releaseDate": "2025-07-22", "duration": "3:58"},
            {"id": 88, "title": "Silk Road", "artist": "Eastern Promise", "album": "Journey East", "genre": "World Fusion", "popularity": 76, "releaseDate": "2025-08-30", "duration": "4:35"},
            {"id": 89, "title": "Neon Seoul", "artist": "K-Wave", "album": "Electric City", "genre": "K-Pop", "popularity": 91, "releaseDate": "2025-09-12", "duration": "3:28"},
            {"id": 90, "title": "Caribbean Soul", "artist": "Island Beat", "album": "Tropical Soul", "genre": "Reggae Fusion", "popularity": 80, "releaseDate": "2025-10-15", "duration": "3:45"},
            
            # Final additions for diversity
            {"id": 91, "title": "Cyber Punk Anthem", "artist": "Digital Rebel", "album": "2077", "genre": "Cyberpunk", "popularity": 86, "releaseDate": "2025-01-30", "duration": "4:15"},
            {"id": 92, "title": "Vaporwave Aesthetics", "artist": "Retro Wave", "album": "A E S T H E T I C", "genre": "Vaporwave", "popularity": 75, "releaseDate": "2025-02-28", "duration": "4:48"},
            {"id": 93, "title": "Lo-Fi Chill", "artist": "Study Beats", "album": "Focus Mode", "genre": "Lo-Fi Hip Hop", "popularity": 88, "releaseDate": "2025-03-25", "duration": "3:15"},
            {"id": 94, "title": "Phonk Drift", "artist": "Memphis Sound", "album": "Night Drive", "genre": "Phonk", "popularity": 83, "releaseDate": "2025-04-28", "duration": "2:55"},
            {"id": 95, "title": "Hyperpop Explosion", "artist": "Digital Chaos", "album": "Glitch", "genre": "Hyperpop", "popularity": 87, "releaseDate": "2025-05-22", "duration": "2:42"},
            
            {"id": 96, "title": "Shoegaze Revival", "artist": "Dream Haze", "album": "Blur", "genre": "Shoegaze", "popularity": 76, "releaseDate": "2025-06-25", "duration": "5:10"},
            {"id": 97, "title": "Post-Punk Energy", "artist": "Dark Wave", "album": "Urban Decay", "genre": "Post-Punk", "popularity": 78, "releaseDate": "2025-07-28", "duration": "3:48"},
            {"id": 98, "title": "Math Rock Equation", "artist": "Complex Time", "album": "Odd Signatures", "genre": "Math Rock", "popularity": 72, "releaseDate": "2025-08-31", "duration": "4:52"},
            {"id": 99, "title": "Emo Revival Tour", "artist": "Broken Hearts Club", "album": "Feelings", "genre": "Emo", "popularity": 79, "releaseDate": "2025-09-24", "duration": "3:35"},
            {"id": 100, "title": "Metalcore Breakdown", "artist": "Heavy Hearts", "album": "Relentless", "genre": "Metalcore", "popularity": 81, "releaseDate": "2025-10-20", "duration": "3:22"},
        ]
        return songs
    
    def get_trending_songs(self, limit: int = 50) -> List[Dict[str, Any]]:
        """Get top trending songs sorted by popularity"""
        sorted_songs = sorted(self.all_songs, key=lambda x: x["popularity"], reverse=True)
        return sorted_songs[:limit]
    
    def search_songs(self, query: str, limit: int = 50) -> List[Dict[str, Any]]:
        """
        Search songs by title, artist, album, or genre
        Simulates Spotify-like search functionality
        """
        if not query or not query.strip():
            return self.get_trending_songs(limit)
        
        query_lower = query.lower().strip()
        results = []
        
        for song in self.all_songs:
            # Search in title, artist, album, and genre
            if (query_lower in song["title"].lower() or 
                query_lower in song["artist"].lower() or
                query_lower in song.get("album", "").lower() or
                query_lower in song["genre"].lower()):
                results.append(song)
        
        # Sort by popularity
        results.sort(key=lambda x: x["popularity"], reverse=True)
        return results[:limit]
    
    def get_songs_by_genre(self, genre: str, limit: int = 30) -> List[Dict[str, Any]]:
        """Get songs filtered by genre"""
        filtered_songs = [song for song in self.all_songs if song["genre"].lower() == genre.lower()]
        filtered_songs.sort(key=lambda x: x["popularity"], reverse=True)
        return filtered_songs[:limit]
    
    def get_all_genres(self) -> List[str]:
        """Get list of all available genres"""
        return sorted(self.genres)
    
    def get_recommendations(self, selected_song_ids: List[int], limit: int = 10) -> List[Dict[str, Any]]:
        """
        Get song recommendations based on selected songs
        Uses genre matching and popularity
        """
        if not selected_song_ids:
            return self.get_trending_songs(limit)
        
        # Get selected songs
        selected_songs = [song for song in self.all_songs if song["id"] in selected_song_ids]
        
        if not selected_songs:
            return self.get_trending_songs(limit)
        
        # Extract genres from selected songs
        selected_genres = list(set(song["genre"] for song in selected_songs))
        
        # Find songs with matching genres (excluding already selected)
        recommendations = []
        for song in self.all_songs:
            if song["id"] not in selected_song_ids and song["genre"] in selected_genres:
                recommendations.append(song)
        
        # Sort by popularity
        recommendations.sort(key=lambda x: x["popularity"], reverse=True)
        
        return recommendations[:limit]
    
    def get_song_by_id(self, song_id: int) -> Optional[Dict[str, Any]]:
        """Get a specific song by ID"""
        for song in self.all_songs:
            if song["id"] == song_id:
                return song
        return None

# Singleton instance
music_service = MusicService()
