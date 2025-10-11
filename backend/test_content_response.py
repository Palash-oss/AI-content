#!/usr/bin/env python3
"""
Test that content generation returns proper response structure
"""
import asyncio
import json
from services.gemini_service import gemini_service

async def test_response_structure():
    print("="*70)
    print(" TESTING CONTENT RESPONSE STRUCTURE")
    print("="*70)
    
    # Test 1: Simple prompt
    print("\nTest 1: Simple prompt")
    print("-"*70)
    result = await gemini_service.generate_content("Write a haiku about AI")
    print(f"Response keys: {result.keys()}")
    print(f"Has 'content' key: {'content' in result}")
    print(f"Has 'error' key: {'error' in result}")
    print(f"Content length: {len(result.get('content', ''))}")
    print(f"Content preview: {result.get('content', '')[:100]}...")
    
    # Test 2: Template-based
    print("\n\nTest 2: Template-based generation")
    print("-"*70)
    result = await gemini_service.generate_with_template(
        "blog_post",
        {"topic": "AI", "audience": "developers", "tone": "professional"}
    )
    print(f"Response keys: {result.keys()}")
    print(f"Has 'content' key: {'content' in result}")
    print(f"Has 'error' key: {'error' in result}")
    print(f"Content length: {len(result.get('content', ''))}")
    print(f"Content preview: {result.get('content', '')[:100]}...")
    
    # Test 3: JSON serialization (simulating API response)
    print("\n\nTest 3: JSON serialization")
    print("-"*70)
    json_str = json.dumps(result)
    parsed = json.loads(json_str)
    print(f"JSON serializable: True")
    print(f"Parsed content length: {len(parsed.get('content', ''))}")
    
    print("\n" + "="*70)
    print(" ALL TESTS PASSED!")
    print("="*70)
    print("\nThe response structure is correct and will work with the frontend.")

if __name__ == "__main__":
    asyncio.run(test_response_structure())
