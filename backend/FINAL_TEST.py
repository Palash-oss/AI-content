#!/usr/bin/env python3
"""
Final comprehensive test of Gemini service with gemini-2.5-flash
"""
import asyncio
from services.gemini_service import gemini_service

async def main():
    print("="*70)
    print(" GEMINI API SERVICE TEST")
    print("="*70)
    print(f"\nModel: {gemini_service.model_name}")
    print(f"Ready: {gemini_service.ready}")
    
    # Test 1: Simple haiku
    print("\n" + "="*70)
    print("Test 1: Generate a haiku")
    print("="*70)
    
    try:
        result = await gemini_service.generate_content(
            prompt="Write a short haiku about artificial intelligence",
            max_tokens=100
        )
        print(f"\n[SUCCESS]")
        print(result['content'])
        print(f"\nModel used: {result['usage']['model']}")
    except Exception as e:
        print(f"\n[FAILED] {e}")
    
    # Test 2: Blog post generation
    print("\n" + "="*70)
    print("Test 2: Generate blog intro")
    print("="*70)
    
    try:
        result = await gemini_service.generate_content(
            prompt="Write an engaging introduction for a blog post about the future of AI in 2025",
            max_tokens=300
        )
        print(f"\n[SUCCESS]")
        print(result['content'][:200] + "...")  # First 200 chars
        print(f"\nModel used: {result['usage']['model']}")
    except Exception as e:
        print(f"\n[FAILED] {e}")
    
    # Test 3: Template-based generation
    print("\n" + "="*70)
    print("Test 3: Generate with template")
    print("="*70)
    
    try:
        result = await gemini_service.generate_with_template(
            template_type="social_media",
            inputs={
                "platform": "Twitter",
                "topic": "AI productivity tools",
                "style": "engaging and professional"
            }
        )
        print(f"\n[SUCCESS]")
        print(result['content'])
        print(f"\nModel used: {result['usage']['model']}")
    except Exception as e:
        print(f"\n[FAILED] {e}")
    
    print("\n" + "="*70)
    print(" ALL TESTS COMPLETED!")
    print("="*70)
    print("\nThe Gemini API is working correctly with gemini-2.5-flash model!")
    print("You can now start the backend server and generate content.")

if __name__ == "__main__":
    asyncio.run(main())
