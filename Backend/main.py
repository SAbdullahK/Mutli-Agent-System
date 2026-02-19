import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import api  # make sure routers/api.py exists

app = FastAPI(
    title="Fin-AI Backend",
    version="1.0.0"
)

# Allow React frontend
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

# Proper CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(
    api.router,
    prefix="/api",
    tags=["API"]
)

# Health check route (important for testing server)
@app.get("/")
def root():
    return {"status": "Server is running successfully 🚀"}

# Run server
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
