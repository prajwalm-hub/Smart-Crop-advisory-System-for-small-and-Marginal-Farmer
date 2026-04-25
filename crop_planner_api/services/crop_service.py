"""
Crop plan generation service.
Loads the trained RandomForest model and enriches output with domain knowledge.
"""
import json
import os
from functools import lru_cache
from typing import Optional

import joblib
import numpy as np

MODEL_PATH   = os.path.join(os.path.dirname(__file__), "..", "models", "crop_plan_model.pkl")
ENCODER_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "crop_label_encoder.pkl")
KB_PATH      = os.path.join(os.path.dirname(__file__), "..", "models", "crop_knowledge.json")

# Seasonal temperature/rainfall bands for suitability scoring
SEASON_RANGES = {
    "Kharif":  {"temp": (22, 40), "rain": (600, 2000)},
    "Rabi":    {"temp": (10, 25), "rain": (100, 600)},
    "Zaid":    {"temp": (25, 45), "rain": (50, 400)},
    "Annual":  {"temp": (15, 40), "rain": (200, 2000)},
}

IRRIGATION_MULTIPLIER = {
    "drip":      1.15,
    "sprinkler": 1.10,
    "flood":     1.00,
    "rainfed":   0.90,
    "none":      0.90,
}

# Soil-moisture confidence adjustment
MOISTURE_ADJUSTMENT = {
    "dry":    -0.05,
    "normal":  0.00,
    "wet":     0.03,
}

# Crops that prefer wet / dry conditions
WET_CROPS  = {"rice", "jute", "sugarcane"}
DRY_CROPS  = {"millets", "groundnut", "ragi", "sorghum", "bajra"}

# ── Fertilizer table: crop → soil_type → season → NPK string ──────────────
# Falls back from (crop, soil, season) → (crop, soil) → (crop,) → generic
FERTILIZER_TABLE = {
    "rice": {
        "alluvial soil": {"kharif": "N:120 P:60 K:60 kg/ha + Zinc sulfate 25 kg/ha",
                          "default": "N:100 P:50 K:50 kg/ha"},
        "clay soil":     {"kharif": "N:100 P:40 K:40 kg/ha + Organic manure 5 t/ha",
                          "default": "N:90 P:40 K:40 kg/ha"},
        "default": "N:100 P:50 K:50 kg/ha",
    },
    "wheat": {
        "alluvial soil": {"rabi": "N:120 P:60 K:40 kg/ha (split 2 doses)",
                          "default": "N:100 P:50 K:30 kg/ha"},
        "black soil":    {"rabi": "N:80 P:40 K:30 kg/ha + FYM 10 t/ha",
                          "default": "N:80 P:40 K:30 kg/ha"},
        "default": "N:100 P:50 K:30 kg/ha",
    },
    "cotton": {
        "black soil":    {"kharif": "N:100 P:50 K:50 kg/ha + Boron 1 kg/ha",
                          "default": "N:90 P:45 K:45 kg/ha"},
        "red soil":      {"kharif": "N:120 P:60 K:60 kg/ha + FYM 5 t/ha",
                          "default": "N:100 P:50 K:50 kg/ha"},
        "default": "N:100 P:50 K:50 kg/ha",
    },
    "sugarcane": {
        "alluvial soil": {"default": "N:250 P:85 K:120 kg/ha (split 3 doses)"},
        "black soil":    {"default": "N:200 P:80 K:100 kg/ha"},
        "default": "N:250 P:85 K:120 kg/ha",
    },
    "maize": {
        "red soil":      {"kharif": "N:120 P:60 K:40 kg/ha + Zinc 5 kg/ha",
                          "default": "N:100 P:50 K:30 kg/ha"},
        "alluvial soil": {"default": "N:130 P:65 K:45 kg/ha"},
        "default": "N:120 P:60 K:40 kg/ha",
    },
    "groundnut": {
        "red soil":      {"kharif": "N:25 P:50 K:50 kg/ha + Gypsum 250 kg/ha",
                          "default": "N:20 P:40 K:40 kg/ha"},
        "sandy soil":    {"default": "N:20 P:40 K:40 kg/ha + Gypsum 200 kg/ha"},
        "default": "N:25 P:50 K:50 kg/ha",
    },
    "potato": {
        "alluvial soil": {"rabi": "N:180 P:90 K:150 kg/ha (hilling dosing)",
                          "default": "N:150 P:80 K:120 kg/ha"},
        "loamy soil":    {"default": "N:160 P:80 K:130 kg/ha"},
        "default": "N:180 P:90 K:150 kg/ha",
    },
    "soybean": {
        "black soil":    {"kharif": "N:30 P:60 K:40 kg/ha + Rhizobium seed treatment",
                          "default": "N:25 P:50 K:30 kg/ha"},
        "default": "N:30 P:60 K:40 kg/ha",
    },
    "millets": {
        "red soil":      {"kharif": "N:60 P:30 K:30 kg/ha",
                          "default": "N:50 P:25 K:25 kg/ha"},
        "default": "N:60 P:30 K:30 kg/ha",
    },
    "default": "NPK 60-30-30 kg/ha",
}


@lru_cache(maxsize=1)
def _load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Crop model not found: {MODEL_PATH}\n"
            "Run:  python train_crop_model.py"
        )
    return joblib.load(MODEL_PATH)


@lru_cache(maxsize=1)
def _load_encoder():
    if not os.path.exists(ENCODER_PATH):
        raise FileNotFoundError(
            f"Label encoder not found: {ENCODER_PATH}\n"
            "Run:  python train_crop_model.py"
        )
    return joblib.load(ENCODER_PATH)


@lru_cache(maxsize=1)
def _load_knowledge() -> dict:
    if os.path.exists(KB_PATH):
        with open(KB_PATH) as f:
            return json.load(f)
    return {}


def _suitability_score(crop: str, temperature: float, humidity: float,
                        rainfall: float, season: str) -> float:
    """
    Heuristic suitability of (temp, humidity, rainfall, season) for the crop.
    Returns 0.0–1.0. Combined with model probability for final confidence.
    """
    score = 0.5
    sr = SEASON_RANGES.get(season, SEASON_RANGES["Annual"])
    t_min, t_max = sr["temp"]
    r_min, r_max = sr["rain"]

    if t_min <= temperature <= t_max:
        score += 0.2
    elif abs(temperature - t_min) < 5 or abs(temperature - t_max) < 5:
        score += 0.1

    if r_min <= rainfall <= r_max:
        score += 0.2
    elif abs(rainfall - r_min) < 100 or abs(rainfall - r_max) < 100:
        score += 0.1

    if 40 <= humidity <= 80:
        score += 0.1

    return min(score, 0.99)


def _get_fertilizer(crop: str, soil_type: Optional[str], season: str) -> str:
    """Look up NPK recommendation from FERTILIZER_TABLE."""
    crop_key  = crop.lower()
    soil_key  = (soil_type or "").lower().strip()
    season_key = season.lower()

    crop_data = FERTILIZER_TABLE.get(crop_key)
    if not crop_data:
        # partial match
        for k in FERTILIZER_TABLE:
            if k != "default" and k in crop_key:
                crop_data = FERTILIZER_TABLE[k]
                break
    if not crop_data:
        return FERTILIZER_TABLE["default"]

    # soil-level match
    soil_data = crop_data.get(soil_key)
    if not soil_data:
        for k in crop_data:
            if k != "default" and k in soil_key:
                soil_data = crop_data[k]
                break
    if not soil_data:
        soil_data = crop_data.get("default")
        if isinstance(soil_data, str):
            return soil_data
        if not soil_data:
            return FERTILIZER_TABLE["default"]

    if isinstance(soil_data, str):
        return soil_data

    # season-level match
    rec = soil_data.get(season_key) or soil_data.get("default", FERTILIZER_TABLE["default"])
    return rec


def generate_crop_plan(
    crop: str,
    location: Optional[str],
    season: str,
    irrigation: str,
    temperature: float,
    humidity: float,
    rainfall: float,
    soil_type: Optional[str] = None,
    soil_moisture: Optional[str] = None,
) -> dict:
    """
    Returns a full crop plan dict.
    Uses RandomForest to get ML confidence, enriches with knowledge base.
    """
    model   = _load_model()
    encoder = _load_encoder()
    kb      = _load_knowledge()

    # ── ML confidence ──────────────────────────────────────────────────────
    features = np.array([[70, 45, 45, temperature, humidity, 6.5, rainfall]])
    proba = model.predict_proba(features)[0]

    crop_norm = crop.strip().capitalize()
    ml_confidence = 0.75
    try:
        classes = list(encoder.classes_)
        matches = [i for i, c in enumerate(classes) if c.lower() == crop_norm.lower()]
        if matches:
            ml_confidence = float(proba[matches[0]])
    except Exception:
        pass

    # Blend ML confidence with season suitability
    suit = _suitability_score(crop_norm, temperature, humidity, rainfall, season)
    confidence = round(0.6 * ml_confidence + 0.4 * suit, 3)
    confidence = max(0.50, min(confidence, 0.99))

    # Soil moisture adjustment
    moisture_adj = MOISTURE_ADJUSTMENT.get((soil_moisture or "normal").lower(), 0.0)
    crop_lower = crop_norm.lower()
    if soil_moisture == "wet" and crop_lower in WET_CROPS:
        moisture_adj += 0.05
    elif soil_moisture == "dry" and crop_lower in DRY_CROPS:
        moisture_adj += 0.05
    elif soil_moisture == "wet" and crop_lower in DRY_CROPS:
        moisture_adj -= 0.08
    elif soil_moisture == "dry" and crop_lower in WET_CROPS:
        moisture_adj -= 0.08
    confidence = round(max(0.40, min(confidence + moisture_adj, 0.99)), 3)

    # Irrigation adjustment
    irr_factor = IRRIGATION_MULTIPLIER.get(irrigation.lower(), 1.0)
    confidence_adj = round(min(confidence * irr_factor, 0.99), 3)

    # Confidence label
    pct = round(confidence_adj * 100)
    if pct >= 80:
        confidence_label = "Highly Recommended"
    elif pct >= 60:
        confidence_label = "Good Match"
    else:
        confidence_label = "Consider Alternatives"

    # Alt crops from soil type (shown when confidence < 60%)
    from crop_planner_api.services.soil_service import get_suggested_crops
    alt_crops = []
    if pct < 60 and soil_type:
        all_suggestions = get_suggested_crops(soil_type)
        alt_crops = [c for c in all_suggestions if c.lower() != crop_norm.lower()][:3]

    # ── Knowledge base enrichment ──────────────────────────────────────────
    info = kb.get(crop_norm, kb.get(crop, {}))
    if not info:
        for k, v in kb.items():
            if k.lower() == crop_norm.lower():
                info = v
                break
    if not info:
        info = {
            "yield": "1.0–2.5 tons/acre",
            "sowing_month": "June–July (Kharif) / Oct–Nov (Rabi)",
            "water": "Medium",
            "duration": "90–120 days",
        }

    # Smart fertilizer from table (overrides KB generic value)
    smart_fertilizer = _get_fertilizer(crop_norm, soil_type, season)
    kb_fertilizer = info.get("fertilizer", "")
    fertilizer = smart_fertilizer if smart_fertilizer != FERTILIZER_TABLE["default"] else (kb_fertilizer or smart_fertilizer)

    return {
        "crop":                      crop_norm,
        "location":                  location or "Not specified",
        "season":                    season,
        "irrigation_type":           irrigation,
        "expected_yield":            info.get("yield", "N/A"),
        "fertilizer_recommendation": fertilizer,
        "best_sowing_month":         info.get("sowing_month", "N/A"),
        "water_requirement":         info.get("water", "Medium"),
        "crop_duration":             info.get("duration", "90–120 days"),
        "confidence":                confidence_adj,
        "confidence_label":          confidence_label,
        "alt_crops":                 alt_crops,
        "inputs": {
            "temperature":  temperature,
            "humidity":     humidity,
            "rainfall":     rainfall,
            "soil_type":    soil_type or "Not specified",
            "soil_moisture": soil_moisture or "normal",
        },
    }
