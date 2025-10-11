"""
Direct Gemini API test to see the exact error
"""
import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("TESTING GEMINI API DIRECTLY")
print("=" * 60)

api_key = os.getenv("GEMINI_API_KEY")
print(f"\nAPI Key present: {'Yes' if api_key else 'No'}")
if api_key:
    print(f"API Key starts with: {api_key[:10]}...")

print("\nAttempting to import google.generativeai...")
try:
    import google.generativeai as genai
    print("✅ Import successful")
except Exception as e:
    print(f"❌ Import failed: {e}")
    print("\nRun: pip install google-generativeai")
    exit(1)

print("\nConfiguring Gemini API...")
try:
    genai.configure(api_key=api_key)
    print("✅ Configuration successful")
except Exception as e:
    print(f"❌ Configuration failed: {e}")
    exit(1)

print("\nCreating model...")
try:
    model = genai.GenerativeModel('gemini-pro')
    print("✅ Model created (using gemini-pro)")
except Exception as e:
    print(f"❌ Model creation failed: {e}")
    exit(1)

print("\nGenerating test content...")
try:
    response = model.generate_content("Write a short paragraph about AI in 2 sentences.")
    print("✅ Generation successful!")
    print("\nGenerated text:")
    print("-" * 60)
    print(response.text)
    print("-" * 60)
    print("\n✅ GEMINI API IS WORKING!")
except Exception as e:
    print(f"❌ Generation failed: {e}")
    print(f"\nError type: {type(e).__name__}")
    print("\nPossible issues:")
    print("1. Invalid API key")
    print("2. API key doesn't have proper permissions")
    print("3. Network connectivity issue")
    print("4. Gemini API service down")
    print("\nGet a new key at: https://makersuite.google.com/app/apikey")
    exit(1)

print("\n" + "=" * 60)
print("ALL TESTS PASSED - Backend should work now!")
print("=" * 60)
