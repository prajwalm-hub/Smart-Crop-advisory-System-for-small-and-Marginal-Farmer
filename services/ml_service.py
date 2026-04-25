import numpy as np

class CropRecommendationService:
    def __init__(self):
        # Crop requirements: [N, P, K, temp, humidity, ph, rainfall]
        self.crop_data = {
            'rice': {'N': 80, 'P': 40, 'K': 40, 'temp': 25, 'humidity': 80, 'ph': 6.5, 'rainfall': 200},
            'wheat': {'N': 50, 'P': 30, 'K': 30, 'temp': 20, 'humidity': 60, 'ph': 6.5, 'rainfall': 80},
            'maize': {'N': 80, 'P': 40, 'K': 20, 'temp': 25, 'humidity': 65, 'ph': 6.0, 'rainfall': 100},
            'cotton': {'N': 120, 'P': 40, 'K': 40, 'temp': 28, 'humidity': 70, 'ph': 7.0, 'rainfall': 100},
            'sugarcane': {'N': 100, 'P': 50, 'K': 50, 'temp': 30, 'humidity': 75, 'ph': 6.5, 'rainfall': 150},
            'groundnut': {'N': 40, 'P': 60, 'K': 40, 'temp': 28, 'humidity': 65, 'ph': 6.5, 'rainfall': 100},
            'soybean': {'N': 40, 'P': 60, 'K': 20, 'temp': 27, 'humidity': 70, 'ph': 6.5, 'rainfall': 90},
            'chickpea': {'N': 40, 'P': 60, 'K': 80, 'temp': 22, 'humidity': 60, 'ph': 7.0, 'rainfall': 60},
            'potato': {'N': 50, 'P': 50, 'K': 50, 'temp': 20, 'humidity': 80, 'ph': 6.0, 'rainfall': 80},
            'tomato': {'N': 60, 'P': 40, 'K': 40, 'temp': 24, 'humidity': 70, 'ph': 6.5, 'rainfall': 70}
        }
    
    def recommend(self, N, P, K, temperature, humidity, ph, rainfall):
        """Recommend best crop based on soil and weather parameters"""
        scores = {}
        
        for crop, requirements in self.crop_data.items():
            # Calculate similarity score (inverse of distance)
            distance = (
                abs(N - requirements['N']) / 100 +
                abs(P - requirements['P']) / 50 +
                abs(K - requirements['K']) / 50 +
                abs(temperature - requirements['temp']) / 10 +
                abs(humidity - requirements['humidity']) / 20 +
                abs(ph - requirements['ph']) / 2 +
                abs(rainfall - requirements['rainfall']) / 100
            )
            scores[crop] = 1 / (1 + distance)
        
        # Sort by score
        sorted_crops = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        return {
            'top_crop': sorted_crops[0][0],
            'confidence': sorted_crops[0][1] * 100,
            'alternatives': [
                {'crop': crop, 'score': score * 100} 
                for crop, score in sorted_crops[1:4]
            ]
        }
    
    def get_yield_prediction(self, crop, area, soil_quality=0.8, irrigation=0.7):
        """Predict yield based on crop and conditions"""
        base_yields = {
            'rice': 4.5, 'wheat': 3.8, 'maize': 5.5, 'cotton': 2.2,
            'sugarcane': 70, 'groundnut': 2.5, 'soybean': 2.8,
            'chickpea': 2.0, 'potato': 25, 'tomato': 30
        }
        
        base = base_yields.get(crop, 3.0)
        factor = (soil_quality + irrigation) / 2
        predicted = area * base * factor
        
        return {
            'predicted_yield': round(predicted, 2),
            'unit': 'tonnes',
            'confidence': 0.75 + (factor * 0.2),
            'factors': {
                'temperature_impact': 0.75,
                'rainfall_impact': 0.82,
                'soil_ph_impact': soil_quality
            }
        }
