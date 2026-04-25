import requests
from datetime import datetime
import os
from dotenv import load_dotenv  # type: ignore

load_dotenv()

# State to major city mapping for accurate weather data
STATE_CITY_MAP = {
    'Andhra Pradesh': 'Visakhapatnam',
    'Arunachal Pradesh': 'Itanagar',
    'Assam': 'Guwahati',
    'Bihar': 'Patna',
    'Chhattisgarh': 'Raipur',
    'Goa': 'Panaji',
    'Gujarat': 'Ahmedabad',
    'Haryana': 'Faridabad',
    'Himachal Pradesh': 'Shimla',
    'Jharkhand': 'Ranchi',
    'Karnataka': 'Bangalore',
    'Kerala': 'Thiruvananthapuram',
    'Madhya Pradesh': 'Bhopal',
    'Maharashtra': 'Mumbai',
    'Manipur': 'Imphal',
    'Meghalaya': 'Shillong',
    'Mizoram': 'Aizawl',
    'Nagaland': 'Kohima',
    'Odisha': 'Bhubaneswar',
    'Punjab': 'Ludhiana',
    'Rajasthan': 'Jaipur',
    'Sikkim': 'Gangtok',
    'Tamil Nadu': 'Chennai',
    'Telangana': 'Hyderabad',
    'Tripura': 'Agartala',
    'Uttar Pradesh': 'Lucknow',
    'Uttarakhand': 'Dehradun',
    'West Bengal': 'Kolkata'
}

class WeatherService:
    """Service to fetch real weather data from OpenWeatherMap API"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv('OPENWEATHER_API_KEY', '')
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    def get_weather_by_city(self, city):
        """Fetch weather data for a city"""
        return self._fetch_weather(city)

    def get_weather_by_coords(self, lat, lon):
        """Fetch real-time weather using Open-Meteo (1km grid, no API key, highly accurate for rural areas).
        Falls back to OWM if Open-Meteo is unavailable."""
        display_location = self._reverse_geocode_nominatim(lat, lon) or f"{lat:.4f},{lon:.4f}"
        try:
            url = (
                f"https://api.open-meteo.com/v1/forecast"
                f"?latitude={lat}&longitude={lon}"
                f"&current=temperature_2m,relative_humidity_2m,apparent_temperature,"
                f"precipitation,weather_code,wind_speed_10m,surface_pressure"
                f"&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,"
                f"precipitation_sum,weather_code"
                f"&timezone=auto&forecast_days=5"
            )
            r = requests.get(url, timeout=6)
            if r.status_code != 200:
                raise ValueError(f"Open-Meteo returned {r.status_code}")
            d = r.json()
            cur = d['current']
            daily = d.get('daily', {})

            wmo_condition = self._wmo_to_condition(cur.get('weather_code', 0))
            rain_1h = cur.get('precipitation', 0)

            # Build 5-day forecast from daily arrays
            forecast = []
            day_labels = ['Today', 'Tomorrow', 'Day 3', 'Day 4', 'Day 5']
            dates = daily.get('time', [])
            for i in range(min(5, len(dates))):
                fc_code = daily.get('weather_code', [0]*5)[i]
                fc_cond = self._wmo_to_condition(fc_code)
                rain_prob = daily.get('precipitation_probability_max', [0]*5)[i] or 0
                forecast.append({
                    'day': day_labels[i],
                    'date': dates[i],
                    'temp': round((daily['temperature_2m_max'][i] + daily['temperature_2m_min'][i]) / 2, 1),
                    'temp_max': daily['temperature_2m_max'][i],
                    'temp_min': daily['temperature_2m_min'][i],
                    'condition': fc_cond,
                    'description': self._wmo_to_description(fc_code),
                    'rain_chance': rain_prob,
                    'rain_prob': rain_prob,
                    'humidity': cur.get('relative_humidity_2m', 65),
                    'wind': round(cur.get('wind_speed_10m', 0) / 3.6, 1),  # km/h → m/s
                    'icon': self._get_weather_icon(fc_cond)
                })

            total_forecast_rain = sum(daily.get('precipitation_sum', [0]*5))
            estimated_monthly = round(total_forecast_rain * 6, 1)

            return {
                'location': display_location,
                'temperature': cur['temperature_2m'],
                'humidity': cur['relative_humidity_2m'],
                'wind_speed': round(cur['wind_speed_10m'] / 3.6, 1),
                'condition': wmo_condition,
                'description': self._wmo_to_description(cur.get('weather_code', 0)),
                'icon': self._get_weather_icon(wmo_condition),
                'current': {
                    'temperature': cur['temperature_2m'],
                    'feels_like': cur.get('apparent_temperature', cur['temperature_2m']),
                    'temp_min': daily['temperature_2m_min'][0] if daily.get('temperature_2m_min') else cur['temperature_2m'] - 3,
                    'temp_max': daily['temperature_2m_max'][0] if daily.get('temperature_2m_max') else cur['temperature_2m'] + 3,
                    'humidity': cur['relative_humidity_2m'],
                    'condition': self._wmo_to_description(cur.get('weather_code', 0)),
                    'description': self._wmo_to_description(cur.get('weather_code', 0)),
                    'weather': wmo_condition,
                    'wind_speed': round(cur['wind_speed_10m'] / 3.6, 1),
                    'pressure': cur.get('surface_pressure', 1013),
                    'visibility': 10,
                    'city': display_location,
                    'icon': self._get_weather_icon(wmo_condition)
                },
                'forecast': forecast,
                'rainfall': {
                    'current': rain_1h,
                    'forecast_5day_total': round(total_forecast_rain, 1),
                    'current_month_rainfall': estimated_monthly,
                    'last_month_rainfall': 120,
                    'annual_rainfall': 850,
                    'expected_rainfall': 200,
                    'season': self._get_season(),
                    'is_monsoon': self._is_monsoon_season()
                },
                'alerts': [
                    {'type': 'success', 'message': f'Live weather via Open-Meteo (1km grid) for {display_location}'}
                ]
            }
        except Exception as e:
            print(f"[Open-Meteo] Error: {e} — falling back to OWM")
            # Fallback to OWM
            try:
                current_url = f"{self.base_url}/weather?lat={lat}&lon={lon}&appid={self.api_key}&units=metric"
                current_response = requests.get(current_url, timeout=5)
                if current_response.status_code != 200:
                    return self._get_fallback_weather(display_location)
                current_data = current_response.json()
                forecast_url = f"{self.base_url}/forecast?lat={lat}&lon={lon}&appid={self.api_key}&units=metric"
                forecast_response = requests.get(forecast_url, timeout=5)
                forecast_data = forecast_response.json() if forecast_response.status_code == 200 else None
                return self._build_weather_dict(current_data, forecast_data, display_location)
            except Exception as e2:
                print(f"OWM fallback also failed: {e2}")
                return self._get_fallback_weather(display_location)

    def _wmo_to_condition(self, code):
        """Map WMO weather code to a condition string matching OWM style."""
        if code == 0: return 'Clear'
        if code in (1, 2): return 'Clouds'
        if code == 3: return 'Clouds'
        if code in (45, 48): return 'Fog'
        if code in (51, 53, 55, 56, 57): return 'Drizzle'
        if code in (61, 63, 65, 66, 67): return 'Rain'
        if code in (71, 73, 75, 77): return 'Snow'
        if code in (80, 81, 82): return 'Rain'
        if code in (85, 86): return 'Snow'
        if code in (95, 96, 99): return 'Thunderstorm'
        return 'Clouds'

    def _wmo_to_description(self, code):
        """Map WMO weather code to human-readable description."""
        desc = {
            0: 'Clear Sky', 1: 'Mainly Clear', 2: 'Partly Cloudy', 3: 'Overcast',
            45: 'Foggy', 48: 'Icy Fog',
            51: 'Light Drizzle', 53: 'Moderate Drizzle', 55: 'Dense Drizzle',
            61: 'Slight Rain', 63: 'Moderate Rain', 65: 'Heavy Rain',
            71: 'Slight Snow', 73: 'Moderate Snow', 75: 'Heavy Snow',
            80: 'Slight Showers', 81: 'Moderate Showers', 82: 'Violent Showers',
            95: 'Thunderstorm', 96: 'Thunderstorm with Hail', 99: 'Thunderstorm with Heavy Hail',
        }
        return desc.get(code, 'Partly Cloudy')

    def _reverse_geocode_nominatim(self, lat, lon):
        """Use OpenStreetMap Nominatim to get accurate village/town name.
        Returns '<village/town>, <district>' or None on failure."""
        try:
            url = (f"https://nominatim.openstreetmap.org/reverse"
                   f"?lat={lat}&lon={lon}&format=json&addressdetails=1")
            headers = {'User-Agent': 'KrishiMitra/1.0 (smartcropapp)'}
            r = requests.get(url, headers=headers, timeout=5)
            if r.status_code != 200:
                return None
            addr = r.json().get('address', {})
            # Pick the most specific name available
            place = (addr.get('village')
                     or addr.get('town')
                     or addr.get('suburb')
                     or addr.get('city_district')
                     or addr.get('city')
                     or addr.get('county', ''))
            district = (addr.get('state_district')
                        or addr.get('county')
                        or addr.get('state', ''))
            if place:
                return f"{place}, {district}" if district and district != place else place
            return None
        except Exception as e:
            print(f"Nominatim reverse geocode error: {e}")
            return None

    def get_weather_by_location(self, state, district=None):
        """Fetch weather data for state/district"""
        # Use district if provided, otherwise use state's major city
        if district:
            location = district
        else:
            location = STATE_CITY_MAP.get(state, state)
        return self._fetch_weather(location, state)

    def _fetch_weather(self, location, state_name=None):
        """Internal method to fetch weather data"""
        display_location = state_name if state_name else location
        try:
            current_url = f"{self.base_url}/weather?q={location},IN&appid={self.api_key}&units=metric"
            current_response = requests.get(current_url, timeout=5)
            if current_response.status_code != 200:
                return self._get_fallback_weather(location)
            current_data = current_response.json()

            forecast_url = f"{self.base_url}/forecast?q={location},IN&appid={self.api_key}&units=metric"
            forecast_response = requests.get(forecast_url, timeout=5)
            forecast_data = forecast_response.json() if forecast_response.status_code == 200 else None

            return self._build_weather_dict(current_data, forecast_data, display_location)
        except Exception as e:
            print(f"Weather API Error: {e}")
            return self._get_fallback_weather(location)

    def _build_weather_dict(self, current_data, forecast_data, display_location):
        """Build standardised weather dict from OpenWeatherMap API response dicts"""
        # Sum forecast rain (3h intervals over 5 days) for monthly estimate
        total_forecast_rain = 0
        if forecast_data and 'list' in forecast_data:
            total_forecast_rain = round(sum(
                item.get('rain', {}).get('3h', 0)
                for item in forecast_data['list']
            ), 1)
        current_rain_1h = current_data.get('rain', {}).get('1h', 0)
        estimated_monthly = round(total_forecast_rain * 6, 1) if total_forecast_rain > 0 else round(current_rain_1h * 24 * 30, 1)

        weather = {
            'location': display_location,
            'temperature': round(current_data['main']['temp'], 1),
            'humidity': current_data['main']['humidity'],
            'wind_speed': round(current_data['wind']['speed'], 1),
            'condition': current_data['weather'][0]['main'],
            'description': current_data['weather'][0]['description'],
            'icon': self._get_weather_icon(current_data['weather'][0]['main']),
            'current': {
                'temperature': round(current_data['main']['temp'], 1),
                'feels_like': round(current_data['main']['feels_like'], 1),
                'temp_min': round(current_data['main']['temp_min'], 1),
                'temp_max': round(current_data['main']['temp_max'], 1),
                'humidity': current_data['main']['humidity'],
                'condition': current_data['weather'][0]['description'].title(),
                'description': current_data['weather'][0]['description'].title(),
                'weather': current_data['weather'][0]['main'],
                'wind_speed': round(current_data['wind']['speed'], 1),
                'pressure': current_data['main']['pressure'],
                'visibility': round(current_data.get('visibility', 10000) / 1000, 1),
                'city': display_location,
                'icon': self._get_weather_icon(current_data['weather'][0]['main'])
            },
            'forecast': [],
            'rainfall': {
                'current': current_rain_1h,
                'forecast_5day_total': total_forecast_rain,
                'current_month_rainfall': estimated_monthly,
                'last_month_rainfall': 120,
                'annual_rainfall': 850,
                'expected_rainfall': 200,
                'season': self._get_season(),
                'is_monsoon': self._is_monsoon_season()
            },
            'alerts': [
                {'type': 'success', 'message': f'Real-time weather data for {display_location} ({current_data["name"]})'}
            ]
        }

        # Parse 5-day forecast
        if forecast_data and 'list' in forecast_data:
            daily_forecasts = {}
            for item in forecast_data['list']:
                date = datetime.fromtimestamp(item['dt']).date()
                if date not in daily_forecasts:
                    daily_forecasts[date] = {
                        'temps': [], 'conditions': [], 'descriptions': [],
                        'humidity': [], 'wind': [], 'rain': 0
                    }
                daily_forecasts[date]['temps'].append(item['main']['temp'])
                daily_forecasts[date]['conditions'].append(item['weather'][0]['main'])
                daily_forecasts[date]['descriptions'].append(item['weather'][0]['description'])
                daily_forecasts[date]['humidity'].append(item['main']['humidity'])
                daily_forecasts[date]['wind'].append(item['wind']['speed'])
                if 'rain' in item:
                    daily_forecasts[date]['rain'] += item['rain'].get('3h', 0)

            days = ['Today', 'Tomorrow', 'Day 3', 'Day 4', 'Day 5']
            for i, (date, data) in enumerate(list(daily_forecasts.items())[:5]):
                condition = max(set(data['conditions']), key=data['conditions'].count)
                description = max(set(data['descriptions']), key=data['descriptions'].count)
                rain_prob = min(100, int(data['rain'] * 10))
                weather['forecast'].append({
                    'day': days[i] if i < len(days) else f'Day {i+1}',
                    'date': date.strftime('%Y-%m-%d'),
                    'temp': round(sum(data['temps']) / len(data['temps']), 1),
                    'temp_max': round(max(data['temps']), 1),
                    'temp_min': round(min(data['temps']), 1),
                    'condition': condition,
                    'description': description.title(),
                    'rain_chance': rain_prob,
                    'rain_prob': rain_prob,
                    'humidity': round(sum(data['humidity']) / len(data['humidity']), 1),
                    'wind': round(sum(data['wind']) / len(data['wind']), 1),
                    'icon': self._get_weather_icon(condition)
                })

        return weather
    
    def _get_fallback_weather(self, location):
        """Return fallback weather data if API fails"""
        return {
            'location': location,
            'temperature': 28,
            'humidity': 65,
            'wind_speed': 12,
            'condition': 'Partly Cloudy',
            'description': 'Partly cloudy',
            'icon': 'cloud-sun',
            'current': {
                'temperature': 28,
                'feels_like': 30,
                'temp_min': 24,
                'temp_max': 32,
                'humidity': 65,
                'condition': 'Partly Cloudy',
                'description': 'Partly Cloudy',
                'weather': 'Clouds',
                'wind_speed': 12,
                'pressure': 1013,
                'visibility': 10,
                'city': location,
                'icon': 'cloud-sun'
            },
            'forecast': [
                {'day': 'Today', 'temp': 28, 'temp_max': 32, 'temp_min': 24, 'condition': 'Partly Cloudy', 'description': 'Partly Cloudy', 'rain_chance': 20, 'rain_prob': 20, 'humidity': 65, 'wind': 12, 'icon': 'cloud-sun'},
                {'day': 'Tomorrow', 'temp': 29, 'temp_max': 33, 'temp_min': 25, 'condition': 'Sunny', 'description': 'Clear Sky', 'rain_chance': 10, 'rain_prob': 10, 'humidity': 60, 'wind': 10, 'icon': 'sun'},
                {'day': 'Day 3', 'temp': 27, 'temp_max': 31, 'temp_min': 23, 'condition': 'Rainy', 'description': 'Light Rain', 'rain_chance': 70, 'rain_prob': 70, 'humidity': 75, 'wind': 15, 'icon': 'cloud-rain'},
                {'day': 'Day 4', 'temp': 28, 'temp_max': 32, 'temp_min': 24, 'condition': 'Cloudy', 'description': 'Cloudy', 'rain_chance': 40, 'rain_prob': 40, 'humidity': 70, 'wind': 13, 'icon': 'cloud'},
                {'day': 'Day 5', 'temp': 29, 'temp_max': 33, 'temp_min': 25, 'condition': 'Partly Cloudy', 'description': 'Partly Cloudy', 'rain_chance': 30, 'rain_prob': 30, 'humidity': 65, 'wind': 11, 'icon': 'cloud-sun'},
            ],
            'rainfall': {
                'current': 0,
                'current_month_rainfall': 120,
                'last_month_rainfall': 100,
                'annual_rainfall': 850,
                'expected_rainfall': 200,
                'season': self._get_season(),
                'is_monsoon': self._is_monsoon_season()
            },
            'alerts': [
                {'type': 'warning', 'message': 'Using sample weather data (API unavailable)'}
            ]
        }
    
    def _get_weather_icon(self, condition):
        """Map weather condition to icon"""
        icons = {
            'Clear': 'sun',
            'Clouds': 'cloud',
            'Rain': 'cloud-rain',
            'Drizzle': 'cloud-rain',
            'Thunderstorm': 'bolt',
            'Snow': 'snowflake',
            'Mist': 'smog',
            'Fog': 'smog',
            'Haze': 'smog',
            'Smoke': 'smog'
        }
        return icons.get(condition, 'cloud-sun')
    
    def _get_season(self):
        """Get current season"""
        month = datetime.now().month
        if month in [12, 1, 2]:
            return 'Winter'
        elif month in [3, 4, 5]:
            return 'Summer'
        elif month in [6, 7, 8, 9]:
            return 'Monsoon'
        else:
            return 'Post-Monsoon'
    
    def _is_monsoon_season(self):
        """Check if it's monsoon season"""
        return datetime.now().month in [6, 7, 8, 9]

# Legacy function for backward compatibility
def get_real_weather(location, api_key=None):
    """Fetch real weather data (legacy function)"""
    service = WeatherService(api_key)
    # Check if location is a state name
    if location in STATE_CITY_MAP:
        return service.get_weather_by_location(location)
    return service.get_weather_by_city(location)
