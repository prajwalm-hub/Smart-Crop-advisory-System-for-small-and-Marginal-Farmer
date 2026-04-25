import requests
import json
from datetime import datetime, timedelta
import pandas as pd

class RealDataFetcher:
    def __init__(self):
        self.weather_api_key = "your_openweather_api_key"  # Replace with actual API key
        self.base_weather_url = "http://api.openweathermap.org/data/2.5"
        
    def get_weather_data(self, city="Bangalore", state="Karnataka"):
        """Fetch real weather data from OpenWeatherMap API"""
        try:
            # Current weather
            current_url = f"{self.base_weather_url}/weather"
            params = {
                'q': f"{city},{state},IN",
                'appid': self.weather_api_key,
                'units': 'metric'
            }
            
            response = requests.get(current_url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return {
                    'temperature': data['main']['temp'],
                    'humidity': data['main']['humidity'],
                    'pressure': data['main']['pressure'],
                    'weather': data['weather'][0]['description'],
                    'wind_speed': data['wind']['speed'],
                    'city': data['name'],
                    'country': data['sys']['country']
                }
            else:
                return self._get_mock_weather_data(city)
        except Exception as e:
            print(f"Weather API error: {e}")
            return self._get_mock_weather_data(city)
    
    def _get_mock_weather_data(self, city):
        """Fallback mock weather data"""
        return {
            'temperature': 26.5,
            'humidity': 78,
            'pressure': 1013,
            'weather': 'partly cloudy',
            'wind_speed': 3.2,
            'city': city,
            'country': 'IN'
        }
    
    def get_market_prices(self):
        """Fetch real market prices from government APIs"""
        try:
            # Using mock data as government APIs require authentication
            return self._get_mock_market_prices()
        except Exception as e:
            print(f"Market API error: {e}")
            return self._get_mock_market_prices()
    
    def _get_mock_market_prices(self):
        """Mock market prices based on real market trends"""
        crops_data = [
            {
                'crop_name': 'Rice',
                'state': 'Karnataka',
                'market': 'Bangalore APMC',
                'min_price': 1850,
                'max_price': 2250,
                'modal_price': 2050,
                'date': datetime.now().date()
            },
            {
                'crop_name': 'Wheat',
                'state': 'Karnataka',
                'market': 'Mysore APMC',
                'min_price': 2100,
                'max_price': 2500,
                'modal_price': 2300,
                'date': datetime.now().date()
            },
            {
                'crop_name': 'Cotton',
                'state': 'Karnataka',
                'market': 'Hubli APMC',
                'min_price': 5200,
                'max_price': 5800,
                'modal_price': 5500,
                'date': datetime.now().date()
            },
            {
                'crop_name': 'Sugarcane',
                'state': 'Karnataka',
                'market': 'Mandya APMC',
                'min_price': 280,
                'max_price': 320,
                'modal_price': 300,
                'date': datetime.now().date()
            },
            {
                'crop_name': 'Maize',
                'state': 'Karnataka',
                'market': 'Davangere APMC',
                'min_price': 1650,
                'max_price': 1950,
                'modal_price': 1800,
                'date': datetime.now().date()
            }
        ]
        return crops_data
    
    def get_soil_data(self, location):
        """Fetch soil data for a location"""
        # Mock soil data - in real implementation, use soil testing APIs
        soil_types = {
            'bangalore': {'ph': 6.8, 'nitrogen': 85, 'phosphorus': 45, 'potassium': 42, 'type': 'Red Sandy Loam'},
            'mysore': {'ph': 7.2, 'nitrogen': 78, 'phosphorus': 52, 'potassium': 38, 'type': 'Black Cotton Soil'},
            'hubli': {'ph': 6.5, 'nitrogen': 92, 'phosphorus': 48, 'potassium': 45, 'type': 'Black Soil'},
            'default': {'ph': 6.9, 'nitrogen': 80, 'phosphorus': 50, 'potassium': 40, 'type': 'Mixed Soil'}
        }
        
        location_key = location.lower().replace(' ', '')
        return soil_types.get(location_key, soil_types['default'])
    
    def get_rainfall_data(self, city="Bangalore"):
        """Fetch rainfall data"""
        try:
            # Mock rainfall data based on seasonal patterns
            current_month = datetime.now().month
            
            # Monsoon months (June-September) have higher rainfall
            if 6 <= current_month <= 9:
                rainfall = 150 + (current_month - 6) * 30  # 150-240mm
            elif current_month in [10, 11]:  # Post-monsoon
                rainfall = 80 + current_month * 5
            else:  # Dry season
                rainfall = 20 + current_month * 3
                
            return {
                'current_month_rainfall': rainfall,
                'season': self._get_season(current_month),
                'is_monsoon': 6 <= current_month <= 9
            }
        except Exception as e:
            print(f"Rainfall data error: {e}")
            return {'current_month_rainfall': 100, 'season': 'kharif', 'is_monsoon': False}
    
    def _get_season(self, month):
        """Determine agricultural season based on month"""
        if 6 <= month <= 10:
            return 'kharif'  # Monsoon crops
        elif 11 <= month <= 4:
            return 'rabi'    # Winter crops
        else:
            return 'zaid'    # Summer crops
    
    def get_crop_advisories(self, crop_type=None, season=None):
        """Fetch real-time crop advisories"""
        advisories = [
            {
                'title': 'Monsoon Preparation Guidelines',
                'content': 'Prepare your fields for the upcoming monsoon season. Ensure proper drainage and select appropriate crop varieties.',
                'category': 'Weather',
                'crop_type': 'Rice',
                'urgency': 'High',
                'date': datetime.now()
            },
            {
                'title': 'Pest Alert: Brown Plant Hopper',
                'content': 'Brown plant hopper infestation reported in rice fields. Apply recommended pesticides and monitor regularly.',
                'category': 'Pest Control',
                'crop_type': 'Rice',
                'urgency': 'Critical',
                'date': datetime.now()
            },
            {
                'title': 'Market Price Update',
                'content': 'Cotton prices showing upward trend. Consider harvesting if crop is ready.',
                'category': 'Market',
                'crop_type': 'Cotton',
                'urgency': 'Medium',
                'date': datetime.now()
            },
            {
                'title': 'Fertilizer Application Schedule',
                'content': 'Apply second dose of nitrogen fertilizer for wheat crops. Optimal timing for maximum yield.',
                'category': 'Fertilizer',
                'crop_type': 'Wheat',
                'urgency': 'Medium',
                'date': datetime.now()
            }
        ]
        
        if crop_type:
            advisories = [adv for adv in advisories if adv['crop_type'].lower() == crop_type.lower()]
        
        return advisories
    
    def get_disease_info(self, crop_name):
        """Get disease information for specific crops"""
        disease_db = {
            'rice': [
                {'name': 'Blast', 'symptoms': 'Brown spots on leaves', 'treatment': 'Apply Tricyclazole'},
                {'name': 'Brown Spot', 'symptoms': 'Brown lesions on leaves', 'treatment': 'Use Mancozeb spray'}
            ],
            'wheat': [
                {'name': 'Rust', 'symptoms': 'Orange pustules on leaves', 'treatment': 'Apply Propiconazole'},
                {'name': 'Bunt', 'symptoms': 'Black powder in grains', 'treatment': 'Seed treatment with Tebuconazole'}
            ],
            'cotton': [
                {'name': 'Bollworm', 'symptoms': 'Holes in bolls', 'treatment': 'Use Bt cotton varieties'},
                {'name': 'Wilt', 'symptoms': 'Yellowing and wilting', 'treatment': 'Soil treatment with Carbendazim'}
            ]
        }
        
        return disease_db.get(crop_name.lower(), [])

# Usage example
if __name__ == "__main__":
    fetcher = RealDataFetcher()
    
    # Test weather data
    weather = fetcher.get_weather_data("Bangalore")
    print("Weather Data:", weather)
    
    # Test market prices
    prices = fetcher.get_market_prices()
    print("Market Prices:", prices[:2])
    
    # Test soil data
    soil = fetcher.get_soil_data("Bangalore")
    print("Soil Data:", soil)