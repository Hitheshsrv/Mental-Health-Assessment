from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Mental Health Analyzer API",
    description="API for analyzing mental health indicators through social media writing patterns",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Welcome to Mental Health Analyzer API"}

# Import and include routers here
# Example:
# from app.routes import analysis, auth
# app.include_router(analysis.router)
# app.include_router(auth.router)