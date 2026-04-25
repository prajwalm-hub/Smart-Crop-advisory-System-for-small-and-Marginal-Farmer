import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

def train_model():
    # Load real dataset
    dataset_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'datasets', 'Crop_recommendation.csv')
    
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}")
        return None
    
    df = pd.read_csv(dataset_path)
    print(f"Loaded {len(df)} samples from real dataset")
    
    X = df[['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall']]
    y = df['label']
    
    # Split data for validation
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train with optimized parameters
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    
    # Validate model
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    model_path = os.path.join(os.path.dirname(__file__), 'ml_models', 'crop_model.pkl')
    joblib.dump(model, model_path)
    return model

def predict_crop(N, P, K, temperature, humidity, ph, rainfall):
    model_path = os.path.join(os.path.dirname(__file__), 'ml_models', 'crop_model.pkl')
    
    if not os.path.exists(model_path):
        model = train_model()
    else:
        model = joblib.load(model_path)
    
    features = pd.DataFrame([[N, P, K, temperature, humidity, ph, rainfall]],
                            columns=['N','P','K','temperature','humidity','ph','rainfall'])
    prediction = model.predict(features)
    return prediction[0].capitalize()

if __name__ == '__main__':
    train_model()
    print("Model trained successfully!")
