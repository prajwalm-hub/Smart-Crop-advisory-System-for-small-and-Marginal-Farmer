"""
AI Crop Planner — FastAPI Microservice
Runs on port 8000 (Flask Flask app stays on 5000)

Start:
    cd crop_planner_api
    uvicorn main:app --reload --port 8000

Docs: http://localhost:8000/docs
"""
import os
import sys

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Make sure local packages resolve
sys.path.insert(0, os.path.dirname(__file__))

from routes.crop_routes import router as crop_router
from routes.soil_routes import router as soil_router
from routes.soil_routes import suggest_router

app = FastAPI(
    title="AI Crop Planner API",
    description=(
        "Microservice for:\n"
        "1. Soil type classification (CNN / MobileNetV2)\n"
        "2. Crop suggestion by soil type\n"
        "3. Full crop plan generation (RandomForest + knowledge base)"
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Allow requests from the Flask frontend (localhost:5000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5000", "http://127.0.0.1:5000", "*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(soil_router)
app.include_router(suggest_router)
app.include_router(crop_router)


@app.get("/", tags=["Health"])
def root():
    return {
        "service": "AI Crop Planner API",
        "status":  "running",
        "endpoints": [
            "POST /predict-soil       — classify soil image",
            "POST /suggest-crops      — get crops for soil type",
            "POST /generate-crop-plan — generate full crop plan",
        ],
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
