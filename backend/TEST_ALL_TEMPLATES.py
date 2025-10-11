#!/usr/bin/env python3
"""
Comprehensive test for ALL templates
This will test every single template type to ensure they all work
"""
import asyncio
from services.gemini_service import gemini_service

async def test_template(template_name, template_type, inputs):
    """Test a single template"""
    print(f"\n{'='*70}")
    print(f"Testing: {template_name}")
    print(f"{'='*70}")
    print(f"Inputs: {inputs}")
    
    try:
        result = await gemini_service.generate_with_template(
            template_type=template_type,
            inputs=inputs
        )
        
        content = result.get('content', '')
        if content:
            print(f"\n✅ SUCCESS - Generated {len(content)} characters")
            print(f"Preview: {content[:150]}...")
            return True
        else:
            error = result.get('error', 'Unknown error')
            print(f"\n❌ FAILED - {error}")
            return False
    except Exception as e:
        print(f"\n❌ EXCEPTION - {str(e)}")
        return False

async def main():
    print("="*70)
    print(" TESTING ALL TEMPLATES")
    print("="*70)
    print(f"\nModel: {gemini_service.model_name}")
    print(f"Ready: {gemini_service.ready}")
    
    results = {}
    
    # Test 1: Blog Post
    results['blog_post'] = await test_template(
        "Blog Post",
        "blog_post",
        {
            "topic": "The Future of AI in 2025",
            "audience": "tech enthusiasts",
            "tone": "Professional"
        }
    )
    
    # Test 2: Social Media
    results['social_media'] = await test_template(
        "Social Media Post",
        "social_media",
        {
            "topic": "AI productivity tools",
            "platform": "Twitter",
            "style": "Engaging"
        }
    )
    
    # Test 3: Email
    results['email'] = await test_template(
        "Email Campaign",
        "email",
        {
            "subject": "New Product Launch",
            "purpose": "Announce our new AI assistant",
            "emailType": "Marketing",
            "tone": "Professional"
        }
    )
    
    # Test 4: Product Description
    results['product_description'] = await test_template(
        "Product Description",
        "product_description",
        {
            "productName": "SmartWatch Pro",
            "features": "Heart rate monitoring, GPS tracking, 7-day battery life",
            "audience": "fitness enthusiasts",
            "tone": "Persuasive"
        }
    )
    
    # Test 5: Ad Copy
    results['ad_copy'] = await test_template(
        "Ad Copy",
        "ad_copy",
        {
            "product": "AI Writing Assistant",
            "platform": "Google Ads",
            "cta": "Start Free Trial",
            "tone": "Compelling"
        }
    )
    
    # Test 6: SEO Content
    results['seo_content'] = await test_template(
        "SEO Content",
        "seo_content",
        {
            "keywords": "AI content generation, automated writing",
            "topic": "How AI is transforming content creation",
            "wordCount": "500"
        }
    )
    
    # Test 7: Video Script
    results['video_script'] = await test_template(
        "Video Script",
        "video_script",
        {
            "topic": "Getting Started with AI Tools",
            "duration": "3",
            "style": "Educational"
        }
    )
    
    # Test 8: Landing Page
    results['landing_page'] = await test_template(
        "Landing Page Copy",
        "landing_page",
        {
            "product": "AI Content Platform",
            "benefits": "Save time, boost productivity, create engaging content",
            "cta": "Sign Up Now"
        }
    )
    
    # Summary
    print("\n" + "="*70)
    print(" RESULTS SUMMARY")
    print("="*70)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for template, success in results.items():
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} - {template}")
    
    print("\n" + "="*70)
    print(f" {passed}/{total} templates working ({passed/total*100:.0f}%)")
    print("="*70)
    
    if passed == total:
        print("\n🎉 ALL TEMPLATES ARE WORKING PERFECTLY!")
    else:
        print(f"\n⚠️  {total - passed} template(s) failed. Check errors above.")

if __name__ == "__main__":
    asyncio.run(main())
