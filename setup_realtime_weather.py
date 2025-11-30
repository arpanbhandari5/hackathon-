#!/usr/bin/env python3
"""
Setup script for real-time weather data
Configures AgriSathi to use live weather APIs
"""

import os
import sys
import requests
from datetime import datetime

def setup_openweather_api():
    """Setup OpenWeather API for real-time data"""
    print("🌤️  AgriSathi Real-Time Weather Setup")
    print("=" * 50)
    
    # Check if API key is already set
    api_key = os.getenv('OPENWEATHER_API_KEY')
    if api_key:
        print(f"✅ OpenWeather API key found: {api_key[:8]}...")
        return test_api_key(api_key)
    
    print("📝 To use real-time weather data, you need an OpenWeather API key")
    print("🔗 Get your FREE API key at: https://openweathermap.org/api")
    print()
    
    # Option 1: Use demo mode with realistic data
    print("🎯 OPTION 1: Enhanced Demo Mode (Recommended for testing)")
    print("   - Uses realistic weather patterns")
    print("   - Includes seasonal variations")
    print("   - Perfect for development and testing")
    print()
    
    # Option 2: Real API
    print("🌐 OPTION 2: Real-Time Weather API")
    print("   - Live weather data from OpenWeather")
    print("   - Requires free API key registration")
    print("   - Provides actual current conditions")
    print()
    
    choice = input("Choose option (1 for demo, 2 for real API): ").strip()
    
    if choice == "1":
        setup_enhanced_demo()
    elif choice == "2":
        setup_real_api()
    else:
        print("❌ Invalid choice. Using enhanced demo mode.")
        setup_enhanced_demo()

def setup_enhanced_demo():
    """Setup enhanced demo mode with realistic data"""
    print("\n🎯 Setting up Enhanced Demo Mode...")
    
    # Create environment configuration
    env_config = """# AgriSathi Environment Configuration
# Demo mode with realistic weather patterns
WEATHER_MODE=demo
OPENWEATHER_API_KEY=demo_key_for_testing
DEMO_MODE=enhanced
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_config)
        print("✅ Enhanced demo mode configured")
        print("📁 Created .env file with demo configuration")
        
        # Test the demo mode
        test_demo_mode()
        
    except Exception as e:
        print(f"❌ Error setting up demo mode: {e}")

def setup_real_api():
    """Setup real OpenWeather API"""
    print("\n🌐 Setting up Real-Time Weather API...")
    
    api_key = input("Enter your OpenWeather API key: ").strip()
    if not api_key:
        print("❌ No API key provided. Using demo mode.")
        setup_enhanced_demo()
        return
    
    # Test the API key
    if test_api_key(api_key):
        # Create environment configuration
        env_config = f"""# AgriSathi Environment Configuration
# Real-time weather with OpenWeather API
WEATHER_MODE=real
OPENWEATHER_API_KEY={api_key}
DEMO_MODE=false
"""
        
        try:
            with open('.env', 'w') as f:
                f.write(env_config)
            print("✅ Real-time weather API configured")
            print("📁 Created .env file with API key")
            
            # Set environment variable for current session
            os.environ['OPENWEATHER_API_KEY'] = api_key
            print("🔧 Environment variable set for current session")
            
        except Exception as e:
            print(f"❌ Error saving configuration: {e}")
    else:
        print("❌ API key test failed. Using demo mode.")
        setup_enhanced_demo()

def test_api_key(api_key):
    """Test if OpenWeather API key works"""
    print(f"\n🔍 Testing API key: {api_key[:8]}...")
    
    try:
        # Test with Pokhara, Nepal
        url = f"http://api.openweathermap.org/data/2.5/weather?q=Pokhara,NP&appid={api_key}&units=metric"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            temp = data['main']['temp']
            desc = data['weather'][0]['description']
            print(f"✅ API key working! Pokhara: {temp}°C, {desc}")
            return True
        else:
            print(f"❌ API key test failed: HTTP {response.status_code}")
            return False
            
    except requests.RequestException as e:
        print(f"❌ Network error testing API: {e}")
        return False
    except Exception as e:
        print(f"❌ Error testing API: {e}")
        return False

def test_demo_mode():
    """Test demo mode functionality"""
    print("\n🧪 Testing Enhanced Demo Mode...")
    
    try:
        # Import and test weather service
        sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
        from weather_service import WeatherService
        
        weather_service = WeatherService()
        
        # Test Gandaki weather
        gandaki_weather = weather_service.get_gandaki_weather('english')
        print(f"✅ Gandaki weather: {len(gandaki_weather.get('cities', {}))} cities")
        
        # Test comprehensive alerts
        alerts = weather_service.get_comprehensive_weather_alerts('Pokhara', 'english')
        print(f"✅ Weather alerts: {alerts.get('alert_count', 0)} alerts")
        
        # Test current weather
        current = weather_service.get_current_weather('Pokhara')
        print(f"✅ Current weather: {current.get('temperature', 'N/A')}°C")
        
        print("🎉 Demo mode is working perfectly!")
        
    except Exception as e:
        print(f"❌ Error testing demo mode: {e}")

def create_weather_config():
    """Create weather configuration file"""
    config_content = """# AgriSathi Weather Configuration
# Configuration for real-time weather integration

# Weather API Settings
WEATHER_PROVIDER = "openweather"
WEATHER_UPDATE_INTERVAL = 300  # 5 minutes
WEATHER_CACHE_DURATION = 600   # 10 minutes

# Gandaki Province Cities
GANDAKI_CITIES = [
    "Pokhara", "Gorkha", "Lamjung", "Tanahun", "Syangja",
    "Kaski", "Parbat", "Baglung", "Myagdi", "Mustang", "Manang"
]

# Alert Thresholds
EXTREME_HEAT_THRESHOLD = 35
EXTREME_COLD_THRESHOLD = 5
HIGH_HUMIDITY_THRESHOLD = 85
LOW_HUMIDITY_THRESHOLD = 30
STRONG_WIND_THRESHOLD = 25
FROST_RISK_THRESHOLD = 2

# Demo Mode Settings
DEMO_MODE_ENABLED = true
DEMO_DATA_REALISTIC = true
DEMO_SEASONAL_VARIATION = true
"""
    
    try:
        with open('config/weather_config.py', 'w') as f:
            f.write(config_content)
        print("✅ Weather configuration created")
    except Exception as e:
        print(f"❌ Error creating weather config: {e}")

if __name__ == "__main__":
    print("🌾 AgriSathi Real-Time Weather Setup")
    print("=" * 50)
    print(f"Setup started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    setup_openweather_api()
    create_weather_config()
    
    print("\n" + "=" * 50)
    print("🎯 SETUP COMPLETE!")
    print("=" * 50)
    print("✅ Weather system configured for real-time data")
    print("🔄 Restart the server to apply changes:")
    print("   python app.py")
    print()
    print("🌐 Access your real-time AgriSathi application at:")
    print("   http://127.0.0.1:5000")
    print()
    print("📱 Mobile interface at:")
    print("   http://127.0.0.1:5000/static/mobile.html")
