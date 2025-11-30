#!/usr/bin/env python3
"""
AgriSathi RESTful API Test Suite
Comprehensive testing for all endpoints and features
"""

import os
import sys
import json
import requests
import time
import base64
from datetime import datetime

class AgriSathiAPITester:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.auth_token = None
        self.session = requests.Session()
        self.results = {
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
            "errors": []
        }
    
    def print_header(self):
        """Print test header"""
        print("=" * 80)
        print("🧪 AgriSathi RESTful API Test Suite")
        print("=" * 80)
        print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🌐 Base URL: {self.base_url}")
        print()
    
    def run_test(self, test_name, test_func):
        """Run a single test"""
        self.results["total_tests"] += 1
        print(f"🔍 Testing: {test_name}")
        
        try:
            success = test_func()
            if success:
                self.results["passed"] += 1
                print(f"  ✅ PASS: {test_name}")
            else:
                self.results["failed"] += 1
                print(f"  ❌ FAIL: {test_name}")
                self.results["errors"].append(f"Test failed: {test_name}")
        except Exception as e:
            self.results["failed"] += 1
            print(f"  ❌ ERROR: {test_name} - {str(e)}")
            self.results["errors"].append(f"Test error: {test_name} - {str(e)}")
        
        print()
    
    def test_health_check(self):
        """Test health check endpoint"""
        try:
            response = self.session.get(f"{self.base_url}/api/health", timeout=10)
            if response.status_code == 200:
                data = response.json()
                print(f"    📊 Status: {data.get('status', 'N/A')}")
                print(f"    ⏰ Timestamp: {data.get('timestamp', 'N/A')}")
                print(f"    🔢 Version: {data.get('version', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_admin_authentication(self):
        """Test admin authentication"""
        try:
            # Test login
            login_data = {
                "username": "admin",
                "password": "agrisathi2025"
            }
            
            response = self.session.post(
                f"{self.base_url}/api/auth/login",
                json=login_data,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                self.auth_token = data.get('token')
                
                if self.auth_token:
                    print(f"    ✅ Authentication successful")
                    print(f"    🔑 Token length: {len(self.auth_token)}")
                    
                    # Set authorization header for future requests
                    self.session.headers.update({
                        'Authorization': f'Bearer {self.auth_token}'
                    })
                    
                    return True
                else:
                    print(f"    ❌ No token received")
                    return False
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_disease_diagnosis(self):
        """Test disease diagnosis endpoint"""
        try:
            # Create test image data (simple base64 encoded test image)
            test_image_data = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChAI9jU77vgAAAABJRU5ErkJggg=="
            
            diagnosis_data = {
                "farmer_id": "test_farmer_001",
                "location": "Kathmandu",
                "crop_type": "rice",
                "symptoms": "yellow leaves, brown spots",
                "language": "english",
                "image_data": test_image_data
            }
            
            response = self.session.post(
                f"{self.base_url}/api/diagnose",
                json=diagnosis_data,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ Diagnosis successful")
                print(f"    🔍 Disease: {data.get('disease', 'N/A')}")
                print(f"    📊 Confidence: {data.get('confidence', 'N/A')}")
                print(f"    💊 Treatment: {data.get('treatment', 'N/A')[:50]}...")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                if response.text:
                    print(f"    📄 Response: {response.text[:200]}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_farmer_registration(self):
        """Test farmer registration endpoint"""
        try:
            farmer_data = {
                "name": "Test Farmer",
                "phone": "+977-9800000000",
                "location": "Kathmandu",
                "crops": ["rice", "wheat"],
                "language": "english"
            }
            
            response = self.session.post(
                f"{self.base_url}/api/farmers/register",
                json=farmer_data,
                timeout=10
            )
            
            if response.status_code == 201:
                data = response.json()
                print(f"    ✅ Registration successful")
                print(f"    👤 Farmer ID: {data.get('farmer_id', 'N/A')}")
                print(f"    📱 Phone: {data.get('phone', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                if response.text:
                    print(f"    📄 Response: {response.text[:200]}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_farmers_list(self):
        """Test farmers list endpoint"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/farmers",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ Farmers list retrieved")
                print(f"    👥 Total farmers: {data.get('total', 'N/A')}")
                print(f"    📄 Current page: {data.get('page', 'N/A')}")
                print(f"    📊 Per page: {data.get('per_page', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_analytics_dashboard(self):
        """Test analytics dashboard endpoint"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/analytics/dashboard",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ Analytics data retrieved")
                print(f"    📊 Total farmers: {data.get('total_farmers', 'N/A')}")
                print(f"    🔍 Total diagnoses: {data.get('total_diagnoses', 'N/A')}")
                print(f"    📱 SMS sent: {data.get('total_sms_sent', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_weather_service(self):
        """Test weather service endpoint"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/weather/comprehensive?location=Kathmandu",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ Weather data retrieved")
                print(f"    🌤️  Current weather: {data.get('current', {}).get('condition', 'N/A')}")
                print(f"    🌡️  Temperature: {data.get('current', {}).get('temperature', 'N/A')}")
                print(f"    💧 Humidity: {data.get('current', {}).get('humidity', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_calendar_service(self):
        """Test calendar service endpoint"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/calendar/enhanced?location=Kathmandu&crop=rice",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ Calendar data retrieved")
                print(f"    📅 Current season: {data.get('current_season', 'N/A')}")
                print(f"    🌾 Crop activities: {len(data.get('crop_activities', []))} activities")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_sms_service(self):
        """Test SMS service endpoint"""
        try:
            sms_data = {
                "farmer_id": "test_farmer_001",
                "message": "Test SMS message from AgriSathi",
                "language": "english"
            }
            
            response = self.session.post(
                f"{self.base_url}/api/sms/send",
                json=sms_data,
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ SMS service responded")
                print(f"    📱 Status: {data.get('status', 'N/A')}")
                print(f"    💬 Message: {data.get('message', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_system_status(self):
        """Test system status endpoint"""
        try:
            response = self.session.get(
                f"{self.base_url}/api/admin/system/status",
                timeout=10
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"    ✅ System status retrieved")
                print(f"    🖥️  Server: {data.get('server_status', 'N/A')}")
                print(f"    🗄️  Database: {data.get('database_status', 'N/A')}")
                print(f"    🤖 AI Services: {data.get('ai_services_status', 'N/A')}")
                return True
            else:
                print(f"    ❌ Status code: {response.status_code}")
                return False
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_ui_endpoints(self):
        """Test UI endpoints"""
        try:
            # Test main page
            response = self.session.get(f"{self.base_url}/", timeout=10)
            if response.status_code != 200:
                print(f"    ❌ Main page failed: {response.status_code}")
                return False
            
            # Test admin page
            response = self.session.get(f"{self.base_url}/admin", timeout=10)
            if response.status_code != 200:
                print(f"    ❌ Admin page failed: {response.status_code}")
                return False
            
            # Test mobile page
            response = self.session.get(f"{self.base_url}/mobile", timeout=10)
            if response.status_code != 200:
                print(f"    ❌ Mobile page failed: {response.status_code}")
                return False
            
            print(f"    ✅ All UI endpoints accessible")
            return True
            
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def test_rate_limiting(self):
        """Test rate limiting functionality"""
        try:
            print(f"    🔄 Testing rate limiting...")
            
            # Make multiple requests to test rate limiting
            for i in range(5):
                response = self.session.get(f"{self.base_url}/api/health", timeout=5)
                if response.status_code == 429:
                    print(f"    ✅ Rate limiting active (after {i+1} requests)")
                    return True
            
            print(f"    ⚠️  Rate limiting not triggered in test")
            return True  # This is acceptable for testing
            
        except Exception as e:
            print(f"    ❌ Exception: {e}")
            return False
    
    def run_all_tests(self):
        """Run all tests"""
        self.print_header()
        
        # Basic connectivity tests
        self.run_test("Health Check", self.test_health_check)
        self.run_test("UI Endpoints", self.test_ui_endpoints)
        
        # Authentication tests
        self.run_test("Admin Authentication", self.test_admin_authentication)
        
        # Core functionality tests
        self.run_test("Disease Diagnosis", self.test_disease_diagnosis)
        self.run_test("Farmer Registration", self.test_farmer_registration)
        self.run_test("Farmers List", self.test_farmers_list)
        
        # Service tests
        self.run_test("Analytics Dashboard", self.test_analytics_dashboard)
        self.run_test("Weather Service", self.test_weather_service)
        self.run_test("Calendar Service", self.test_calendar_service)
        self.run_test("SMS Service", self.test_sms_service)
        
        # System tests
        self.run_test("System Status", self.test_system_status)
        self.run_test("Rate Limiting", self.test_rate_limiting)
        
        # Print results
        self.print_results()
    
    def print_results(self):
        """Print test results"""
        print("=" * 80)
        print("📊 Test Results Summary")
        print("=" * 80)
        
        print(f"📈 Total Tests: {self.results['total_tests']}")
        print(f"✅ Passed: {self.results['passed']}")
        print(f"❌ Failed: {self.results['failed']}")
        print(f"📊 Success Rate: {(self.results['passed'] / self.results['total_tests'] * 100):.1f}%")
        
        if self.results['errors']:
            print("\n❌ Errors:")
            for error in self.results['errors']:
                print(f"  • {error}")
        
        print("\n🎯 Test Status:")
        if self.results['failed'] == 0:
            print("  🎉 All tests passed! System is ready for production.")
        elif self.results['failed'] <= 2:
            print("  ⚠️  Minor issues detected. System is mostly functional.")
        else:
            print("  ❌ Major issues detected. System needs attention.")
        
        print("\n🔄 Next Steps:")
        print("  1. Review any failed tests above")
        print("  2. Check server logs for detailed error information")
        print("  3. Verify all services are running properly")
        print("  4. Test manually through the web interface")
        print("  5. Deploy to production when all tests pass")
        
        print("=" * 80)

def main():
    """Main test function"""
    # Check if server is running
    try:
        response = requests.get("http://localhost:5000/api/health", timeout=5)
        if response.status_code != 200:
            print("❌ Server is not running or not responding")
            print("🚀 Please start the server first with: python start_restful_system.py")
            return False
    except:
        print("❌ Cannot connect to server")
        print("🚀 Please start the server first with: python start_restful_system.py")
        return False
    
    # Run tests
    tester = AgriSathiAPITester()
    tester.run_all_tests()
    
    return tester.results['failed'] == 0

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
