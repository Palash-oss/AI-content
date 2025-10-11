#!/usr/bin/env python3
"""
Fresh test of content generation
"""
import asyncio
import sys
import os

# Add parent dir to path
sys.path.insert(0, os.path.dirname(__file__))

# Import fresh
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
        import traceback
        print(f"\n[ERROR] {e}")
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test())
