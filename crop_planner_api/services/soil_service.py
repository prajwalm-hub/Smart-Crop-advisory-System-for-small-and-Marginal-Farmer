"""
Soil classification service.
Loads the trained CNN model once at startup and exposes predict().
"""
import json
import os
from functools import lru_cache
from typing import Tuple

import numpy as np

MODEL_PATH   = os.path.join(os.path.dirname(__file__), "..", "models", "soil_model.h5")
CLASSES_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "soil_classes.json")

IMG_SIZE = 224

# Soil -> suitable crops mapping (uses actual dataset class names)
SOIL_CROP_MAP = {
    "Alluvial soil": ["Rice", "Wheat", "Sugarcane", "Cotton", "Maize", "Vegetables", "Potato"],
    "Black Soil":    ["Cotton", "Soybean", "Sugarcane", "Wheat", "Groundnut", "Sunflower"],
    "Clay soil":     ["Rice", "Wheat", "Jute", "Sugarcane", "Vegetables"],
    "Red soil":      ["Groundnut", "Millets", "Pulses", "Cotton", "Tobacco", "Ragi"],
    # keep these as fallbacks in case model returns a variant
    "Sandy Soil":    ["Watermelon", "Groundnut", "Potato", "Cassava"],
    "Loamy Soil":    ["Wheat", "Maize", "Vegetables", "Soybean", "Legumes"],
}

# Flag indicating whether model load succeeded or we are in heuristic-only mode
_MODEL_LOAD_FAILED = False


@lru_cache(maxsize=1)
def _load_classes():
    if os.path.exists(CLASSES_PATH):
        with open(CLASSES_PATH) as f:
            return json.load(f)
    # Fallback order matches ImageDataGenerator alphabetical sort
    return {"0": "Alluvial soil", "1": "Black Soil", "2": "Clay soil", "3": "Red soil"}


@lru_cache(maxsize=1)
def _load_model():
    """
    Load TF model once; cached across requests.
    Uses h5py direct loading like the disease detection fix.
    """
    global _MODEL_LOAD_FAILED
    import tensorflow as tf
    import h5py
    import numpy as np_load

    if not os.path.exists(MODEL_PATH):
        _MODEL_LOAD_FAILED = True
        raise FileNotFoundError(
            f"Soil model not found: {MODEL_PATH}\n"
            "Run:  python crop_planner_api/train_soil_model.py"
        )

    # Strategy 1: Standard load
    try:
        model = tf.keras.models.load_model(MODEL_PATH, compile=False)
        print("[SoilModel] Standard load OK")
        return model
    except Exception as e1:
        print(f"[SoilModel] Standard load failed: {str(e1)[:120]}")

    def _set_layer_weights_from_grp(layer, grp):
        if not layer.weights:
            return
        keys = [k for k in grp.keys() if isinstance(grp[k], h5py.Dataset)]
        if not keys:
            return
        keys_sorted = sorted(keys, key=lambda k: (
            0 if 'kernel' in k else (1 if 'bias' in k else 2)
        ))
        weight_vals = [np_load.array(grp[k]) for k in keys_sorted]
        if len(weight_vals) == len(layer.weights):
            try:
                layer.set_weights(weight_vals)
            except Exception as e:
                print(f'    [SoilModel] Could not set weights for {layer.name}: {e}')

    def _load_mobilenet_from_grp(mobilenet_layer, mv2_grp):
        loaded = 0
        mv2_layers = {l.name: l for l in mobilenet_layer.layers}
        for key in mv2_grp.keys():
            if key not in mv2_layers:
                continue
            layer = mv2_layers[key]
            if not layer.weights:
                continue
            sub_grp = mv2_grp[key]
            if key in sub_grp:
                sub_grp = sub_grp[key]
            _set_layer_weights_from_grp(layer, sub_grp)
            loaded += 1
        return loaded

    def _load_weights_direct(model, h5_path):
        with h5py.File(h5_path, 'r') as hf:
            if 'model_weights' not in hf:
                return False
            mw = hf['model_weights']
            seq_keys = [k for k in mw.keys() if 'sequential' in k.lower()]
            inner_grp = mw[seq_keys[0]] if seq_keys else mw
            layer_lookup = {l.name: l for l in model.layers}
            loaded = 0
            for key in inner_grp.keys():
                if key not in layer_lookup:
                    continue
                layer = layer_lookup[key]
                sub_grp = inner_grp[key]
                if isinstance(layer, tf.keras.Model):
                    loaded += _load_mobilenet_from_grp(layer, sub_grp)
                else:
                    _set_layer_weights_from_grp(layer, sub_grp)
                    loaded += 1
        return loaded > 0

    # Strategy 2: Rebuild MobileNetV2 architecture + load weights directly
    try:
        num_classes = len(_load_classes())
        base = tf.keras.applications.MobileNetV2(
            input_shape=(IMG_SIZE, IMG_SIZE, 3),
            include_top=False,
            weights=None,
        )
        base.name = "mobilenetv2_1.00_224" # force name match if needed
        model = tf.keras.Sequential([
            base,
            tf.keras.layers.GlobalAveragePooling2D(),
            tf.keras.layers.Dense(128, activation='relu'),
            tf.keras.layers.Dense(num_classes, activation='softmax')
        ])
        
        ok = _load_weights_direct(model, MODEL_PATH)
        if ok:
            print("[SoilModel] Direct h5py weights load OK")
            return model
        else:
            print("[SoilModel] Direct h5py load returned no weights")
    except Exception as e2:
        print(f"[SoilModel] Direct h5py load failed: {str(e2)[:120]}")

    _MODEL_LOAD_FAILED = True
    raise RuntimeError("All strategies to load soil model failed.")


def preprocess_image(image_bytes: bytes) -> np.ndarray:
    """Convert raw bytes -> normalised (1, 224, 224, 3) tensor."""
    from PIL import Image
    import io

    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((IMG_SIZE, IMG_SIZE), Image.LANCZOS)
    arr = np.array(img, dtype=np.float32) / 255.0
    return np.expand_dims(arr, axis=0)


def _heuristic_soil(image_bytes: bytes):
    """
    Color-heuristic fallback when all model strategies fail.
    Analyses average RGB of the image to guess soil type.
    Returns (soil_type, confidence, candidates).
    """
    from PIL import Image
    import io

    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img = img.resize((64, 64))
    arr = np.array(img, dtype=np.float32)
    r, g, b = arr[:, :, 0].mean(), arr[:, :, 1].mean(), arr[:, :, 2].mean()

    # Simple colour rules mirroring the 4 training classes
    scores = {
        "Black Soil":    max(0, 1.0 - (r + g + b) / (3 * 255)),
        "Red soil":      r / 255,
        "Alluvial soil": g / 255,
        "Clay soil":     (r * 0.4 + g * 0.4 + b * 0.2) / 255,
    }
    sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    soil_type  = sorted_scores[0][0]
    confidence = min(0.62, max(0.45, sorted_scores[0][1]))

    candidates = [
        {"soil_type": s, "confidence": round(float(v), 4)}
        for s, v in sorted_scores
    ]
    return soil_type, confidence, candidates


def predict_soil(image_bytes: bytes) -> Tuple[str, float, list]:
    """
    Returns (soil_type, confidence, top_candidates).
    Falls back to color-heuristic if model cannot be loaded.
    """
    global _MODEL_LOAD_FAILED

    # If we already know the model is broken, go straight to heuristic
    if _MODEL_LOAD_FAILED:
        print("[SoilModel] Using heuristic fallback (model unavailable)")
        return _heuristic_soil(image_bytes)

    try:
        model   = _load_model()
        classes = _load_classes()

        tensor = preprocess_image(image_bytes)
        probs  = model.predict(tensor, verbose=0)[0]

        idx        = int(np.argmax(probs))
        confidence = float(probs[idx])
        soil_type  = classes.get(str(idx), f"Class_{idx}")

        # Build top-3 candidates sorted by confidence
        indexed = sorted(enumerate(probs), key=lambda x: x[1], reverse=True)[:3]
        candidates = [
            {"soil_type": classes.get(str(i), f"Class_{i}"), "confidence": round(float(p), 4)}
            for i, p in indexed
        ]
        return soil_type, confidence, candidates

    except Exception as e:
        print(f"[SoilModel] predict_soil ML failed ({e}); using heuristic")
        _MODEL_LOAD_FAILED = True
        return _heuristic_soil(image_bytes)


def get_suggested_crops(soil_type: str) -> list:
    """Return crops suitable for the given soil type."""
    if soil_type in SOIL_CROP_MAP:
        return SOIL_CROP_MAP[soil_type]
    for key, crops in SOIL_CROP_MAP.items():
        if key.lower() in soil_type.lower() or soil_type.lower() in key.lower():
            return crops
    return ["Rice", "Wheat", "Maize"]  # safe fallback
