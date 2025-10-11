from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
# import firebase_admin
# from firebase_admin import credentials, auth
import os

# JWT settings
SECRET_KEY = os.getenv("JWT_SECRET", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_DAYS = 7

# Security scheme
security = HTTPBearer()

# Initialize Firebase Admin SDK
# if not firebase_admin._apps:
#     try:
#         cred = credentials.Certificate({
#             "type": "service_account",
#             "project_id": os.getenv("FIREBASE_PROJECT_ID"),
#             "private_key_id": os.getenv("FIREBASE_PRIVATE_KEY_ID"),
#             "private_key": os.getenv("FIREBASE_PRIVATE_KEY", "").replace('\\n', '\n'),
#             "client_email": os.getenv("FIREBASE_CLIENT_EMAIL"),
#             "client_id": os.getenv("FIREBASE_CLIENT_ID"),
#             "auth_uri": "https://accounts.google.com/o/oauth2/auth",
#             "token_uri": "https://oauth2.googleapis.com/token",
#             "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
#             "client_x509_cert_url": os.getenv("FIREBASE_CERT_URL")
#         })
#         firebase_admin.initialize_app(cred)
#         print("✅ Firebase Admin SDK initialized successfully")
#         print(f"   Project: {os.getenv('FIREBASE_PROJECT_ID')}")
#     except Exception as e:
#         print(f"❌ Failed to initialize Firebase Admin SDK: {e}")
#         raise e

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def get_password_hash(password: str) -> str:
    """Hash a password using bcrypt"""
    # Truncate password to 72 bytes as per bcrypt limitation
    password_bytes = password.encode('utf-8')[:72]
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    return hashed.decode('utf-8')

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_token(token: str) -> dict:
    """Decode and verify JWT token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    """Get current user from JWT token"""
    token = credentials.credentials
    payload = decode_token(token)
    
    user_id = payload.get("id")
    user_email = payload.get("email")
    
    if user_id is None or user_email is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Extract name from email if not provided
    user_name = payload.get("name", user_email.split("@")[0] if user_email else "User")
    
    return {"id": user_id, "email": user_email, "name": user_name}

# Firebase-based auth function - commented out for now
# async def get_current_user_firebase(credentials: HTTPAuthorizationCredentials = Depends(security)):
#     """Verify Firebase ID token and return user info"""
#     try:
#         token = credentials.credentials
#         decoded_token = auth.verify_id_token(token)
#         
#         print(f"✅ User authenticated: {decoded_token.get('email')}")
#         
#         return {
#             "uid": decoded_token["uid"],
#             "email": decoded_token.get("email"),
#             "name": decoded_token.get("name", decoded_token.get("email", "").split("@")[0])
#         }
#     except Exception as e:
#         print(f"❌ Auth error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_403_FORBIDDEN,
#             detail="Not authenticated"
#         )
