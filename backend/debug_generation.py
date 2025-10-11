"""
Debug content generation to see what's happening
"""
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

print(f"API Key: {api_key[:15]}...")
print(f"Model: {model_name}")

genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel(model_name)
    print(f"\nModel created: {model_name}")
    
    response = model.generate_content("Write a short haiku about AI")
    
    print("\n=== RAW RESPONSE ===")
    print(f"Response type: {type(response)}")
    print(f"Has candidates: {hasattr(response, 'candidates')}")
    
    if hasattr(response, 'candidates'):
        print(f"Candidates count: {len(response.candidates) if response.candidates else 0}")
        
        if response.candidates:
            candidate = response.candidates[0]
            print(f"\nFirst candidate:")
            print(f"  - Type: {type(candidate)}")
            print(f"  - Has content: {hasattr(candidate, 'content')}")
            
            if hasattr(candidate, 'content'):
                content = candidate.content
                print(f"  - Content type: {type(content)}")
                print(f"  - Has parts: {hasattr(content, 'parts')}")
                
                if hasattr(content, 'parts'):
                    print(f"  - Parts count: {len(content.parts) if content.parts else 0}")
                    
                    if content.parts:
                        part = content.parts[0]
                        print(f"  - First part type: {type(part)}")
                        print(f"  - Has text: {hasattr(part, 'text')}")
                        
                        if hasattr(part, 'text'):
                            print(f"\n=== GENERATED TEXT ===")
                            print(part.text)
    
    # Try the simple way
    print("\n=== USING response.text ===")
    print(response.text)
    
except Exception as e:
    import traceback
    print(f"\n[ERROR] {e}")
    traceback.print_exc()
