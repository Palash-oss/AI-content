import os
import base64
import asyncio
import aiohttp
from typing import List, Optional
from io import BytesIO

class StabilityService:
    """Service for generating images using Stability AI"""
    
    def __init__(self):
        self.api_key = os.getenv("STABILITY_API_KEY")
        self.base_url = "https://api.stability.ai/v2beta"
        
        print(f"🔧 Initializing Stability AI...")
        
        if not self.api_key:
            raise Exception("STABILITY_API_KEY not found in environment variables")
        
        print(f"✅ Stability AI initialized successfully!")
    
    async def generate_images(
        self,
        prompt: str,
        negative_prompt: Optional[str] = None,
        number_of_images: int = 1,
        aspect_ratio: str = "1:1",
        model: str = "sd3.5-large",  # or "sd3.5-large-turbo", "core", "ultra"
        seed: Optional[int] = None
    ) -> List[dict]:
        """
        Generate images using Stability AI
        
        Args:
            prompt: The text prompt for image generation
            negative_prompt: What to avoid in the image
            number_of_images: How many images to generate (1-4)
            aspect_ratio: "1:1", "16:9", "21:9", "2:3", "3:2", "4:5", "5:4", "9:16", "9:21"
            model: "sd3.5-large", "sd3.5-large-turbo", "sd3.5-medium", "core", "ultra"
            seed: Random seed for reproducibility
        """
        try:
            print(f"🎨 Generating {number_of_images} image(s)")
            print(f"📝 Prompt: {prompt[:80]}...")
            print(f"📐 Aspect: {aspect_ratio}")
            print(f"🤖 Model: {model}")
            
            # Choose endpoint based on model
            if model in ["sd3.5-large", "sd3.5-large-turbo", "sd3.5-medium"]:
                endpoint = f"{self.base_url}/stable-image/generate/sd3"
                model_param = model
            elif model == "core":
                endpoint = f"{self.base_url}/stable-image/generate/core"
                model_param = None
            elif model == "ultra":
                endpoint = f"{self.base_url}/stable-image/generate/ultra"
                model_param = None
            else:
                endpoint = f"{self.base_url}/stable-image/generate/sd3"
                model_param = "sd3.5-large"
            
            images_data = []
            
            async with aiohttp.ClientSession() as session:
                # Generate each image
                for i in range(number_of_images):
                    # Prepare form data
                    form_data = aiohttp.FormData()
                    form_data.add_field('prompt', prompt)
                    form_data.add_field('output_format', 'png')
                    form_data.add_field('aspect_ratio', aspect_ratio)
                    
                    if model_param:
                        form_data.add_field('model', model_param)
                    
                    if negative_prompt:
                        form_data.add_field('negative_prompt', negative_prompt)
                    
                    if seed is not None:
                        form_data.add_field('seed', str(seed + i))
                    
                    headers = {
                        "Authorization": f"Bearer {self.api_key}",
                        "Accept": "image/*"
                    }
                    
                    async with session.post(endpoint, data=form_data, headers=headers) as response:
                        if response.status == 200:
                            image_bytes = await response.read()
                            img_base64 = base64.b64encode(image_bytes).decode('utf-8')
                            
                            img_info = {
                                "index": i,
                                "base64": img_base64,
                                "format": "PNG",
                                "data_uri": f"data:image/png;base64,{img_base64}",
                                "seed": seed + i if seed else None
                            }
                            
                            images_data.append(img_info)
                            print(f"✅ Image {i + 1}/{number_of_images} generated")
                        else:
                            error_text = await response.text()
                            print(f"❌ Image {i + 1} failed: {response.status} - {error_text}")
                            raise Exception(f"Stability AI API error: {response.status} - {error_text}")
            
            return images_data
            
        except Exception as e:
            print(f"❌ Image generation error: {e}")
            raise Exception(f"Stability AI generation failed: {str(e)}")
    
    async def generate_batch(
        self,
        prompts: List[dict],
        default_negative_prompt: Optional[str] = None,
        model: str = "sd3.5-large"
    ) -> List[dict]:
        """
        Generate multiple images in parallel
        
        Args:
            prompts: List of dicts with keys: prompt, aspect_ratio, negative_prompt
            default_negative_prompt: Default negative prompt if not specified
            model: Which Stability AI model to use
        """
        print(f"🚀 Batch generation: {len(prompts)} images")
        
        tasks = []
        for prompt_config in prompts:
            task = self.generate_images(
                prompt=prompt_config["prompt"],
                negative_prompt=prompt_config.get("negative_prompt", default_negative_prompt),
                number_of_images=1,
                aspect_ratio=prompt_config.get("aspect_ratio", "1:1"),
                model=prompt_config.get("model", model),
                seed=prompt_config.get("seed")
            )
            tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        all_images = []
        for idx, result in enumerate(results):
            if isinstance(result, Exception):
                print(f"❌ Image {idx} failed: {result}")
                all_images.append({
                    "error": str(result),
                    "prompt": prompts[idx]["prompt"][:50]
                })
            else:
                all_images.append(result[0])
        
        success_count = sum(1 for img in all_images if "error" not in img)
        print(f"✅ Batch complete: {success_count}/{len(prompts)} successful")
        
        return all_images

# Create singleton instance
try:
    stability_service = StabilityService()
except Exception as e:
    print(f"⚠️  Stability AI service not initialized: {e}")
    stability_service = None