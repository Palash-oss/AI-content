#!/usr/bin/env python3
"""
Debug: Print the prompts being generated for each template
"""
from services.gemini_service import gemini_service

# Test each template
templates = [
    ("blog_post", {"topic": "AI", "audience": "general", "tone": "Professional"}),
    ("social_media", {"topic": "AI", "platform": "Twitter", "style": "Engaging"}),
    ("email", {"subject": "Test", "purpose": "Test", "emailType": "Marketing"}),
]

print("="*70)
print(" GENERATED PROMPTS")
print("="*70)

for template_type, inputs in templates:
    print(f"\n{template_type.upper()}:")
    print("-"*70)
    prompt = gemini_service._build_prompt(template_type, inputs)
    print(prompt)
    print("-"*70)
