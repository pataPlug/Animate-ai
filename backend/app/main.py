from __future__ import annotations
import os
from typing import Literal
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

APP_VERSION = "0.1.0"
app = FastAPI(title="Animate API", version=APP_VERSION, description="API foundation for Animate's independent image and video platform.")
origins = [item.strip() for item in os.getenv("ALLOWED_ORIGINS", "*").split(",") if item.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins or ["*"], allow_credentials=False, allow_methods=["GET", "POST", "OPTIONS"], allow_headers=["*"])

class GenerationRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=5000)
    mode: Literal["text-to-image", "image-to-image", "text-to-video", "image-to-video"]
    aspect_ratio: Literal["1:1", "16:9", "9:16", "4:3", "3:4"] = "16:9"
    quality: Literal["standard", "high"] = "standard"

@app.get("/")
def root():
    return {"service": "Animate API", "version": APP_VERSION, "docs": "/docs"}

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "animate-api", "version": APP_VERSION}

@app.get("/api/v1/capabilities")
def capabilities():
    return {"image_generation": {"available": False, "provider": None}, "video_generation": {"available": False, "provider": None}, "reason": "The Animate model inference worker has not been connected yet.", "api_version": "v1"}

@app.get("/api/v1/models")
def models():
    return {"models": [{"id": "animate-image", "name": "Animate Image", "modality": "image", "status": "planned"}, {"id": "animate-video", "name": "Animate Video", "modality": "video", "status": "planned"}, {"id": "animate-director", "name": "Animate Director", "modality": "orchestration", "status": "planned"}]}

@app.post("/api/v1/generations")
def create_generation(request: GenerationRequest):
    del request
    raise HTTPException(status_code=503, detail="Generation is not available yet. Configure the Animate inference worker before submitting requests.")
