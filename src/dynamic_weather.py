#!/usr/bin/env python3
"""
Dynamic Weather Service
Provides realistic, time-based weather data that changes
"""

import os
import json
import time
import random
from datetime import datetime, timedelta
from typing import Dict, Any, List
import math

class DynamicWeatherService:
    """Dynamic weather service with realistic changing data"""
    
    def __init__(self):
        self.last_update = {}
        self.weather_cache = {}
        self.update_interval = 300  # 5 minutes
        
        # Base weather patterns for Nepal (July/असार)
        self.base_weather = {
            'Pokhara': {'base_temp': 28, 'base_humidity': 85, 'pattern': 'monsoon'},
            'Gorkha': {'base_temp': 26, 'base_humidity': 80, 'pattern': 'hill'},
            'Lamjung': {'base_temp': 27, 'base_humidity': 82, 'pattern': 'valley'},
            'Tanahun': {'base_temp': 29, 'base_humidity': 88, 'pattern': 'lowland'},
            'Syangja': {'base_temp': 25, 'base_humidity': 78, 'pattern': 'hill'},
            'Kaski': {'base_temp': 28, 'base_humidity': 85, 'pattern': 'lake'},
            'Parbat': {'base_temp': 23, 'base_humidity': 75, 'pattern': 'mountain'},
            'Baglung': {'base_temp': 26, 'base_humidity': 80, 'pattern': 'trade'},
            'Myagdi': {'base_temp': 22, 'base_humidity': 72, 'pattern': 'remote'},
            'Mustang': {'base_temp': 15, 'base_humidity': 45, 'pattern': 'desert'},
            'Manang': {'base_temp': 12, 'base_humidity': 40, 'pattern': 'alpine'}
        }
        
        # Weather descriptions based on conditions
        self.weather_descriptions = {
            'clear': ['Clear sky', 'Sunny', 'Bright sunshine'],
            'cloudy': ['Partly cloudy', 'Overcast', 'Cloudy'],
            'rainy': ['Light rain', 'Moderate rain', 'Heavy rain', 'Drizzle'],
            'monsoon': ['Monsoon rain', 'Intermittent showers', 'Monsoon clouds'],
            'misty': ['Misty', 'Foggy', 'Hazy conditions']
        }
        
    def get_current_time_factor(self):
        """Get time-based variation factor"""
        now = datetime.now()
        hour = now.hour
        minute = now.minute
        
        # Daily temperature curve (cooler at night, warmer during day)
        time_of_day = hour + minute / 60
        daily_factor = math.sin((time_of_day - 6) * math.pi / 12)  # Peak at 2 PM
        
        # Random variation to simulate weather changes
        random_factor = random.uniform(-0.3, 0.3)
        
        return daily_factor * 0.4 + random_factor

    def get_realistic_weather(self, city: str) -> Dict[str, Any]:
        """Get realistic weather data for a city"""
        now = datetime.now()
        cache_key = f"{city}_{now.strftime('%Y%m%d_%H%M')}"
        
        # Check if we need to update (every 5 minutes)
        if (city not in self.last_update or 
            (now - self.last_update[city]).seconds > self.update_interval):
            
            base = self.base_weather.get(city, self.base_weather['Pokhara'])
            time_factor = self.get_current_time_factor()
            
            # Calculate dynamic temperature
            temp_variation = time_factor * 8  # Up to 8°C variation
            temperature = base['base_temp'] + temp_variation
            
            # Calculate dynamic humidity (inverse relationship with temperature)
            humidity_variation = -time_factor * 15  # Humidity decreases when temp increases
            humidity = max(30, min(95, base['base_humidity'] + humidity_variation))
            
            # Wind speed based on weather pattern
            wind_speed = random.uniform(5, 20)
            if base['pattern'] == 'monsoon':
                wind_speed += random.uniform(0, 15)
            
            # Pressure variation
            pressure = 1013 + random.uniform(-20, 20)
            
            # Visibility based on humidity and pattern
            visibility = 10 - (humidity - 50) / 10
            if base['pattern'] in ['monsoon', 'alpine']:
                visibility *= 0.7
            
            # Weather condition based on humidity and pattern
            if humidity > 85:
                condition = 'rainy' if base['pattern'] == 'monsoon' else 'cloudy'
            elif humidity > 70:
                condition = 'cloudy'
            elif humidity < 50:
                condition = 'clear'
            else:
                condition = 'partly_cloudy'
            
            # Generate weather description
            descriptions = self.weather_descriptions.get(condition, ['Variable conditions'])
            description = random.choice(descriptions)
            
            # Create weather data
            weather_data = {
                'location': city,
                'temperature': round(temperature, 1),
                'humidity': round(humidity, 1),
                'wind_speed': round(wind_speed, 1),
                'pressure': round(pressure, 1),
                'visibility': round(max(1, visibility), 1),
                'description': description,
                'condition': condition,
                'timestamp': now.isoformat(),
                'demo_mode': True,
                'realistic_mode': True,
                'last_updated': now.strftime('%H:%M:%S')
            }
            
            # Cache the data
            self.weather_cache[city] = weather_data
            self.last_update[city] = now
            
            return weather_data
        
        # Return cached data if still fresh
        return self.weather_cache.get(city, self.get_fallback_weather(city))
    
    def get_fallback_weather(self, city: str) -> Dict[str, Any]:
        """Fallback weather data if cache fails"""
        base = self.base_weather.get(city, self.base_weather['Pokhara'])
        return {
            'location': city,
            'temperature': base['base_temp'],
            'humidity': base['base_humidity'],
            'wind_speed': 10,
            'pressure': 1013,
            'visibility': 8,
            'description': 'Variable conditions',
            'condition': 'partly_cloudy',
            'timestamp': datetime.now().isoformat(),
            'demo_mode': True,
            'realistic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def get_all_gandaki_weather(self, language='english') -> Dict[str, Any]:
        """Get weather for all Gandaki cities with realistic variations"""
        cities = {}
        temperatures = []
        humidities = []
        
        for city in self.base_weather.keys():
            weather = self.get_realistic_weather(city)
            cities[city] = weather
            temperatures.append(weather['temperature'])
            humidities.append(weather['humidity'])
        
        # Calculate summary statistics
        avg_temp = sum(temperatures) / len(temperatures)
        avg_humidity = sum(humidities) / len(humidities)
        warmest_city = max(cities.keys(), key=lambda x: cities[x]['temperature'])
        coolest_city = min(cities.keys(), key=lambda x: cities[x]['temperature'])
        
        return {
            'province': 'Gandaki Province',
            'cities': cities,
            'summary': {
                'total_cities': len(cities),
                'average_temperature': round(avg_temp, 1),
                'average_humidity': round(avg_humidity, 1),
                'warmest_city': warmest_city,
                'coolest_city': coolest_city,
                'temperature_range': f"{min(temperatures):.1f}°C - {max(temperatures):.1f}°C"
            },
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'demo_mode': True,
            'realistic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def get_dynamic_alerts(self, location: str, language='english') -> Dict[str, Any]:
        """Generate dynamic weather alerts based on current conditions"""
        weather = self.get_realistic_weather(location)
        alerts = []
        
        # Check for various alert conditions
        if weather['temperature'] > 35:
            alerts.append({
                'type': 'extreme_heat',
                'severity': 'high',
                'message': f"Extreme heat warning: {weather['temperature']}°C",
                'farming_advice': 'Increase irrigation, provide shade for crops',
                'timestamp': datetime.now().isoformat()
            })
        
        if weather['temperature'] < 5:
            alerts.append({
                'type': 'extreme_cold',
                'severity': 'high',
                'message': f"Extreme cold warning: {weather['temperature']}°C",
                'farming_advice': 'Protect crops from frost, use mulching',
                'timestamp': datetime.now().isoformat()
            })
        
        if weather['humidity'] > 85:
            alerts.append({
                'type': 'high_humidity',
                'severity': 'medium',
                'message': f"High humidity alert: {weather['humidity']}%",
                'farming_advice': 'Monitor for fungal diseases, improve ventilation',
                'timestamp': datetime.now().isoformat()
            })
        
        if weather['humidity'] < 30:
            alerts.append({
                'type': 'low_humidity',
                'severity': 'medium',
                'message': f"Low humidity alert: {weather['humidity']}%",
                'farming_advice': 'Increase irrigation frequency, mulch soil',
                'timestamp': datetime.now().isoformat()
            })
        
        if weather['wind_speed'] > 25:
            alerts.append({
                'type': 'strong_wind',
                'severity': 'medium',
                'message': f"Strong wind warning: {weather['wind_speed']} km/h",
                'farming_advice': 'Secure loose structures, stake tall plants',
                'timestamp': datetime.now().isoformat()
            })
        
        # Determine highest severity
        severity_order = {'low': 1, 'medium': 2, 'high': 3}
        highest_severity = 'none'
        if alerts:
            highest_severity = max(alerts, key=lambda x: severity_order.get(x['severity'], 0))['severity']
        
        return {
            'location': location,
            'alerts': alerts,
            'alert_count': len(alerts),
            'highest_severity': highest_severity,
            'current_weather': weather,
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'demo_mode': True,
            'realistic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def get_forecast(self, location: str, days: int = 5) -> Dict[str, Any]:
        """Generate realistic weather forecast"""
        base = self.base_weather.get(location, self.base_weather['Pokhara'])
        forecast = []
        
        for i in range(days):
            future_date = datetime.now() + timedelta(days=i)
            
            # Vary temperature slightly each day
            temp_variation = random.uniform(-3, 3)
            temperature = base['base_temp'] + temp_variation
            
            # Vary humidity
            humidity_variation = random.uniform(-10, 10)
            humidity = max(30, min(95, base['base_humidity'] + humidity_variation))
            
            # Generate condition based on humidity
            if humidity > 85:
                condition = 'rainy' if base['pattern'] == 'monsoon' else 'cloudy'
            elif humidity > 70:
                condition = 'cloudy'
            else:
                condition = 'partly_cloudy'
            
            descriptions = self.weather_descriptions.get(condition, ['Variable conditions'])
            description = random.choice(descriptions)
            
            forecast.append({
                'date': future_date.strftime('%Y-%m-%d'),
                'day': future_date.strftime('%A'),
                'temp': round(temperature, 1),
                'humidity': round(humidity, 1),
                'description': description,
                'condition': condition
            })
        
        return {
            'location': location,
            'forecast': forecast,
            'days': days,
            'timestamp': datetime.now().isoformat(),
            'demo_mode': True,
            'realistic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }

# Global instance
dynamic_weather = DynamicWeatherService()

def get_dynamic_weather_instance():
    """Get the global dynamic weather service instance"""
    return dynamic_weather

if __name__ == "__main__":
    print("🌤️  Dynamic Weather Service Test")
    print("=" * 50)
    
    # Test dynamic weather
    service = DynamicWeatherService()
    
    # Test individual city weather
    print("1. Testing individual city weather:")
    weather = service.get_realistic_weather('Pokhara')
    print(f"   Pokhara: {weather['temperature']}°C, {weather['humidity']}%, {weather['description']}")
    
    # Test all Gandaki cities
    print("\n2. Testing all Gandaki cities:")
    all_weather = service.get_all_gandaki_weather()
    print(f"   Average temperature: {all_weather['summary']['average_temperature']}°C")
    print(f"   Warmest city: {all_weather['summary']['warmest_city']}")
    print(f"   Coolest city: {all_weather['summary']['coolest_city']}")
    
    # Test dynamic alerts
    print("\n3. Testing dynamic alerts:")
    alerts = service.get_dynamic_alerts('Pokhara')
    print(f"   Active alerts: {alerts['alert_count']}")
    print(f"   Highest severity: {alerts['highest_severity']}")
    
    # Test forecast
    print("\n4. Testing forecast:")
    forecast = service.get_forecast('Pokhara', 3)
    print(f"   Forecast days: {len(forecast['forecast'])}")
    for day in forecast['forecast']:
        print(f"   {day['day']}: {day['temp']}°C, {day['description']}")
    
    print("\n✅ Dynamic weather service is working!")
