
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Import API routers
from app.api.health import router as health_router
from app.api.resumes import router as resume_router
from app.api.matching import router as matching_router
# Create FastAPI application
app = FastAPI(
    title="HireSense AI",
    description="AI-Powered Recruitment and Resume Intelligence System",
    version="1.0.0"
)
# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Register API routers
app.include_router(health_router)
app.include_router(resume_router,prefix="/resumes",tags=["Resumes"])
app.include_router(matching_router, prefix="/matching", tags=["Matching"])

@app.get("/")
def home():
    return {
        "message": "Welcome to HireSense AI!",
        "status": "Backend is running successfully"
    }
