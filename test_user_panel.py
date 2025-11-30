#!/usr/bin/env python3
"""
User Panel Test - Enhanced Weather System
"""

import requests

def test_user_panel():
    """Test user panel accessibility"""
    print("🌐 AgriSathi User Panel - Enhanced Weather System")
    print("=" * 50)
    
    try:
        # Test main page
        response = requests.get('http://127.0.0.1:5000/')
        print(f"✅ Main page: Status {response.status_code}")
        
        # Test enhanced weather endpoint
        response = requests.get('http://127.0.0.1:5000/api/weather/gandaki?language=english')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Gandaki weather: {len(data.get('cities', {}))} cities available")
        
        # Test comprehensive alerts
        response = requests.get('http://127.0.0.1:5000/api/weather/alerts/comprehensive?location=Pokhara&language=english')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Weather alerts: {data.get('alert_count', 0)} active alerts")
        
        # Test calendar
        response = requests.get('http://127.0.0.1:5000/api/calendar/current?language=english')
        if response.status_code == 200:
            data = response.json()
            print(f"✅ AI Calendar: {data.get('month', 'N/A')} month data")
        
        print()
        print("📱 USER PANEL FEATURES:")
        print("• Enhanced Weather Dashboard")
        print("• Gandaki Province Weather (11 cities)")
        print("• Comprehensive Weather Alerts")
        print("• AI-Enhanced Crop Calendar")
        print("• Disease Detection System")
        print("• Multilingual Support")
        print()
        print("🌍 Access at: http://127.0.0.1:5000/static/index.html")
        print("🌍 Direct access: http://127.0.0.1:5000/")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_user_panel()
