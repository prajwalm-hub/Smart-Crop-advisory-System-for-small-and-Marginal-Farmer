"""
Train RandomForest crop plan model.
Uses Crop_recommendation.csv from the main project.
Enriches predictions with domain knowledge for fertilizer, yield, sowing month.

Usage:
    python train_crop_model.py
"""
import os
import sys
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

MODEL_PATH   = os.path.join(os.path.dirname(__file__), "models", "crop_plan_model.pkl")
ENCODER_PATH = os.path.join(os.path.dirname(__file__), "models", "crop_label_encoder.pkl")

# Dataset relative to main project root
DATASET_PATH = os.path.join(
    os.path.dirname(__file__), "..", "data", "datasets", "Crop_recommendation.csv"
)

# ── Domain knowledge ─────────────────────────────────────────────────────────
CROP_KNOWLEDGE = {
    "Rice": {
        "yield": "2.5–4.0 tons/acre",
        "fertilizer": "NPK 80-40-40 kg/ha + Zinc 25 kg/ha",
        "sowing_month": "June–July (Kharif) / Nov–Dec (Rabi)",
        "water": "High (1200–2000 mm)",
        "duration": "120–150 days",
    },
    "Wheat": {
        "yield": "1.8–3.5 tons/acre",
        "fertilizer": "NPK 120-60-40 kg/ha",
        "sowing_month": "October–November",
        "water": "Medium (450–650 mm)",
        "duration": "100–120 days",
    },
    "Maize": {
        "yield": "2.0–4.0 tons/acre",
        "fertilizer": "NPK 120-60-40 kg/ha + FYM 10 t/ha",
        "sowing_month": "June–July",
        "water": "Medium (500–800 mm)",
        "duration": "90–110 days",
    },
    "Cotton": {
        "yield": "1.2–2.5 tons/acre",
        "fertilizer": "NPK 100-50-50 kg/ha + Boron 1 kg/ha",
        "sowing_month": "May–June",
        "water": "Medium (700–1200 mm)",
        "duration": "150–180 days",
    },
    "Soybean": {
        "yield": "1.0–2.0 tons/acre",
        "fertilizer": "NPK 30-60-40 kg/ha + Rhizobium seed treatment",
        "sowing_month": "June–July",
        "water": "Medium (450–700 mm)",
        "duration": "90–100 days",
    },
    "Sugarcane": {
        "yield": "25–35 tons/acre",
        "fertilizer": "NPK 250-115-115 kg/ha",
        "sowing_month": "October–November (plant) / Feb–March (ratoon)",
        "water": "High (1500–2500 mm)",
        "duration": "10–12 months",
    },
    "Groundnut": {
        "yield": "0.8–1.5 tons/acre",
        "fertilizer": "NPK 20-40-40 kg/ha + Gypsum 200 kg/ha",
        "sowing_month": "June–July (Kharif) / January–February (Rabi)",
        "water": "Low–Medium (500–700 mm)",
        "duration": "100–130 days",
    },
    "Chickpea": {
        "yield": "0.6–1.2 tons/acre",
        "fertilizer": "NPK 20-48-20 kg/ha",
        "sowing_month": "October–November",
        "water": "Low (300–400 mm)",
        "duration": "90–110 days",
    },
    "Mustard": {
        "yield": "0.6–1.0 tons/acre",
        "fertilizer": "NPK 80-40-40 kg/ha + Sulphur 30 kg/ha",
        "sowing_month": "October–November",
        "water": "Low (250–400 mm)",
        "duration": "110–140 days",
    },
    "Lentil": {
        "yield": "0.5–0.8 tons/acre",
        "fertilizer": "NPK 20-40-20 kg/ha + Rhizobium seed treatment",
        "sowing_month": "October–November",
        "water": "Low (250–350 mm)",
        "duration": "90–120 days",
    },
    "Potato": {
        "yield": "8–15 tons/acre",
        "fertilizer": "NPK 150-75-150 kg/ha + FYM 25 t/ha",
        "sowing_month": "October–November",
        "water": "Medium (450–600 mm)",
        "duration": "90–110 days",
    },
    "Tomato": {
        "yield": "10–20 tons/acre",
        "fertilizer": "NPK 120-60-60 kg/ha + Ca + Mg",
        "sowing_month": "June–July (Kharif) / Oct–Nov (Rabi)",
        "water": "Medium (400–600 mm)",
        "duration": "70–90 days",
    },
    "Barley": {
        "yield": "1.2–2.0 tons/acre",
        "fertilizer": "NPK 60-30-30 kg/ha",
        "sowing_month": "October–November",
        "water": "Low (300–400 mm)",
        "duration": "90–110 days",
    },
    "Watermelon": {
        "yield": "6–12 tons/acre",
        "fertilizer": "NPK 100-50-60 kg/ha",
        "sowing_month": "February–March",
        "water": "Medium (400–600 mm)",
        "duration": "70–90 days",
    },
}

# Default fallback for crops not in knowledge base
DEFAULT_KNOWLEDGE = {
    "yield": "1.0–2.5 tons/acre",
    "fertilizer": "NPK 60-30-30 kg/ha",
    "sowing_month": "Kharif: June–July / Rabi: Oct–Nov",
    "water": "Medium",
    "duration": "90–120 days",
}


def train():
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    if not os.path.exists(DATASET_PATH):
        sys.exit(f"[ERROR] Dataset not found: {DATASET_PATH}")

    df = pd.read_csv(DATASET_PATH)
    print(f"[INFO] Loaded {len(df)} samples | Crops: {df['label'].nunique()}")

    X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]].values
    le = LabelEncoder()
    y = le.fit_transform(df["label"])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        min_samples_split=4,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"[INFO] Test accuracy : {acc * 100:.2f}%")
    print(classification_report(y_test, y_pred, target_names=le.classes_))

    joblib.dump(model, MODEL_PATH)
    joblib.dump(le, ENCODER_PATH)

    # Save knowledge base
    kb_path = os.path.join(os.path.dirname(MODEL_PATH), "crop_knowledge.json")
    with open(kb_path, "w") as f:
        json.dump(CROP_KNOWLEDGE, f, indent=2)

    print(f"[INFO] Model   → {MODEL_PATH}")
    print(f"[INFO] Encoder → {ENCODER_PATH}")
    print(f"[INFO] KB      → {kb_path}")


if __name__ == "__main__":
    train()
