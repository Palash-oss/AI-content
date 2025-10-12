# Image generation route using Stability SDK (SDXL)
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional
from utils.auth import get_current_user
from database import get_content_collection
from datetime import datetime
import os
import base64
from stability_sdk import client
import stability_sdk.interfaces.gooseai.generation.generation_pb2 as generation
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

STABILITY_KEY = os.getenv("STABILITY_KEY")
if not STABILITY_KEY:
    raise RuntimeError("STABILITY_KEY not set in environment variables.")

# Use SDXL engine for best results
stability_api = client.StabilityInference(
    key=STABILITY_KEY,
    verbose=True,
    engine="stable-diffusion-xl-1024-v1-0",
    wait_for_ready=True
)

class ImageRequest(BaseModel):
    prompt: str
    category: Optional[str] = None

class ImageResponse(BaseModel):
    image_url: str
    prompt: str
    message: str

@router.post("/generate", response_model=ImageResponse)
async def generate_image(
    request: ImageRequest,
    current_user: dict = Depends(get_current_user)
):
    """Generate an image using Stability SDK SDXL"""
    try:
        print(f"\n{'='*60}")
        print(f"🎨 Image generation request from user: {current_user['email']}")
        print(f"📝 Prompt: {request.prompt[:100]}...")
        print(f"📂 Category: {request.category}")

        if not request.prompt:
            raise HTTPException(status_code=400, detail="Prompt is required.")

        # Construct the request manually using protobuf objects
        prompt_obj = generation.Prompt(text=request.prompt)
        
        image_parameters = generation.ImageParameters(
            height=1024,
            width=1024,
            seed=[992446758],
            steps=30,
            samples=1,
            parameters=[generation.StepParameter(
                scaled_step=0,
                sampler=generation.SamplerParameters(cfg_scale=8.0)
            )]
        )
        
        # Create the Request object
        rq = generation.Request(
            engine_id="stable-diffusion-xl-1024-v1-0",
            request_id="image-gen-" + str(datetime.utcnow().timestamp()),
            prompt=[prompt_obj],
            image=image_parameters
        )
        
        # Send the request directly through the gRPC stub
        answers = stability_api.stub.Generate(rq, timeout=120)

        image_data = None
        for resp in answers:
            for artifact in resp.artifacts:
                if artifact.finish_reason == generation.FILTER:
                    raise HTTPException(
                        status_code=400,
                        detail="Request triggered safety filters and could not be processed."
                    )
                if artifact.type == generation.ARTIFACT_IMAGE:
                    image_data = artifact.binary
                    break
            if image_data:
                break

        if not image_data:
            raise HTTPException(status_code=500, detail="No image generated.")

        # Convert image to base64 for frontend display
        image_base64 = base64.b64encode(image_data).decode('utf-8')
        image_url = f"data:image/png;base64,{image_base64}"

        # Save to database
        content_col = get_content_collection()
        if content_col is None:
            raise HTTPException(
                status_code=503,
                detail="Database not available"
            )

        image_doc = {
            "type": "image",
            "user_id": current_user["uid"],
            "user_email": current_user["email"],
            "prompt": request.prompt,
            "category": request.category,
            "image_url": image_url,
            "created_at": datetime.utcnow()
        }

        result = await content_col.insert_one(image_doc)

        print(f"✅ Image generated and saved with ID: {result.inserted_id}")
        print(f"{'='*60}\n")

        return ImageResponse(
            image_url=image_url,
            prompt=request.prompt,
            message="Image generated successfully!"
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Image generation error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
async def get_image_history(
    current_user: dict = Depends(get_current_user)
):
    """Get user's image generation history"""
    try:
        print(f"\n{'='*60}")
        print(f"📜 Fetching image history for user: {current_user['email']}")
        
        content_col = get_content_collection()
        if content_col is None:
            raise HTTPException(
                status_code=503,
                detail="Database not available"
            )
        
        cursor = content_col.find(
            {
                "user_id": current_user["uid"],
                "type": "image"
            }
        ).sort("created_at", -1)
        
        images = await cursor.to_list(length=None)
        
        for image in images:
            image["_id"] = str(image["_id"])
        
        print(f"✅ Found {len(images)} images")
        print(f"{'='*60}\n")
        
        return {
            "images": images,
            "total": len(images),
            "message": "Image history retrieved successfully"
        }
        
    except Exception as e:
        print(f"❌ Image history error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{image_id}")
async def delete_image(
    image_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Delete an image by ID"""
    try:
        print(f"\n{'='*60}")
        print(f"🗑️ Deleting image {image_id} for user: {current_user['email']}")
        
        content_col = get_content_collection()
        if content_col is None:
            raise HTTPException(
                status_code=503,
                detail="Database not available"
            )
        
        from bson import ObjectId
        
        result = await content_col.delete_one({
            "_id": ObjectId(image_id),
            "user_id": current_user["uid"],
            "type": "image"
        })
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Image not found")
        
        print(f"✅ Image deleted successfully")
        print(f"{'='*60}\n")
        
        return {"message": "Image deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Delete error: {e}")
        import traceback
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))
