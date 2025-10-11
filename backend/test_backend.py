"""
Quick test script to verify backend is working
Run this to test registration endpoint
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_health():
    """Test health endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        print("✅ Health Check:", response.json())
        return True
    except Exception as e:
        print("❌ Health Check Failed:", str(e))
        return False

def test_register():
    """Test registration endpoint"""
    test_user = {
        "name": "Test User",
        "email": "test@example.com",
        "password": "password123"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/auth/register",
            json=test_user,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\n📊 Status Code: {response.status_code}")
        
        if response.status_code == 200 or response.status_code == 201:
            print("✅ Registration Success!")
            print("Response:", json.dumps(response.json(), indent=2))
            return True
        else:
            print("❌ Registration Failed!")
            print("Error:", response.text)
            return False
            
    except Exception as e:
        print("❌ Request Failed:", str(e))
        return False

if __name__ == "__main__":
    print("="*50)
    print("  Backend Test Script")
    print("="*50)
    print()
    
    # Test health
    if test_health():
        print()
        # Test registration
        test_register()
    else:
        print("\n⚠️  Backend is not running!")
        print("Start it with: python start.py")
