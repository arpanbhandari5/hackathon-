#!/usr/bin/env python3
"""
Test specific weather features
"""

import requests
import json

def test_gandaki_weather():
    """Test Gandaki Province weather in detail"""
    print("🏔️  GANDAKI PROVINCE WEATHER DETAILS")
    print("=" * 50)
    
    response = requests.get('http://127.0.0.1:5000/api/weather/gandaki?language=english')
    if response.status_code == 200:
        data = response.json()
        cities = data.get('cities', {})
        
        print(f"Province: {data.get('province', 'Unknown')}")
        print(f"Cities: {len(cities)}")
        print()
        
        for city, weather in cities.items():
            if 'error' not in weather:
                print(f"📍 {city}:")
                print(f"  Temperature: {weather.get('temperature', 'N/A')}°C")
                print(f"  Humidity: {weather.get('humidity', 'N/A')}%")
                print(f"  Description: {weather.get('description', 'N/A')}")
                print(f"  Wind: {weather.get('wind_speed', 'N/A')} km/h")
                print(f"  Pressure: {weather.get('pressure', 'N/A')} hPa")
                print()

def test_comprehensive_alerts():
    """Test comprehensive weather alerts"""
    print("🚨 COMPREHENSIVE WEATHER ALERTS")
    print("=" * 50)
    
    response = requests.get('http://127.0.0.1:5000/api/weather/alerts/comprehensive?location=Pokhara&language=english')
    if response.status_code == 200:
        data = response.json()
        print(f"Location: {data.get('location', 'Unknown')}")
        print(f"Alert Count: {data.get('alert_count', 0)}")
        print(f"Highest Severity: {data.get('highest_severity', 'none')}")
        print()
        
        # Show current weather
        current = data.get('current_weather', {})
        print("Current Weather:")
        print(f"  Temperature: {current.get('temperature', 'N/A')}°C")
        print(f"  Humidity: {current.get('humidity', 'N/A')}%")
        print(f"  Description: {current.get('description', 'N/A')}")
        print()
        
        # Show alerts with recommendations
        alerts = data.get('alerts', [])
        if alerts:
            print("Active Alerts:")
            for i, alert in enumerate(alerts, 1):
                print(f"  {i}. {alert.get('type', 'Unknown').replace('_', ' ').title()} ({alert.get('severity', 'unknown')} severity)")
                print(f"     Message: {alert.get('message', 'N/A')}")
                print(f"     Impact: {alert.get('farming_impact', 'N/A')}")
                print(f"     Recommendations:")
                for rec in alert.get('recommendations', []):
                    print(f"       - {rec}")
                print()
        else:
            print("✅ No active weather alerts")

def test_city_comparison():
    """Test weather comparison between cities"""
    print("🌡️  CITY WEATHER COMPARISON")
    print("=" * 50)
    
    cities = ['Pokhara', 'Gorkha', 'Mustang', 'Manang']
    
    for city in cities:
        response = requests.get(f'http://127.0.0.1:5000/api/weather/current?location={city}')
        if response.status_code == 200:
            data = response.json()
            print(f"📍 {city}:")
            print(f"  🌡️  {data.get('temperature', 'N/A')}°C")
            print(f"  💧 {data.get('humidity', 'N/A')}%")
            print(f"  🌤️  {data.get('description', 'N/A')}")
            print(f"  💨 {data.get('wind_speed', 'N/A')} km/h")
            print()

if __name__ == "__main__":
    test_gandaki_weather()
    print()
    test_comprehensive_alerts()
    print()
    test_city_comparison()
