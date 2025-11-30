# AgriSathi Test Suite

import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

def test_imports():
    """Test that all main modules can be imported"""
    try:
        from ai_detection import CropDiseaseDetector
        from sms_service import SMSService
        from calendar_service import IndigenousCalendarService
        from weather_service import WeatherService
        from database import Database
        assert True
    except ImportError as e:
        pytest.fail(f"Import error: {e}")

def test_ai_detection():
    """Test AI detection module"""
    from ai_detection import CropDiseaseDetector
    
    detector = CropDiseaseDetector()
    
    # Test disease info retrieval
    disease_info = detector.get_disease_info('rice_blast', 'nepali')
    assert 'name' in disease_info
    assert 'symptoms' in disease_info
    assert 'treatment' in disease_info

def test_sms_service():
    """Test SMS service module"""
    from sms_service import SMSService
    
    sms_service = SMSService()
    
    # Test message formatting
    message = sms_service.format_message(
        'weather_alert',
        'nepali',
        weather_info='Test weather info'
    )
    assert 'मौसम चेतावनी' in message

def test_calendar_service():
    """Test indigenous calendar service"""
    from calendar_service import IndigenousCalendarService
    
    calendar_service = IndigenousCalendarService()
    
    # Test seasonal advice
    advice = calendar_service.get_seasonal_advice('gurung', 'rice', 'nepali')
    assert 'culture' in advice
    assert 'current_month' in advice

def test_weather_service():
    """Test weather service module"""
    from weather_service import WeatherService
    
    weather_service = WeatherService()
    
    # Test weather analysis
    mock_weather = {
        'temperature': 25,
        'humidity': 70,
        'description': 'partly cloudy'
    }
    
    analysis = weather_service.analyze_weather_for_farming(mock_weather)
    assert 'alerts' in analysis
    assert 'recommendations' in analysis

def test_database():
    """Test database operations"""
    from database import Database
    
    # Test with in-memory database
    os.environ['DATABASE_URL'] = 'sqlite:///:memory:'
    db = Database()
    
    # Test farmer registration
    farmer_data = {
        'name': 'Test Farmer',
        'phone': '+9771234567890',
        'location': 'Test Location',
        'culture': 'gurung',
        'language': 'nepali',
        'crops': ['rice', 'maize']
    }
    
    farmer_id = db.register_farmer(farmer_data)
    assert farmer_id > 0
    
    # Test farmer retrieval
    farmer = db.get_farmer(farmer_id=farmer_id)
    assert farmer is not None
    assert farmer['name'] == 'Test Farmer'

if __name__ == '__main__':
    pytest.main([__file__])
