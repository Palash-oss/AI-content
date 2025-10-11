"""
Startup script for ContentAI FastAPI backend
"""
import uvicorn
import os

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    
    print("="*60)
    print("  ContentAI Backend - FastAPI + Google Gemini")
    print("="*60)
    print(f"🚀 Starting server on http://localhost:{port}")
    print(f"📚 API Documentation: http://localhost:{port}/docs")
    print(f"🔍 Health Check: http://localhost:{port}/api/health")
    print("="*60)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True,
        log_level="info"
    )
