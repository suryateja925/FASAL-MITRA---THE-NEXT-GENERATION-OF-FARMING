from flask import Blueprint, request, jsonify
import requests
import os
from datetime import datetime, timedelta

bp = Blueprint('weather', __name__, url_prefix='/api/weather')

# You'll need to get an API key from OpenWeatherMap or similar service
WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', 'your-api-key')
WEATHER_API_URL = 'https://api.openweathermap.org/data/2.5'

@bp.route('/current', methods=['GET'])
def get_current_weather():
    city = request.args.get('city', 'Vijayawada')
    
    try:
        # Call external weather API
        response = requests.get(
            f'{WEATHER_API_URL}/weather',
            params={
                'q': city,
                'appid': WEATHER_API_KEY,
                'units': 'metric'
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            return jsonify({
                'temperature': round(data['main']['temp']),
                'feels_like': round(data['main']['feels_like']),
                'humidity': data['main']['humidity'],
                'wind_speed': round(data['wind']['speed'] * 3.6, 1),  # Convert m/s to km/h
                'description': data['weather'][0]['description'],
                'icon': data['weather'][0]['main'],
                'city': city
            }), 200
        else:
            # Return mock data if API fails
            return jsonify({
                'temperature': 32,
                'feels_like': 35,
                'humidity': 65,
                'wind_speed': 12,
                'description': 'Sunny',
                'icon': 'Clear',
                'city': city
            }), 200
    except Exception as e:
        # Return mock data on error
        return jsonify({
            'temperature': 32,
            'feels_like': 35,
            'humidity': 65,
            'wind_speed': 12,
            'description': 'Sunny',
            'icon': 'Clear',
            'city': city
        }), 200

@bp.route('/forecast', methods=['GET'])
def get_forecast():
    city = request.args.get('city', 'Vijayawada')
    
    try:
        response = requests.get(
            f'{WEATHER_API_URL}/forecast',
            params={
                'q': city,
                'appid': WEATHER_API_KEY,
                'units': 'metric',
                'cnt': 7
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            forecast = []
            
            for item in data['list'][::8]:  # Get one per day
                forecast.append({
                    'date': item['dt_txt'].split()[0],
                    'temp_max': round(item['main']['temp_max']),
                    'temp_min': round(item['main']['temp_min']),
                    'description': item['weather'][0]['description'],
                    'icon': item['weather'][0]['main']
                })
            
            return jsonify({'forecast': forecast}), 200
        else:
            return get_mock_forecast()
    except Exception as e:
        return get_mock_forecast()

def get_mock_forecast():
    """Return mock 7-day forecast data"""
    forecast = []
    weather_patterns = [
        {'icon': 'Clear', 'desc': 'Sunny', 'max': 32, 'min': 24},
        {'icon': 'Clouds', 'desc': 'Partly Cloudy', 'max': 30, 'min': 23},
        {'icon': 'Rain', 'desc': 'Light Rain', 'max': 28, 'min': 22},
        {'icon': 'Clear', 'desc': 'Sunny', 'max': 33, 'min': 25},
        {'icon': 'Clouds', 'desc': 'Cloudy', 'max': 29, 'min': 23},
        {'icon': 'Rain', 'desc': 'Heavy Rain', 'max': 27, 'min': 21},
        {'icon': 'Clear', 'desc': 'Sunny', 'max': 31, 'min': 24},
    ]
    
    for i, pattern in enumerate(weather_patterns):
        date = (datetime.now() + timedelta(days=i)).strftime('%Y-%m-%d')
        forecast.append({
            'date': date,
            'temp_max': pattern['max'],
            'temp_min': pattern['min'],
            'description': pattern['desc'],
            'icon': pattern['icon']
        })
    
    return jsonify({'forecast': forecast}), 200

@bp.route('/alerts', methods=['GET'])
def get_weather_alerts():
    district = request.args.get('district', 'Krishna')
    
    # Mock weather alerts - in production, integrate with meteorological department API
    alerts = [
        {
            'id': 1,
            'type': 'heavy_rain',
            'title': 'Heavy Rain Alert',
            'description': 'Heavy rainfall expected in the next 24-48 hours. Take necessary precautions.',
            'severity': 'high',
            'district': district,
            'valid_until': (datetime.now() + timedelta(days=2)).isoformat(),
            'icon': '🌧️'
        }
    ]
    
    return jsonify({'alerts': alerts}), 200
