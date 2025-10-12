from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
from pydantic import BaseModel
import google.generativeai as genai
import requests
import subprocess
import os
from gtts import gTTS
from pathlib import Path
import uuid
import shutil
import json
from utils.auth import get_current_user

router = APIRouter()

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Create videos directory
VIDEOS_DIR = Path("./videos")
VIDEOS_DIR.mkdir(exist_ok=True)

class VideoRequest(BaseModel):
    prompt: str
    duration: int = 30
    voice_language: str = "en"
    style: str = "professional"

@router.post("/generate-video")
async def generate_video(request: VideoRequest, current_user: dict = Depends(get_current_user)):
    temp_dir = None
    try:
        video_id = str(uuid.uuid4())
        temp_dir = Path(f"./temp/{video_id}")
        temp_dir.mkdir(parents=True, exist_ok=True)

        # Step 1: Generate script using Gemini
        script = await generate_script(request.prompt, request.duration, request.style)

        # Step 2: Download images from Unsplash
        image_paths = await download_images(script["scenes"], temp_dir)

        # Step 3: Generate audio narration
        audio_path = await generate_audio(script["scenes"], temp_dir, request.voice_language)

        # Step 4: Generate subtitles
        subtitles_path = await generate_subtitles(script["scenes"], temp_dir)

        # Step 5: Create video using FFmpeg with subtitles
        temp_video_path = await create_video(image_paths, audio_path, subtitles_path, temp_dir, script["scenes"])

        # Step 6: Move final video to videos directory
        final_video_path = VIDEOS_DIR / f"{video_id}.mp4"
        shutil.move(temp_video_path, final_video_path)

        # Step 7: Clean up temporary files
        shutil.rmtree(temp_dir)

        # Return response with all required fields
        return {
            "video_id": video_id,
            "video_url": f"/api/video-generator/videos/{video_id}",
            "script": script,
            "success": True
        }
    except Exception as e:
        # Clean up on error
        if temp_dir and temp_dir.exists():
            shutil.rmtree(temp_dir, ignore_errors=True)
        print(f"Error generating video: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/videos/{video_id}")
async def get_video(video_id: str):
    """Serve the generated video file"""
    video_path = VIDEOS_DIR / f"{video_id}.mp4"
    if not video_path.exists():
        raise HTTPException(status_code=404, detail="Video not found")
    return FileResponse(
        path=str(video_path),
        media_type="video/mp4",
        filename=f"video_{video_id}.mp4"
    )

async def generate_script(prompt: str, duration: int, style: str):
    model = genai.GenerativeModel('gemini-2.0-flash-exp')
    generation_prompt = f"""
    Create a detailed video script for the following marketing campaign:

    Campaign Prompt: {prompt}
    Video Duration: {duration} seconds
    Style: {style}

    Generate a script with 4-6 scenes. For each scene, provide:
    1. Narration text (what will be spoken)
    2. Image search query (for finding relevant images on Unsplash)
    3. Duration in seconds

    Format your response as JSON with this structure:
    {{
        "title": "Video Title",
        "scenes": [
            {{
                "narration": "Scene narration text",
                "search_query": "unsplash search terms",
                "duration": 5.0
            }}
        ]
    }}

    Make sure the total duration matches approximately {duration} seconds.
    Keep narration clear, engaging, and suitable for {style} style.
    Each narration should be concise and impactful.
    """
    response = model.generate_content(generation_prompt)
    response_text = response.text
    if "```json" in response_text:
        response_text = response_text.split("```json")[1].split("```", 1)[0]
    elif "```" in response_text:
        response_text = response_text.split("```", 1)[1].split("```", 1)[0]
    script = json.loads(response_text.strip())
    return script

async def download_images(scenes, work_dir):
    unsplash_access_key = os.getenv("UNSPLASH_ACCESS_KEY")
    if not unsplash_access_key:
        raise Exception("UNSPLASH_ACCESS_KEY not configured")
    
    image_paths = []
    for i, scene in enumerate(scenes):
        url = f"https://api.unsplash.com/photos/random"
        params = {
            "query": scene["search_query"],
            "orientation": "landscape",
            "client_id": unsplash_access_key
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            image_url = data["urls"]["regular"]
            img_response = requests.get(image_url)
            image_path = work_dir / f"scene_{i}.jpg"
            with open(image_path, "wb") as f:
                f.write(img_response.content)
            image_paths.append(str(image_path))
        else:
            raise Exception(f"Failed to fetch image for scene {i}: {response.text}")
    return image_paths

async def generate_audio(scenes, work_dir, language):
    full_narration = " ".join([scene["narration"] for scene in scenes])
    tts = gTTS(text=full_narration, lang=language, slow=False)
    audio_path = work_dir / "narration.mp3"
    tts.save(str(audio_path))
    return str(audio_path)

async def generate_subtitles(scenes, work_dir):
    """Generate SRT subtitles file"""
    subtitles_path = work_dir / "subtitles.srt"
    
    with open(subtitles_path, "w", encoding="utf-8") as f:
        current_time = 0
        for i, scene in enumerate(scenes):
            start_time = current_time
            end_time = current_time + scene["duration"]
            
            # Format time as SRT requires (HH:MM:SS,mmm)
            start_srt = format_srt_time(start_time)
            end_srt = format_srt_time(end_time)
            
            # Write subtitle entry
            f.write(f"{i + 1}\n")
            f.write(f"{start_srt} --> {end_srt}\n")
            f.write(f"{scene['narration']}\n\n")
            
            current_time = end_time
    
    return str(subtitles_path)

def format_srt_time(seconds):
    """Convert seconds to SRT time format"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

async def create_video(image_paths, audio_path, subtitles_path, work_dir, scenes):
    # Create concat file with absolute paths
    concat_file = work_dir / "concat.txt"
    with open(concat_file, "w") as f:
        for i, scene in enumerate(scenes):
            abs_path = Path(image_paths[i]).resolve()
            f.write(f"file '{abs_path}'\n")
            f.write(f"duration {scene['duration']}\n")
        abs_path = Path(image_paths[-1]).resolve()
        f.write(f"file '{abs_path}'\n")
    
    output_path = work_dir / "output.mp4"
    
    # FFmpeg command to create video with burned-in subtitles
    cmd = [
        "ffmpeg",
        "-f", "concat",
        "-safe", "0",
        "-i", str(concat_file.resolve()),
        "-i", str(Path(audio_path).resolve()),
        "-vf", f"scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,subtitles={str(Path(subtitles_path).resolve())}:force_style='FontName=Arial,FontSize=24,PrimaryColour=&HFFFFFF,OutlineColour=&H000000,BackColour=&H80000000,BorderStyle=3,Outline=2,Shadow=1,MarginV=40'",
        "-c:v", "libx264",
        "-c:a", "aac",
        "-shortest",
        "-pix_fmt", "yuv420p",
        "-y",
        str(output_path)
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"FFmpeg error: {result.stderr}")
    
    return str(output_path)