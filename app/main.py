from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from app.database import Base, engine
import app.models

from app.routers import auth, patients, reports, admin, ai_placeholder

Base.metadata.create_all(bind=engine)

app = FastAPI(title="HDIMS API", description="Health Data Information and Management System", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("uploads", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(auth.router)
app.include_router(patients.router)
app.include_router(reports.router)
app.include_router(admin.router)
app.include_router(ai_placeholder.router)

@app.get("/")
def root():
    return {"message": "HDIMS API running", "docs": "/docs"}