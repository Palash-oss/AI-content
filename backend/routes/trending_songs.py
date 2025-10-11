from fastapi import APIRouter, HTTPException
from typing import Optional, List
from services.music_service import music_service

router = APIRouter()

@router.get("/")
async def get_trending_songs(limit: Optional[int] = 50):
    """Get trending songs sorted by popularity"""
    try:
        songs = music_service.get_trending_songs(limit)
        return {
            "success": True,
            "songs": songs,
            "year": 2025,
            "count": len(songs),
            "total": len(music_service.all_songs)
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/search")
async def search_songs(query: Optional[str] = "", limit: Optional[int] = 50):
    """
    Search songs by title, artist, album, or genre
    If no query provided, returns trending songs
    """
    try:
        songs = music_service.search_songs(query, limit)
        
        return {
            "success": True,
            "songs": songs,
            "query": query,
            "count": len(songs)
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/genres")
async def get_all_genres():
    """Get list of all available music genres"""
    try:
        genres = music_service.get_all_genres()
        return {
            "success": True,
            "genres": genres,
            "count": len(genres)
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/genre/{genre_name}")
async def get_songs_by_genre(genre_name: str, limit: Optional[int] = 30):
    """Get songs filtered by specific genre"""
    try:
        songs = music_service.get_songs_by_genre(genre_name, limit)
        
        if not songs:
            return {
                "success": True,
                "songs": [],
                "genre": genre_name,
                "count": 0,
                "message": f"No songs found for genre: {genre_name}"
            }
        
        return {
            "success": True,
            "songs": songs,
            "genre": genre_name,
            "count": len(songs)
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.post("/recommendations")
async def get_recommendations(song_ids: List[int], limit: Optional[int] = 10):
    """Get song recommendations based on selected songs"""
    try:
        recommendations = music_service.get_recommendations(song_ids, limit)
        
        return {
            "success": True,
            "recommendations": recommendations,
            "count": len(recommendations)
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

@router.get("/{song_id}")
async def get_song(song_id: int):
    """Get a specific song by ID"""
    try:
        song = music_service.get_song_by_id(song_id)
        
        if not song:
            raise HTTPException(
                status_code=404,
                detail="Song not found"
            )
        
        return {
            "success": True,
            "song": song
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
