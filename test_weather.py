#!/usr/bin/env python3
"""
Real-time Weather Setup for AgriSathi
This script shows how to configure real-time weather data
"""

import os
from src.weather_service import WeatherService

def setup_realtime_weather():
    """Setup real-time weather with instructions"""
    print("🌦️ AgriSathi Real-time Weather Setup\n")
    
    # Check current API key
    api_key = os.getenv('OPENWEATHER_API_KEY')
    
    if not api_key or api_key == 'your-openweather-api-key':
        print("❌ No OpenWeather API key found")
        print("\n📋 To enable real-time weather:")
        print("1. Visit: https://openweathermap.org/api")
        print("2. Sign up for free API key")
        print("3. Add to .env file: OPENWEATHER_API_KEY=your_actual_key")
        print("4. Restart the server")
        print("\n🔧 Currently using enhanced demo mode")
    else:
        print(f"✅ API key configured: {api_key[:10]}...")
    
    # Test weather service
    print("\n🧪 Testing weather service...")
    weather_service = WeatherService()
    
    # Test multiple locations
    locations = ['Kathmandu', 'Pokhara', 'Chitwan']
    
    for location in locations:
        print(f"\n📍 {location}:")
        weather = weather_service.get_current_weather(location)
        
        if weather.get('demo_mode'):
            print(f"   🎭 Demo: {weather.get('temperature', 'N/A')}°C, {weather.get('description', 'N/A')}")
            print(f"   💧 Humidity: {weather.get('humidity', 'N/A')}%")
            print(f"   💨 Wind: {weather.get('wind_speed', 'N/A')} km/h")
            if weather.get('note'):
                print(f"   📝 Note: {weather['note']}")
        else:
            print(f"   🌡️ Real: {weather.get('temperature', 'N/A')}°C, {weather.get('description', 'N/A')}")
            print(f"   💧 Humidity: {weather.get('humidity', 'N/A')}%")
            print(f"   💨 Wind: {weather.get('wind_speed', 'N/A')} km/h")
    
    # Test weather alerts
    print("\n🚨 Testing weather alerts...")
    try:
        alerts = weather_service.get_weather_alerts('Kathmandu', 'english')
        print(f"   Risk level: {alerts.get('analysis', {}).get('risk_level', 'unknown')}")
        print(f"   Recommendations: {len(alerts.get('analysis', {}).get('recommendations', []))}")
    except AttributeError:
        print("   Weather alerts method not available")

if __name__ == "__main__":
    setup_realtime_weather()
