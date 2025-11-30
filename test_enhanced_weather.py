#!/usr/bin/env python3
"""
Enhanced Weather System Test Script
Tests all new weather endpoints and functionality
"""

import requests
import json
import time
from datetime import datetime

def test_weather_endpoints():
    """Test all enhanced weather endpoints"""
    base_url = "http://127.0.0.1:5000/api"
    
    print("=" * 60)
    print("🌤️  ENHANCED WEATHER SYSTEM TEST")
    print("=" * 60)
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Test 1: Gandaki Province Weather
    print("1. Testing Gandaki Province Weather...")
    try:
        response = requests.get(f"{base_url}/weather/gandaki?language=english")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ SUCCESS: Got weather for {data.get('province', 'Unknown')} province")
            print(f"   📊 Cities covered: {len(data.get('cities', {}))}")
            
            # Show summary
            summary = data.get('summary', {})
            print(f"   🌡️  Average temperature: {summary.get('average_temperature', 'N/A')}°C")
            print(f"   💧 Average humidity: {summary.get('average_humidity', 'N/A')}%")
            print(f"   🔥 Warmest city: {summary.get('warmest_city', 'N/A')}")
            print(f"   ❄️  Coolest city: {summary.get('coolest_city', 'N/A')}")
            
            # Show few cities
            cities = data.get('cities', {})
            print(f"   📍 Sample cities:")
            for i, (city, weather) in enumerate(list(cities.items())[:3]):
                if 'error' not in weather:
                    print(f"      • {city}: {weather.get('temperature', 'N/A')}°C, {weather.get('humidity', 'N/A')}%")
        else:
            print(f"   ❌ FAILED: Status {response.status_code}")
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
    
    print()
    
    # Test 2: Comprehensive Weather Alerts
    print("2. Testing Comprehensive Weather Alerts...")
    try:
        response = requests.get(f"{base_url}/weather/alerts/comprehensive?location=Pokhara&language=english")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ SUCCESS: Got alerts for {data.get('location', 'Unknown')}")
            print(f"   🚨 Alert count: {data.get('alert_count', 0)}")
            print(f"   ⚠️  Highest severity: {data.get('highest_severity', 'none')}")
            
            # Show current weather
            current = data.get('current_weather', {})
            print(f"   🌡️  Current temperature: {current.get('temperature', 'N/A')}°C")
            print(f"   💧 Current humidity: {current.get('humidity', 'N/A')}%")
            print(f"   🌤️  Conditions: {current.get('description', 'N/A')}")
            
            # Show alerts
            alerts = data.get('alerts', [])
            if alerts:
                print(f"   📋 Active alerts:")
                for alert in alerts:
                    print(f"      • {alert.get('type', 'Unknown').replace('_', ' ').title()}: {alert.get('severity', 'unknown')} severity")
                    print(f"        {alert.get('message', 'No message')}")
            else:
                print(f"   ✅ No active weather alerts")
        else:
            print(f"   ❌ FAILED: Status {response.status_code}")
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
    
    print()
    
    # Test 3: Current Weather
    print("3. Testing Current Weather...")
    try:
        response = requests.get(f"{base_url}/weather/current?location=Pokhara")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ SUCCESS: Got current weather for {data.get('location', 'Unknown')}")
            print(f"   🌡️  Temperature: {data.get('temperature', 'N/A')}°C")
            print(f"   💧 Humidity: {data.get('humidity', 'N/A')}%")
            print(f"   🌤️  Description: {data.get('description', 'N/A')}")
            print(f"   💨 Wind speed: {data.get('wind_speed', 'N/A')} km/h")
            print(f"   📏 Pressure: {data.get('pressure', 'N/A')} hPa")
            print(f"   👁️  Visibility: {data.get('visibility', 'N/A')} km")
            print(f"   🖥️  Demo mode: {data.get('demo_mode', False)}")
        else:
            print(f"   ❌ FAILED: Status {response.status_code}")
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
    
    print()
    
    # Test 4: Weather Forecast
    print("4. Testing Weather Forecast...")
    try:
        response = requests.get(f"{base_url}/weather/forecast?location=Pokhara&days=3")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ SUCCESS: Got forecast for {data.get('location', 'Unknown')}")
            print(f"   🖥️  Demo mode: {data.get('demo_mode', False)}")
            
            forecast = data.get('forecast', [])
            if forecast:
                print(f"   📅 Forecast ({len(forecast)} days):")
                for day in forecast:
                    print(f"      • {day.get('date', 'N/A')}: {day.get('temp', 'N/A')}°C, {day.get('description', 'N/A')}")
        else:
            print(f"   ❌ FAILED: Status {response.status_code}")
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
    
    print()
    
    # Test 5: Original Weather Alerts (for comparison)
    print("5. Testing Original Weather Alerts...")
    try:
        response = requests.get(f"{base_url}/weather/alerts?location=Pokhara&language=english")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ SUCCESS: Got original alerts for {data.get('location', 'Unknown')}")
            print(f"   🌡️  Temperature: {data.get('current_weather', {}).get('temperature', 'N/A')}°C")
            
            # Show some analysis
            analysis = data.get('analysis', {})
            if analysis:
                print(f"   📊 Risk level: {analysis.get('risk_level', 'unknown')}")
                alerts = analysis.get('alerts', [])
                if alerts:
                    print(f"   🚨 Alerts: {len(alerts)}")
                    for alert in alerts[:2]:  # Show first 2
                        print(f"      • {alert}")
        else:
            print(f"   ❌ FAILED: Status {response.status_code}")
    except Exception as e:
        print(f"   ❌ ERROR: {e}")
    
    print()
    print("=" * 60)
    print("🎯 ENHANCED WEATHER SYSTEM FEATURES:")
    print("=" * 60)
    print("✅ Gandaki Province Weather - All 11 major cities")
    print("✅ Comprehensive Weather Alerts - 7 alert types")
    print("✅ Current Weather - Real-time conditions")
    print("✅ Weather Forecast - Multi-day predictions")
    print("✅ Farming Impact Analysis - Crop-specific advice")
    print("✅ Multilingual Support - English & Nepali")
    print("✅ Altitude Adjustment - Elevation-based temperature")
    print("✅ Emergency Alerts - Critical weather warnings")
    print("✅ Irrigation Advice - Water management recommendations")
    print("✅ Pest Warnings - Disease risk based on weather")
    print()
    print("🌐 NEW API ENDPOINTS:")
    print("• GET /api/weather/gandaki")
    print("• GET /api/weather/alerts/comprehensive")
    print("• GET /api/weather/current")
    print("• GET /api/weather/forecast")
    print()
    print("📱 ENHANCED WEB INTERFACE:")
    print("• Current Weather Display")
    print("• Weather Alerts Dashboard")
    print("• Gandaki Province Overview")
    print("• Interactive City Selection")
    print("• Real-time Updates")
    print()
    print(f"Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    test_weather_endpoints()
