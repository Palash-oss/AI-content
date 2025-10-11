"""
Test generation with safety settings
"""
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel(model_name)
    
    response = model.generate_content(
        "Write a short haiku about AI",
        generation_config={
            "max_output_tokens": 100,
            "temperature": 0.7,
        },
        safety_settings=[
            {
                "category": "HARM_CATEGORY_HARASSMENT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_HATE_SPEECH",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "threshold": "BLOCK_NONE"
            },
            {
                "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
                "threshold": "BLOCK_NONE"
            },
        ]
    )
    
    print("Response received!")
    print(f"Has candidates: {bool(response.candidates)}")
    
    if response.candidates:
        print(f"Number of candidates: {len(response.candidates)}")
        candidate = response.candidates[0]
        
        print(f"Has content: {hasattr(candidate, 'content')}")
        if hasattr(candidate, 'content'):
            content = candidate.content
            print(f"Has parts: {hasattr(content, 'parts')}")
            
            if hasattr(content, 'parts') and content.parts:
                print(f"Number of parts: {len(content.parts)}")
                part = content.parts[0]
                
                print(f"Has text: {hasattr(part, 'text')}")
                if hasattr(part, 'text'):
                    text = part.text
                    print(f"\n=== GENERATED TEXT ===")
                    print(text)
                else:
                    print("Part has no text attribute!")
                    print(f"Part dir: {dir(part)}")
            else:
                print("Content has no parts!")
    else:
        print("No candidates in response!")
        
except Exception as e:
    import traceback
    print(f"[ERROR] {e}")
    traceback.print_exc()
