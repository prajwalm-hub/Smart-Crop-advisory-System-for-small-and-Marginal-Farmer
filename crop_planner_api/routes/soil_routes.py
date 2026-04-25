from fastapi import APIRouter, File, HTTPException, UploadFile
from pydantic import BaseModel
from typing import List

from services.soil_service import get_suggested_crops, predict_soil

router = APIRouter(prefix="/predict-soil", tags=["Soil"])


class SoilCandidate(BaseModel):
    soil_type: str
    confidence: float


class SoilResponse(BaseModel):
    soil_type: str
    confidence: float
    candidates: List[SoilCandidate] = []


class CropSuggestionRequest(BaseModel):
    soil_type: str


class CropSuggestionResponse(BaseModel):
    soil_type: str
    suggested_crops: list[str]


@router.post("", response_model=SoilResponse, summary="Classify soil type from image")
async def predict_soil_type(image: UploadFile = File(...)):
    """
    Upload a soil image and get CNN-based soil classification.

    Returns:
    - **soil_type**: One of Alluvial soil / Black Soil / Clay soil / Red soil
    - **confidence**: Prediction confidence (0–1)
    """
    allowed = {"image/jpeg", "image/png", "image/webp", "image/jpg"}
    if image.content_type and image.content_type not in allowed:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{image.content_type}'. Use JPEG or PNG.",
        )

    image_bytes = await image.read()
    if len(image_bytes) > 10 * 1024 * 1024:  # 10 MB limit
        raise HTTPException(status_code=413, detail="Image too large (max 10 MB).")

    try:
        soil_type, confidence, candidates = predict_soil(image_bytes)
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {e}")

    return SoilResponse(
        soil_type=soil_type,
        confidence=round(confidence, 4),
        candidates=[SoilCandidate(**c) for c in candidates]
    )


# Separate endpoint for crop suggestions (can be called independently)
suggest_router = APIRouter(prefix="/suggest-crops", tags=["Soil"])


@suggest_router.post("", response_model=CropSuggestionResponse,
                     summary="Get crop suggestions for a soil type")
async def suggest_crops(body: CropSuggestionRequest):
    """
    Given a soil type, returns a list of suitable crops.
    """
    crops = get_suggested_crops(body.soil_type)
    if not crops:
        raise HTTPException(status_code=404, detail=f"No crop mapping for '{body.soil_type}'")
    return CropSuggestionResponse(soil_type=body.soil_type, suggested_crops=crops)
