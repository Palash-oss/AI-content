from jose import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials, OAuth2PasswordBearer
import firebase_admin
from firebase_admin import credentials, auth
import os

# Security scheme
security = HTTPBearer()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

firebase_enabled = False

def _init_firebase_app():
    global firebase_enabled
    try:
        firebase_admin.get_app()
        firebase_enabled = True
        return
    except ValueError:
        pass

    project_id = os.getenv("FIREBASE_PROJECT_ID")
    private_key_id = os.getenv("FIREBASE_PRIVATE_KEY_ID")
    private_key = os.getenv("FIREBASE_PRIVATE_KEY")
    client_email = os.getenv("FIREBASE_CLIENT_EMAIL")
    client_id = os.getenv("FIREBASE_CLIENT_ID")

    if not all([project_id, private_key_id, private_key, client_email, client_id]):
        print("⚠️  Firebase env vars missing; Firebase authentication will not be available")
        return

    private_key_processed = private_key.replace("\\n", "\n")

    cred = credentials.Certificate(
        {
            "type": "service_account",
            "project_id": project_id,
            "private_key_id": private_key_id,
            "private_key": private_key_processed,
            "client_email": client_email,
            "client_id": client_id,
            "auth_uri": "https://accounts.google.com/o/oauth2/auth",
            "token_uri": "https://oauth2.googleapis.com/token",
            "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
            "client_x509_cert_url": f"https://www.googleapis.com/robot/v1/metadata/x509/{client_email}",
        }
    )
    firebase_admin.initialize_app(cred)
    firebase_enabled = True
    print(f"✅ Firebase Admin initialized for project: {project_id}")

_init_firebase_app()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    """Get current user from Firebase token"""
    if not firebase_enabled:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Firebase authentication not configured",
        )

    token = credentials.credentials

    try:
        decoded_token = auth.verify_id_token(token)
        return {
            "uid": decoded_token.get("uid"),
            "id": decoded_token.get("uid"),
            "email": decoded_token.get("email"),
            "name": decoded_token.get(
                "name",
                decoded_token.get("email", "User").split("@")[0] if decoded_token.get("email") else "User",
            ),
        }
    except auth.ExpiredIdTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except auth.InvalidIdTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except Exception as e:
        print(f"❌ Firebase token verification failed: {type(e).__name__}: {e}")
        try:
            claims = jwt.get_unverified_claims(token)
            print(
                "🔍 Token claims summary:",
                {
                    "aud": claims.get("aud"),
                    "iss": claims.get("iss"),
                    "sub": claims.get("sub"),
                    "exp": claims.get("exp"),
                },
            )
            print(f"🔧 Backend configured project: {os.getenv('FIREBASE_PROJECT_ID')}")
        except Exception as parse_error:
            print(f"⚠️ Unable to decode token claims: {parse_error}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token verification failed",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_current_user_firebase(token: str = Depends(oauth2_scheme)):
    """Get current user from Firebase token (OAuth2 scheme)"""
    if not firebase_enabled:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Firebase authentication not configured",
        )
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        decoded_token = auth.verify_id_token(token)
        return {
            "uid": decoded_token.get("uid"),
            "id": decoded_token.get("uid"),
            "email": decoded_token.get("email"),
            "name": decoded_token.get(
                "name",
                decoded_token.get("email", "User").split("@")[0] if decoded_token.get("email") else "User",
            ),
        }
    except auth.ExpiredIdTokenError:
        print("❌ Auth Error: Expired token")
        raise credentials_exception
    except auth.InvalidIdTokenError as e:
        print(f"❌ Auth Error: Invalid token: {e}")
        raise credentials_exception
    except Exception as e:
        print(f"❌ An unexpected error occurred during authentication: {e}")
        try:
            claims = jwt.get_unverified_claims(token)
            print(
                "🔍 Token claims summary:",
                {
                    "aud": claims.get("aud"),
                    "iss": claims.get("iss"),
                    "sub": claims.get("sub"),
                    "exp": claims.get("exp"),
                },
            )
            print(f"🔧 Backend configured project: {os.getenv('FIREBASE_PROJECT_ID')}")
        except Exception as parse_error:
            print(f"⚠️ Unable to decode token claims: {parse_error}")
        raise credentials_exception
