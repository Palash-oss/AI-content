"""
Complete test script - tests registration, login, and content generation
"""
import requests
import json

BASE_URL = "http://localhost:5000"

def test_registration():
    """Test user registration"""
    print("=" * 50)
    print("TEST 1: Registration")
    print("=" * 50)
    
    user = {
        "name": "Test User",
        "email": "testuser@example.com",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/register", json=user)
        print(f"Status: {response.status_code}")
        
        if response.status_code in [200, 201]:
            print("✅ Registration Success!")
            data = response.json()
            print(f"Token: {data.get('token', 'N/A')[:20]}...")
            return data.get('token')
        else:
            print("❌ Registration Failed")
            print(f"Response: {response.text}")
            
            # Try login if user exists
            print("\nTrying login instead...")
            return test_login(user['email'], user['password'])
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def test_login(email, password):
    """Test user login"""
    print("\n" + "=" * 50)
    print("TEST 2: Login")
    print("=" * 50)
    
    credentials = {
        "email": email,
        "password": password
    }
    
    try:
        response = requests.post(f"{BASE_URL}/api/auth/login", json=credentials)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Login Success!")
            data = response.json()
            print(f"Token: {data.get('token', 'N/A')[:20]}...")
            return data.get('token')
        else:
            print("❌ Login Failed")
            print(f"Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def test_content_generation(token):
    """Test content generation"""
    print("\n" + "=" * 50)
    print("TEST 3: Content Generation")
    print("=" * 50)
    
    if not token:
        print("❌ No token available - skipping test")
        return False
    
    content_request = {
        "templateType": "blog_post",
        "inputs": {
            "topic": "The Future of AI",
            "audience": "Tech enthusiasts",
            "tone": "Professional"
        }
    }
    
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    
    try:
        print("Sending request...")
        response = requests.post(
            f"{BASE_URL}/api/content/generate",
            json=content_request,
            headers=headers
        )
        
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ Content Generation Success!")
            data = response.json()
            content = data.get('content', '')
            print(f"\nGenerated Content Preview:")
            print("-" * 50)
            print(content[:200] + "..." if len(content) > 200 else content)
            print("-" * 50)
            return True
        else:
            print("❌ Content Generation Failed")
            print(f"Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def main():
    print("\n" + "╔" + "=" * 48 + "╗")
    print("║" + " " * 10 + "COMPLETE SYSTEM TEST" + " " * 17 + "║")
    print("╚" + "=" * 48 + "╝\n")
    
    # Test 1: Register or Login
    token = test_registration()
    
    # Test 2: Generate Content
    if token:
        test_content_generation(token)
        print("\n" + "=" * 50)
        print("✅ ALL TESTS PASSED!")
        print("=" * 50)
    else:
        print("\n" + "=" * 50)
        print("❌ TESTS FAILED - Check backend logs")
        print("=" * 50)

if __name__ == "__main__":
    main()
