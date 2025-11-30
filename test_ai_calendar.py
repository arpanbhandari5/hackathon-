#!/usr/bin/env python3
"""
Test script to demonstrate AI-enhanced crop calendar functionality
"""

from src.calendar_service import IndigenousCalendarService
import json
import requests
from datetime import datetime

BASE_URL = "http://127.0.0.1:5000/api"

def test_current_calendar_api():
    print("\n--- Testing /api/calendar/current Endpoint ---")
    try:
        # Test with english language and Pokhara location
        params = {"language": "english", "location": "Pokhara"}
        response = requests.get(f"{BASE_URL}/calendar/current", params=params)
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)
        
        data = response.json()
        
        print(f"API Response Status: {response.status_code}")
        print(f"Total Crops: {data.get('total_crops')}")
        print(f"Forecast Weather Summary: {data.get('forecast_weather_summary')}")
        print(f"Full Forecast (first day): {data.get('full_forecast', {}).get('forecast', [{}])[0]}")
        print(f"General Advice count: {len(data.get('general_advice', []))}")

        # Assertions to check for new data
        assert "month" in data
        assert "crops" in data
        assert "forecast_weather_summary" in data
        assert "full_forecast" in data
        assert "general_advice" in data
        assert isinstance(data["general_advice"], list)
        assert len(data["general_advice"]) > 0

        for crop_key, crop_info in data["crops"].items():
            print(f"\n--- Crop: {crop_info.get('english_name')} ---")
            print(f"  Stage: {crop_info.get('stage')}")
            print(f"  Historical Data: {crop_info.get('historical_data')}")
            print(f"  Recommendations count: {len(crop_info.get('recommendations', []))}")
            assert "stage" in crop_info
            assert "historical_data" in crop_info
            assert "recommendations" in crop_info
            assert isinstance(crop_info["recommendations"], list)
            # You can add more specific assertions for content if needed

        print("\n✅ /api/calendar/current endpoint test successful!")

    except requests.exceptions.RequestException as e:
        print(f"❌ Error testing /api/calendar/current endpoint: {e}")
    except AssertionError as e:
        print(f"❌ Assertion failed for /api/calendar/current endpoint: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

def test_ai_enhanced_calendar():
    print("🌾 AgriSathi AI-Enhanced Crop Calendar Test")
    print("=" * 60)
    
    # Initialize calendar service
    calendar_service = IndigenousCalendarService()
    
    # Get full calendar
    full_calendar = calendar_service.get_full_calendar()
    
    print(f"📅 Calendar Title: {full_calendar['title']}")
    print(f"📊 Total Months: {len(full_calendar['months'])}")
    print()
    
    # Show AI-enhanced crop information for each month
    for month_data in full_calendar['months']:
        month_name = month_data['month']
        english_name = month_data['english_name']
        
        print(f"🗓️  {month_name} ({english_name})")
        print("-" * 40)
        
        activities = month_data['activities']
        ai_supported_crops = ['धान', 'गहुँ', 'मकै', 'आलु', 'गोलभेंडा']
        
        for crop in ai_supported_crops:
            if crop in activities and isinstance(activities[crop], dict):
                crop_info = activities[crop]
                
                # Display AI-enhanced information
                print(f"  🌱 {crop}:")
                print(f"    Activity: {crop_info['activity']}")
                print(f"    AI Disease Risk: {crop_info['ai_disease_risk']}")
                print(f"    Care Tips: {crop_info['care_tips']}")
                print(f"    Disease Watch: {crop_info['disease_watch']}")
                print()
        
        # Show other crops (non-AI supported)
        other_crops = [k for k in activities.keys() if k not in ai_supported_crops and isinstance(activities[k], str)]
        if other_crops:
            print("  📋 Other Crops:")
            for crop in other_crops:
                print(f"    {crop}: {activities[crop]}")
            print()
        
        print("-" * 40)
        print()

def test_seasonal_advice():
    print("🤖 AI Disease Detection Integration Test")
    print("=" * 60)
    
    calendar_service = IndigenousCalendarService()
    
    # Test seasonal advice
    advice = calendar_service.get_seasonal_advice(
        culture='gurung',
        crop_type='rice',
        language='nepali'
    )
    
    print("Rice Seasonal Advice:")
    for tip in advice:
        print(f"  • {tip}")
    
    print("\n" + "=" * 60)

def show_ai_disease_summary():
    print("🔬 AI Disease Detection Summary")
    print("=" * 60)
    
    ai_supported_crops = {
        'धान': ['Brown Spot', 'Leaf Scald', 'Bacterial Blight', 'Sheath Blight', 'Blast', 'False Smut'],
        'मकै': ['Common Rust', 'Blight', 'Corn Rust', 'Leaf Blight', 'Gray Leaf Spot', 'Northern Leaf Blight', 'Ear Rot', 'Stalk Rot'],
        'आलु': ['Early Blight', 'Late Blight'],
        'गोलभेंडा': ['Bacterial Spot', 'Leaf Mold', 'Mosaic Virus', 'Bacterial Wilt', 'Late Blight', 'Septoria Leaf Spot', 'Target Spot', 'Leaf Curl', 'Fruit Rot', 'Anthracnose'],
        'गहुँ': ['Storage pests', 'Fungal diseases']
    }
    
    print("AI-Supported Crops and Their Common Diseases:")
    for crop, diseases in ai_supported_crops.items():
        print(f"\n🌱 {crop}:")
        for disease in diseases:
            print(f"   • {disease}")
    
    print(f"\n📊 Total AI-Supported Crops: {len(ai_supported_crops)}")
    print(f"📊 Total Disease Types Detected: {sum(len(diseases) for diseases in ai_supported_crops.values())}")

if __name__ == "__main__":
    # Ensure the Flask app is running before running this test.
    # You can run the Flask app using 'python app.py' in a separate terminal.
    test_current_calendar_api()
    test_ai_enhanced_calendar() # Keep existing tests
    test_seasonal_advice()
    show_ai_disease_summary()
