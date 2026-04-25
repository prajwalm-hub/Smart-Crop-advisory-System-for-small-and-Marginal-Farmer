from typing import Optional

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, field_validator

from services.crop_service import generate_crop_plan

router = APIRouter(prefix="/generate-crop-plan", tags=["Crop Plan"])

VALID_SEASONS    = {"Kharif", "Rabi", "Zaid", "Annual"}
VALID_IRRIGATION = {"drip", "sprinkler", "flood", "rainfed", "none"}


class CropPlanRequest(BaseModel):
    crop:            str           = Field(..., example="Cotton")
    location:        Optional[str] = Field(None, example="Nagpur, Maharashtra")
    season:          str           = Field(..., example="Kharif")
    irrigation_type: str           = Field(..., example="drip")
    temperature:     float         = Field(..., ge=-10, le=60,  example=28.5)
    humidity:        float         = Field(..., ge=0,   le=100, example=65.0)
    rainfall:        float         = Field(..., ge=0,   le=5000, example=900.0)
    soil_type:       Optional[str] = Field(None, example="Black Soil")
    soil_moisture:   Optional[str] = Field(None, example="normal")  # dry / normal / wet

    @field_validator("season")
    @classmethod
    def validate_season(cls, v):
        if v not in VALID_SEASONS:
            raise ValueError(f"season must be one of {VALID_SEASONS}")
        return v

    @field_validator("irrigation_type")
    @classmethod
    def validate_irrigation(cls, v):
        v_lower = v.lower()
        if v_lower not in VALID_IRRIGATION:
            raise ValueError(f"irrigation_type must be one of {VALID_IRRIGATION}")
        return v_lower

    @field_validator("crop")
    @classmethod
    def validate_crop(cls, v):
        if not v.strip():
            raise ValueError("crop name cannot be empty")
        return v.strip()


class CropPlanResponse(BaseModel):
    crop:                      str
    location:                  str
    season:                    str
    irrigation_type:           str
    expected_yield:            str
    fertilizer_recommendation: str
    best_sowing_month:         str
    water_requirement:         str
    crop_duration:             str
    confidence:                float
    confidence_label:          str
    alt_crops:                 list
    inputs:                    dict


@router.post("", response_model=CropPlanResponse,
             summary="Generate full crop plan with ML confidence")
async def generate_plan(body: CropPlanRequest):
    """
    Generate an AI-powered crop plan.

    - Uses the trained RandomForest model to estimate suitability confidence.
    - Enriches with domain knowledge (fertilizer, yield, sowing month).
    - Adjusts confidence based on irrigation type.
    """
    try:
        plan = generate_crop_plan(
            crop          = body.crop,
            location      = body.location,
            season        = body.season,
            irrigation    = body.irrigation_type,
            temperature   = body.temperature,
            humidity      = body.humidity,
            rainfall      = body.rainfall,
            soil_type     = body.soil_type,
            soil_moisture = body.soil_moisture,
        )
    except FileNotFoundError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Plan generation failed: {e}")

    return CropPlanResponse(**plan)
