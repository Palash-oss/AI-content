"""
List all available Gemini models with your API key
"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
print(f"API Key: {api_key[:15]}..." if api_key else "No API key found")

genai.configure(api_key=api_key)

print("\n" + "="*60)
print("Available Models:")
print("="*60)

try:
    models = genai.list_models()
    for model in models:
        if 'generateContent' in model.supported_generation_methods:
            print(f"\n[OK] {model.name}")
            print(f"   Display name: {model.display_name}")
            print(f"   Description: {model.description[:80]}...")
except Exception as e:
    print(f"\n[ERROR] Error listing models: {e}")
    print("\nYour API key is INVALID or EXPIRED!")
    print("\nGet a new key at:")
    print("https://aistudio.google.com/app/apikey")
