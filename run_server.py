import uvicorn
import os

if __name__ == "__main__":
    # Get the port from environment variable or default to 80
    port = int(os.getenv("PORT", 80))
    
    # Run the application
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=port,
        reload=False
    )