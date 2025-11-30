#!/usr/bin/env python3
"""
Test script for the enhanced AgriSathi API system
"""

import requests
import json
import time
from datetime import datetime

API_BASE = "http://localhost:5000/api"

def test_health_check():
    """Test the health check endpoint"""
    print("Testing health check...")
    
    try:
        response = requests.get(f"{API_BASE}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Health check passed: {data['status']}")
            print(f"  Version: {data['version']}")
            print(f"  Database: {data['database']}")
            print(f"  AI Providers: {data['ai_providers']}")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Health check error: {e}")
        return False

def test_legacy_diagnosis():
    """Test the legacy diagnosis endpoint"""
    print("\nTesting legacy diagnosis endpoint...")
    
    try:
        # Test data
        files = {'image': ('test.jpg', b'fake_image_data', 'image/jpeg')}
        data = {
            'crop_type': 'rice',
            'symptoms': 'brown spots on leaves',
            'location': 'Kathmandu',
            'language': 'english'
        }
        
        response = requests.post(f"{API_BASE}/diagnose", files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Legacy diagnosis works")
            print(f"  Disease: {result.get('disease', 'Unknown')}")
            print(f"  Confidence: {result.get('confidence', 0):.2f}")
            print(f"  Severity: {result.get('severity', 'Unknown')}")
            return True
        else:
            print(f"✗ Legacy diagnosis failed: {response.status_code}")
            try:
                error_data = response.json()
                print(f"  Error: {error_data.get('error', 'Unknown error')}")
            except:
                print(f"  Raw response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Legacy diagnosis error: {e}")
        return False

def test_enhanced_diagnosis():
    """Test the enhanced diagnosis endpoint"""
    print("\nTesting enhanced diagnosis endpoint...")
    
    try:
        # Test data
        files = {'image': ('test.jpg', b'fake_image_data', 'image/jpeg')}
        data = {
            'crop_type': 'rice',
            'symptoms': 'brown spots on leaves',
            'location': 'Kathmandu',
            'language': 'english'
        }
        
        response = requests.post(f"{API_BASE}/v2/diagnose", files=files, data=data)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Enhanced diagnosis works")
            print(f"  Disease: {result.get('disease', 'Unknown')}")
            print(f"  Confidence: {result.get('confidence', 0):.2f}")
            print(f"  Severity: {result.get('severity', 'Unknown')}")
            print(f"  AI Provider: {result.get('provider', 'Unknown')}")
            if result.get('diagnosis_id'):
                print(f"  Diagnosis ID: {result.get('diagnosis_id')}")
            return True
        else:
            print(f"✗ Enhanced diagnosis failed: {response.status_code}")
            try:
                error_data = response.json()
                print(f"  Error: {error_data.get('error', 'Unknown error')}")
            except:
                print(f"  Raw response: {response.text}")
            return False
    except Exception as e:
        print(f"✗ Enhanced diagnosis error: {e}")
        return False

def test_weather_api():
    """Test the weather API endpoint"""
    print("\nTesting weather API...")
    
    try:
        response = requests.get(f"{API_BASE}/weather/current?location=Kathmandu&language=english")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Weather API works")
            print(f"  Temperature: {result.get('temperature', 'Unknown')}°C")
            print(f"  Humidity: {result.get('humidity', 'Unknown')}%")
            print(f"  Condition: {result.get('condition', 'Unknown')}")
            return True
        else:
            print(f"✗ Weather API failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Weather API error: {e}")
        return False

def test_calendar_api():
    """Test the calendar API endpoint"""
    print("\nTesting calendar API...")
    
    try:
        response = requests.get(f"{API_BASE}/calendar/current?language=nepali")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Calendar API works")
            print(f"  Current Month: {result.get('current_month', 'Unknown')}")
            if result.get('activities'):
                print(f"  Activities: {len(result['activities'])} items")
            return True
        else:
            print(f"✗ Calendar API failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Calendar API error: {e}")
        return False

def test_user_registration():
    """Test user registration"""
    print("\nTesting user registration...")
    
    try:
        user_data = {
            'username': f'testuser_{int(time.time())}',
            'email': f'test_{int(time.time())}@example.com',
            'password': 'testpass123',
            'phone': '+977-9800000000',
            'location': 'Kathmandu',
            'language': 'english'
        }
        
        response = requests.post(f"{API_BASE}/auth/register", json=user_data)
        
        if response.status_code == 201:
            result = response.json()
            print(f"✓ User registration works")
            print(f"  User ID: {result['user']['id']}")
            print(f"  Username: {result['user']['username']}")
            print(f"  Access Token: {result['access_token'][:20]}...")
            return result['access_token']
        else:
            print(f"✗ User registration failed: {response.status_code}")
            try:
                error_data = response.json()
                print(f"  Error: {error_data.get('message', 'Unknown error')}")
            except:
                print(f"  Raw response: {response.text}")
            return None
    except Exception as e:
        print(f"✗ User registration error: {e}")
        return None

def test_admin_endpoints():
    """Test admin endpoints (these might fail without proper authentication)"""
    print("\nTesting admin endpoints...")
    
    # Try to access admin dashboard without auth
    try:
        response = requests.get(f"{API_BASE}/admin/dashboard")
        if response.status_code == 401:
            print("✓ Admin dashboard properly protected (401 Unauthorized)")
        elif response.status_code == 403:
            print("✓ Admin dashboard properly protected (403 Forbidden)")
        else:
            print(f"⚠ Admin dashboard returned: {response.status_code}")
    except Exception as e:
        print(f"✗ Admin dashboard test error: {e}")

def main():
    """Run all tests"""
    print("🌾 AgriSathi Enhanced API Test Suite")
    print("=" * 50)
    
    # Track test results
    results = []
    
    # Basic health check
    results.append(test_health_check())
    
    # Legacy API compatibility
    results.append(test_legacy_diagnosis())
    
    # Enhanced API features
    results.append(test_enhanced_diagnosis())
    
    # Weather and calendar
    results.append(test_weather_api())
    results.append(test_calendar_api())
    
    # Authentication
    token = test_user_registration()
    results.append(token is not None)
    
    # Admin endpoints
    test_admin_endpoints()
    
    # Summary
    print("\n" + "=" * 50)
    print("🔍 Test Results Summary")
    print("=" * 50)
    
    passed = sum(results)
    total = len(results)
    
    print(f"✓ Passed: {passed}/{total} tests")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("🎉 All tests passed! Enhanced system is working correctly.")
    else:
        print("⚠ Some tests failed. Please check the error messages above.")
    
    print("\n🚀 You can now:")
    print("  - Access the user interface: http://localhost:5000")
    print("  - View the admin panel: http://localhost:5000/admin")
    print("  - Check API health: http://localhost:5000/api/health")
    print("  - Test disease diagnosis with the web interface")

if __name__ == '__main__':
    main()
