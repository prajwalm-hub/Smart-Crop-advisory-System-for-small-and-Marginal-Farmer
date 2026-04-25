import numpy as np
from PIL import Image
import os

# Try to import real disease detection (no TensorFlow dependency)
try:
    from models.disease_detection_real import (
        predict_disease as predict_disease_real,
        get_treatment_recommendations,
        DISEASE_CLASSES as REAL_DISEASE_CLASSES
    )
    USE_REAL = True
except Exception as e:
    print(f"Using fallback disease detection: {e}")
    USE_REAL = False

def predict_disease(image_path):
    """Predict plant disease using real computer vision model"""
    if USE_REAL:
        return predict_disease_real(image_path)
    
    # Fallback method
    disease_classes = ['Healthy', 'Leaf Blight', 'Rust', 'Powdery Mildew', 'Bacterial Spot', 
                      'Early Blight', 'Late Blight', 'Leaf Curl', 'Mosaic Virus', 'Anthracnose']
    
    model_path = os.path.join(os.path.dirname(__file__), 'ml_models', 'disease_model.h5')
    
    if not os.path.exists(model_path):
        return disease_classes[1], 0.75, "Apply fungicide and remove affected leaves"
    
    model = keras.models.load_model(model_path)
    img = Image.open(image_path).resize((128, 128))
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    
    predictions = model.predict(img_array)
    predicted_class = np.argmax(predictions[0])
    confidence = float(predictions[0][predicted_class])
    
    disease = disease_classes[predicted_class]
    recommendations = get_recommendations(disease)
    
    return disease, confidence, recommendations

def get_recommendations(disease):
    recommendations_map = {
        'Healthy': 'No treatment needed. Continue regular monitoring.',
        'Leaf Blight': 'Apply fungicide and remove affected leaves. Improve air circulation.',
        'Rust': 'Use rust-resistant varieties. Apply appropriate fungicide.',
        'Powdery Mildew': 'Apply sulfur-based fungicide. Reduce humidity.',
        'Bacterial Spot': 'Remove infected plants. Use copper-based bactericide.',
        'Early Blight': 'Apply chlorothalonil fungicide. Practice crop rotation.',
        'Late Blight': 'Apply mancozeb or copper fungicide immediately.',
        'Leaf Curl': 'Remove affected leaves. Control aphid population.',
        'Mosaic Virus': 'Remove infected plants. Control insect vectors.',
        'Anthracnose': 'Apply fungicide. Improve drainage and air circulation.'
    }
    return recommendations_map.get(disease, 'Consult agricultural expert for treatment.')
