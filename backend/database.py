from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

print("🔄 Initializing MongoDB client...")

# MongoDB connection
MONGODB_URI = os.getenv("MONGODB_URI")
client = None
db = None

# Collections
users_collection = None
content_collection = None
templates_collection = None
brand_collection = None

async def connect_to_mongo():
    """Connect to MongoDB"""
    global client, db, users_collection, content_collection, templates_collection, brand_collection
    
    try:
        print(f"🔗 Connecting to MongoDB...")
        client = AsyncIOMotorClient(MONGODB_URI)
        
        # Test connection
        await client.admin.command('ping')
        
        db = client.contentai
        users_collection = db.users
        content_collection = db.content
        templates_collection = db.templates
        brand_collection = db.brand_voices
        
        print("✅ MongoDB connected successfully!")
        print(f"📊 Database: contentai")
        
    except Exception as e:
        print(f"❌ MongoDB connection failed: {e}")
        raise

async def close_mongo_connection():
    """Close MongoDB connection"""
    global client
    
    if client:
        client.close()
        print("👋 MongoDB connection closed")