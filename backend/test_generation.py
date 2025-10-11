"""
Quick test to verify content generation works with the new model
"""
import asyncio
from services.gemini_service import gemini_service

async def test():
    print(f"Model: {gemini_service.model_name}")
    print(f"Ready: {gemini_service.ready}")
    print("\nGenerating content...")
    
    try:
        result = await gemini_service.generate_content(
            prompt="Write a short haiku about AI",
            max_tokens=100
        )
        print("\n[SUCCESS] Content generated:")
        print("=" * 60)
        print(result['content'])
        print("=" * 60)
        print(f"\nUsing model: {result['usage']['model']}")
    except Exception as e:
        print(f"\n[ERROR] {e}")

if __name__ == "__main__":
    asyncio.run(test())
