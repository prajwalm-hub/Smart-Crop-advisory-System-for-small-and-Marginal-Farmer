"""
Real Yield Prediction Service using Government Agricultural Statistics
Data source: Ministry of Agriculture & Farmers Welfare, Government of India
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
import joblib
import os

# Real average yield data (tonnes per hectare) - Based on Indian Agricultural Statistics
REAL_YIELD_DATA = {
    'rice': {
        'avg_yield': 2.8,  # tonnes/hectare
        'states': {
            'Punjab': 4.1, 'Haryana': 3.9, 'Tamil Nadu': 3.5, 'Andhra Pradesh': 3.2,
            'West Bengal': 2.7, 'Uttar Pradesh': 2.4, 'Bihar': 2.1, 'Odisha': 1.9
        }
    },
    'wheat': {
        'avg_yield': 3.4,
        'states': {
            'Punjab': 5.0, 'Haryana': 4.8, 'Uttar Pradesh': 3.2, 'Madhya Pradesh': 3.0,
            'Rajasthan': 3.1, 'Bihar': 2.8, 'Gujarat': 3.3
        }
    },
    'maize': {
        'avg_yield': 2.9,
        'states': {
            'Karnataka': 4.2, 'Andhra Pradesh': 4.8, 'Tamil Nadu': 3.5, 'Rajasthan': 2.8,
            'Maharashtra': 2.5, 'Bihar': 2.9, 'Uttar Pradesh': 2.4
        }
    },
    'cotton': {
        'avg_yield': 0.52,  # bales/hectare (1 bale = 170 kg)
        'states': {
            'Gujarat': 0.68, 'Maharashtra': 0.38, 'Telangana': 0.58, 'Andhra Pradesh': 0.55,
            'Haryana': 0.72, 'Punjab': 0.75, 'Rajasthan': 0.42, 'Karnataka': 0.48
        }
    },
    'sugarcane': {
        'avg_yield': 77.0,
        'states': {
            'Tamil Nadu': 105.0, 'Karnataka': 92.0, 'Maharashtra': 85.0, 'Uttar Pradesh': 68.0,
            'Andhra Pradesh': 88.0, 'Gujarat': 72.0, 'Bihar': 58.0, 'Haryana': 75.0
        }
    },
    'groundnut': {
        'avg_yield': 1.6,
        'states': {
            'Gujarat': 2.3, 'Tamil Nadu': 1.8, 'Andhra Pradesh': 1.5, 'Karnataka': 1.4,
            'Rajasthan': 1.2, 'Maharashtra': 1.1
        }
    },
    'soybean': {
        'avg_yield': 1.2,
        'states': {
            'Madhya Pradesh': 1.3, 'Maharashtra': 1.1, 'Rajasthan': 1.0, 'Karnataka': 1.2
        }
    },
    'chickpea': {
        'avg_yield': 1.0,
        'states': {
            'Madhya Pradesh': 1.2, 'Maharashtra': 0.9, 'Rajasthan': 1.1, 'Karnataka': 0.8,
            'Andhra Pradesh': 0.9, 'Uttar Pradesh': 0.9
        }
    },
    'potato': {
        'avg_yield': 23.0,
        'states': {
            'Uttar Pradesh': 25.0, 'West Bengal': 26.0, 'Bihar': 22.0, 'Gujarat': 28.0,
            'Madhya Pradesh': 24.0, 'Punjab': 27.0, 'Haryana': 26.5
        }
    },
    'tomato': {
        'avg_yield': 25.0,
        'states': {
            'Andhra Pradesh': 32.0, 'Karnataka': 30.0, 'Maharashtra': 28.0, 'Tamil Nadu': 27.0,
            'Madhya Pradesh': 24.0, 'Gujarat': 26.0
        }
    }
}

class RealYieldPredictor:
    def __init__(self):
        self.yield_data = REAL_YIELD_DATA
    
    def predict_yield(self, crop, area_hectares, state=None, soil_quality=0.8, 
                     irrigation='irrigated', fertilizer_usage='optimal', season='kharif'):
        """
        Predict crop yield based on real agricultural statistics
        
        Args:
            crop: Crop name
            area_hectares: Area in hectares
            state: State name (optional)
            soil_quality: Soil quality factor (0.5-1.0)
            irrigation: 'irrigated', 'rainfed', or 'partial'
            fertilizer_usage: 'optimal', 'moderate', 'low'
            season: 'kharif', 'rabi', or 'zaid'
        """
        crop = crop.lower()
        
        if crop not in self.yield_data:
            return self._default_prediction(crop, area_hectares)
        
        # Get base yield
        crop_data = self.yield_data[crop]
        
        if state and state in crop_data['states']:
            base_yield = crop_data['states'][state]
        else:
            base_yield = crop_data['avg_yield']
        
        # Apply factors
        irrigation_factor = {
            'irrigated': 1.0,
            'partial': 0.75,
            'rainfed': 0.6
        }.get(irrigation, 0.8)
        
        fertilizer_factor = {
            'optimal': 1.0,
            'moderate': 0.85,
            'low': 0.65
        }.get(fertilizer_usage, 0.85)
        
        season_factor = self._get_season_factor(crop, season)
        
        # Calculate predicted yield
        adjusted_yield = base_yield * soil_quality * irrigation_factor * fertilizer_factor * season_factor
        total_yield = adjusted_yield * area_hectares
        
        return {
            'predicted_yield': round(total_yield, 2),
            'yield_per_hectare': round(adjusted_yield, 2),
            'unit': 'tonnes',
            'base_yield': base_yield,
            'confidence': self._calculate_confidence(state, irrigation, fertilizer_usage),
            'factors': {
                'soil_quality': soil_quality,
                'irrigation_impact': irrigation_factor,
                'fertilizer_impact': fertilizer_factor,
                'season_impact': season_factor
            },
            'data_source': 'Ministry of Agriculture & Farmers Welfare, Govt. of India'
        }
    
    def _get_season_factor(self, crop, season):
        """Get season-specific yield factor"""
        season_preferences = {
            'rice': {'kharif': 1.0, 'rabi': 0.85, 'zaid': 0.7},
            'wheat': {'kharif': 0.6, 'rabi': 1.0, 'zaid': 0.5},
            'maize': {'kharif': 1.0, 'rabi': 0.9, 'zaid': 0.85},
            'cotton': {'kharif': 1.0, 'rabi': 0.5, 'zaid': 0.3},
            'sugarcane': {'kharif': 1.0, 'rabi': 1.0, 'zaid': 0.9},
            'groundnut': {'kharif': 1.0, 'rabi': 0.9, 'zaid': 0.7},
            'soybean': {'kharif': 1.0, 'rabi': 0.6, 'zaid': 0.5},
            'chickpea': {'kharif': 0.5, 'rabi': 1.0, 'zaid': 0.4},
            'potato': {'kharif': 0.8, 'rabi': 1.0, 'zaid': 0.9},
            'tomato': {'kharif': 0.9, 'rabi': 1.0, 'zaid': 0.95}
        }
        
        return season_preferences.get(crop, {}).get(season, 0.85)
    
    def _calculate_confidence(self, state, irrigation, fertilizer):
        """Calculate prediction confidence"""
        confidence = 0.7
        
        if state:
            confidence += 0.15
        if irrigation == 'irrigated':
            confidence += 0.1
        if fertilizer == 'optimal':
            confidence += 0.05
        
        return min(confidence, 0.95)
    
    def _default_prediction(self, crop, area):
        """Default prediction for unknown crops"""
        return {
            'predicted_yield': round(area * 2.5, 2),
            'yield_per_hectare': 2.5,
            'unit': 'tonnes',
            'confidence': 0.5,
            'note': 'Using average yield estimate'
        }
    
    def get_state_comparison(self, crop):
        """Get yield comparison across states"""
        crop = crop.lower()
        if crop not in self.yield_data:
            return None
        
        states_data = self.yield_data[crop].get('states', {})
        return sorted(states_data.items(), key=lambda x: x[1], reverse=True)

# Singleton instance
_predictor = None

def get_yield_predictor():
    global _predictor
    if _predictor is None:
        _predictor = RealYieldPredictor()
    return _predictor
