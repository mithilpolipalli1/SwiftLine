from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import os

from database import engine, Base
import models  # registers all models
from routes import auth, user, plans

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SwiftLine API",
    description="SwiftLine customer portal built with FastAPI + PostgreSQL",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router,  prefix="/api/auth",  tags=["Authentication"])
app.include_router(user.router,  prefix="/api/user",  tags=["User"])
app.include_router(plans.router, prefix="/api/plans", tags=["Plans"])

FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

@app.get("/", include_in_schema=False)
async def root():
    return FileResponse(os.path.join(FRONTEND_DIR, "index.html"))

@app.get("/dashboard", include_in_schema=False)
async def dashboard():
    return FileResponse(os.path.join(FRONTEND_DIR, "dashboard.html"))

@app.get("/plans", include_in_schema=False)
async def plans_page():
    return FileResponse(os.path.join(FRONTEND_DIR, "plans.html"))

@app.get("/profile", include_in_schema=False)
async def profile_page():
    return FileResponse(os.path.join(FRONTEND_DIR, "profile.html"))

@app.get("/health")
async def health():
    return JSONResponse({"status": "ok", "message": "Customer Portal API is running"})
