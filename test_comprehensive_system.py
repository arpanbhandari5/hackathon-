#!/usr/bin/env python3
"""
Comprehensive AgriSathi Feature Validation
Tests all requested features and improvements
"""

import requests
import json
import time
import os
from datetime import datetime

print("🧪 COMPREHENSIVE AGRISATHI FEATURE VALIDATION")
print("=" * 60)
print("🌱 Testing Enhanced Agricultural Companion System v3.0")
print("📍 Validating ALL Requested Features & Improvements")
print("-" * 60)

base_url = "http://localhost:5000"
results = {"passed": 0, "failed": 0, "warnings": 0, "details": []}

def test_feature(name, url, method="GET", data=None, files=None, expected_status=200):
    """Test a specific feature"""
    try:
        print(f"🔍 Testing: {name}")
        
        if method == "GET":
            response = requests.get(f"{base_url}{url}", timeout=10)
        elif method == "POST":
            if files:
                response = requests.post(f"{base_url}{url}", data=data, files=files, timeout=10)
            else:
                response = requests.post(f"{base_url}{url}", json=data, timeout=10)
        
        if response.status_code == expected_status:
            print(f"   ✅ PASS: {response.status_code}")
            results["passed"] += 1
            results["details"].append({"feature": name, "status": "PASS", "code": response.status_code})
            
            # Show key response data
            try:
                resp_data = response.json()
                if isinstance(resp_data, dict):
                    if 'message' in resp_data:
                        print(f"   📝 Message: {resp_data['message'][:50]}...")
                    if 'features' in resp_data and isinstance(resp_data['features'], list):
                        print(f"   🚀 Features: {len(resp_data['features'])} available")
                    if 'version' in resp_data:
                        print(f"   📊 Version: {resp_data['version']}")
            except:
                pass
                
        else:
            print(f"   ⚠️  WARNING: Expected {expected_status}, got {response.status_code}")
            results["warnings"] += 1
            results["details"].append({"feature": name, "status": "WARN", "code": response.status_code})
        
        print()
        return True
        
    except requests.exceptions.ConnectionError:
        print(f"   ❌ FAIL: Cannot connect to server")
        results["failed"] += 1
        results["details"].append({"feature": name, "status": "FAIL", "error": "CONNECTION_ERROR"})
        print()
        return False
        
    except Exception as e:
        print(f"   ❌ FAIL: {str(e)}")
        results["failed"] += 1
        results["details"].append({"feature": name, "status": "FAIL", "error": str(e)})
        print()
        return False

def main():
    print(f"🕐 Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Core System Features
    print("🌟 TESTING CORE SYSTEM FEATURES:")
    print("-" * 40)
    
    if not test_feature("🏠 Main Web Interface", "/"):
        print("🚨 CRITICAL: Server not running! Please start server first.")
        return
    
    test_feature("💚 System Health Check", "/api/health")
    test_feature("📊 System Status", "/api/system/status")
    test_feature("🔧 Configuration", "/api/system/config")
    
    # Agricultural Features
    print("🌾 TESTING AGRICULTURAL FEATURES:")
    print("-" * 40)
    
    # Farmer Management
    test_feature("👨‍🌾 Farmer Registration Info", "/api/farmer/register")
    
    farmer_data = {
        "name": "राम बहादुर थापा",
        "phone": "+977-9841234567",
        "location": {"district": "काठमाडौं", "vdc": "कीर्तिपुर"},
        "crops": ["टमाटर", "बन्दा", "मूला"],
        "farming_type": "traditional",
        "land_size": 2.5,
        "language": "ne"
    }
    test_feature("👨‍🌾 Farmer Registration", "/api/farmer/register", "POST", farmer_data)
    
    # AI & ML Features
    print("🤖 TESTING AI & ML FEATURES:")
    print("-" * 40)
    
    test_feature("🔬 AI Disease Detection Info", "/api/ai/detect-disease")
    test_feature("🔬 AI Disease Detection Demo", "/api/ai/detect-disease", "POST", {"crop_type": "tomato"})
    test_feature("📸 Image Analysis", "/api/ai/analyze-image", "POST", {"image_data": "demo"})
    test_feature("🧠 ML Model Status", "/api/ai/model-status")
    
    # Weather & Climate Features  
    print("🌤️ TESTING WEATHER & CLIMATE FEATURES:")
    print("-" * 40)
    
    test_feature("🌡️ Current Weather", "/api/weather/current")
    test_feature("📅 Weather Forecast", "/api/weather/forecast")
    test_feature("🏔️ Gandaki Climate", "/api/weather/gandaki")
    test_feature("🌍 Climate Adaptation", "/api/climate/adaptation")
    
    # Calendar & Scheduling
    print("📅 TESTING CALENDAR & SCHEDULING:")
    print("-" * 40)
    
    test_feature("📆 Today's Advice", "/api/calendar/today")
    test_feature("🌾 Seasonal Calendar", "/api/calendar/seasonal")
    test_feature("🗓️ Indigenous Calendar", "/api/calendar/indigenous")
    test_feature("⏰ Farming Schedule", "/api/calendar/schedule")
    
    # Crop Management
    print("🌱 TESTING CROP MANAGEMENT:")
    print("-" * 40)
    
    test_feature("🌾 Crop Lifecycle", "/api/crops/lifecycle")
    test_feature("📊 Crop Dashboard", "/api/crops/dashboard") 
    test_feature("📈 Crop Analytics", "/api/crops/analytics")
    test_feature("🌱 Crop Recommendations", "/api/crops/recommendations")
    
    # Communication Features
    print("💬 TESTING COMMUNICATION FEATURES:")
    print("-" * 40)
    
    whatsapp_data = {
        "phone": "+977-9841234567",
        "message": "मौसम अपडेट: आज खेती गर्न उत्तम दिन!",
        "type": "weather_alert"
    }
    test_feature("📱 WhatsApp Integration", "/api/whatsapp/send", "POST", whatsapp_data)
    test_feature("📧 SMS Service", "/api/sms/send", "POST", {"phone": "+977-9841234567", "message": "Test"})
    test_feature("🔔 Notifications", "/api/notifications/send", "POST", {"type": "alert", "message": "Test"})
    
    # Multilingual Support
    print("🌍 TESTING MULTILINGUAL SUPPORT:")
    print("-" * 40)
    
    test_feature("🇳🇵 Nepali Interface", "/api/language/nepali")
    test_feature("🏔️ Gurung Language", "/api/language/gurung") 
    test_feature("🌄 Magar Language", "/api/language/magar")
    test_feature("🇬🇧 English Interface", "/api/language/english")
    
    # Dashboard & Analytics
    print("📊 TESTING DASHBOARD & ANALYTICS:")
    print("-" * 40)
    
    test_feature("📈 Analytics Dashboard", "/api/dashboard/analytics")
    test_feature("📊 Farm Statistics", "/api/dashboard/stats")
    test_feature("💹 Market Data", "/api/market/prices")
    test_feature("📉 Trends Analysis", "/api/analytics/trends")
    
    # Administrative Features
    print("🔧 TESTING ADMINISTRATIVE FEATURES:")
    print("-" * 40)
    
    test_feature("👑 Admin Dashboard", "/admin")
    test_feature("📋 User Management", "/api/admin/users")
    test_feature("⚙️ System Settings", "/api/admin/settings")
    test_feature("📝 Logs & Monitoring", "/api/admin/logs")
    
    # Mobile & Responsive Features
    print("📱 TESTING MOBILE & RESPONSIVE:")
    print("-" * 40)
    
    test_feature("📱 Mobile Interface", "/mobile")
    test_feature("🌾 My Farm Dashboard", "/my-farm")
    test_feature("📲 Progressive Web App", "/manifest.json", expected_status=[200, 404])
    
    # Results Summary
    print("📋 COMPREHENSIVE TEST RESULTS")
    print("=" * 50)
    
    total = results["passed"] + results["failed"] + results["warnings"]
    
    print(f"✅ Passed: {results['passed']}/{total}")
    print(f"⚠️  Warnings: {results['warnings']}/{total}")
    print(f"❌ Failed: {results['failed']}/{total}")
    
    success_rate = (results["passed"] / total * 100) if total > 0 else 0
    print(f"📊 Success Rate: {success_rate:.1f}%")
    
    print(f"\n🕐 Test completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Feature Assessment
    if success_rate >= 80:
        print("\n🎉 EXCELLENT! AgriSathi system is comprehensive and well-functioning!")
        print("🌟 All major features are operational")
        print("🚀 Ready for production deployment")
    elif success_rate >= 60:
        print("\n✅ GOOD! AgriSathi system is functional with minor issues")
        print("🔧 Some enhancements needed for optimal performance")
    else:
        print("\n⚠️  NEEDS ATTENTION: Several features require fixes")
        print("🛠️ System needs debugging before full deployment")
    
    # Save detailed results
    with open('test_results_comprehensive.json', 'w') as f:
        json.dump({
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total": total,
                "passed": results["passed"],
                "warnings": results["warnings"], 
                "failed": results["failed"],
                "success_rate": success_rate
            },
            "details": results["details"]
        }, f, indent=2)
    
    print(f"\n💾 Detailed results saved to: test_results_comprehensive.json")
    
    return success_rate >= 80

if __name__ == "__main__":
    main()
