#!/usr/bin/env python3
"""
Test Farmer Registration API
"""
import requests
import json
import sys

def test_farmer_registration():
    """Test the farmer registration endpoint"""
    
    # Test data
    test_data = {
        "name": "Test Farmer",
        "phone": "9841234567",
        "location": "Pokhara",
        "culture": "gurung",
        "language": "nepali",
        "crops": ["rice", "wheat"]
    }
    
    try:
        print("🚀 Testing Farmer Registration API...")
        print(f"Sending data: {json.dumps(test_data, indent=2)}")
        
        response = requests.post(
            "http://localhost:5000/api/farmers/register",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response Headers: {dict(response.headers)}")
        print(f"Response Body: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get("success"):
                print("✅ Registration successful!")
                print(f"Farmer ID: {result.get('farmer_id')}")
                return True
            else:
                print("❌ Registration failed!")
                print(f"Error: {result.get('error', 'Unknown error')}")
                return False
        else:
            print("❌ HTTP Error!")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Server is not running or not accessible")
        return False
    except requests.exceptions.Timeout:
        print("❌ Timeout Error: Request took too long")
        return False
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        return False

def test_duplicate_registration():
    """Test duplicate registration handling"""
    
    # Same phone number
    test_data = {
        "name": "Another Farmer",
        "phone": "9841234567",  # Same phone
        "location": "Kathmandu",
        "culture": "magar",
        "language": "nepali",
        "crops": ["tomato"]
    }
    
    try:
        print("\n🔄 Testing Duplicate Registration...")
        
        response = requests.post(
            "http://localhost:5000/api/farmers/register",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 500:
            result = response.json()
            if "UNIQUE constraint failed" in result.get("error", ""):
                print("✅ Duplicate handling working correctly!")
                return True
        
        return False
        
    except Exception as e:
        print(f"❌ Error testing duplicate: {e}")
        return False

def test_invalid_data():
    """Test invalid data handling"""
    
    # Missing required fields
    test_data = {
        "name": "Test Farmer"
        # Missing phone, location, etc.
    }
    
    try:
        print("\n🧪 Testing Invalid Data...")
        
        response = requests.post(
            "http://localhost:5000/api/farmers/register",
            json=test_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        # Should return an error
        if response.status_code == 500:
            print("✅ Invalid data handling working!")
            return True
        
        return False
        
    except Exception as e:
        print(f"❌ Error testing invalid data: {e}")
        return False

if __name__ == "__main__":
    print("🌾 AgriSathi Farmer Registration API Test")
    print("=" * 50)
    
    # Test sequence
    tests = [
        ("Basic Registration", test_farmer_registration),
        ("Duplicate Registration", test_duplicate_registration),
        ("Invalid Data", test_invalid_data)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name}: PASSED")
            else:
                print(f"❌ {test_name}: FAILED")
        except Exception as e:
            print(f"❌ {test_name}: ERROR - {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 All tests passed! Registration API is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the output above.")
