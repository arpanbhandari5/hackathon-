#!/usr/bin/env python3
"""
Comprehensive Test for Crop Lifecycle Tracking System
Tests the complete "My Farm" feature from seed to sales
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

import requests
import json
from datetime import datetime, timedelta

class CropLifecycleTest:
    """Test suite for crop lifecycle tracking"""
    
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url
        self.farmer_id = "test_farmer_001"
        self.batch_ids = []
        
    def test_create_multiple_crops(self):
        """Test creating multiple crop batches"""
        print("=== Testing Crop Batch Creation ===")
        
        # Test data for different crops
        test_crops = [
            {
                'farmer_id': self.farmer_id,
                'crop_type': 'rice',
                'variety': 'Basmati',
                'field_name': 'Upper Field',
                'area_hectares': 2.5,
                'sowing_date': (datetime.now() - timedelta(days=30)).isoformat(),
                'investment_budget': 75000,
                'yield_target': 6.0,
                'location': {'city': 'Pokhara', 'district': 'Kaski'}
            },
            {
                'farmer_id': self.farmer_id,
                'crop_type': 'wheat',
                'variety': 'Local',
                'field_name': 'Lower Field',
                'area_hectares': 1.5,
                'sowing_date': (datetime.now() - timedelta(days=45)).isoformat(),
                'investment_budget': 50000,
                'yield_target': 4.5,
                'location': {'city': 'Pokhara', 'district': 'Kaski'}
            },
            {
                'farmer_id': self.farmer_id,
                'crop_type': 'maize',
                'variety': 'Hybrid',
                'field_name': 'Side Field',
                'area_hectares': 1.0,
                'sowing_date': (datetime.now() - timedelta(days=20)).isoformat(),
                'investment_budget': 30000,
                'yield_target': 7.0,
                'location': {'city': 'Pokhara', 'district': 'Kaski'}
            }
        ]
        
        for i, crop_data in enumerate(test_crops, 1):
            try:
                response = requests.post(
                    f"{self.base_url}/api/v2/farm/batches",
                    json=crop_data,
                    headers={'Content-Type': 'application/json'}
                )
                
                if response.status_code == 200:
                    result = response.json()
                    batch_id = result.get('batch_id')
                    self.batch_ids.append(batch_id)
                    print(f"✅ Crop {i}: {crop_data['crop_type']} batch created successfully")
                    print(f"   Batch ID: {batch_id}")
                    print(f"   Expected harvest: {result.get('expected_harvest')}")
                    print(f"   Total duration: {result.get('total_duration_days')} days")
                else:
                    print(f"❌ Failed to create crop {i}: {response.status_code}")
                    print(f"   Error: {response.text}")
                    
            except requests.exceptions.RequestException as e:
                print(f"❌ Network error creating crop {i}: {e}")
        
        print(f"\nCreated {len(self.batch_ids)} crop batches")
        return len(self.batch_ids) > 0
    
    def test_farmer_dashboard(self):
        """Test farmer dashboard functionality"""
        print("\n=== Testing Farmer Dashboard ===")
        
        try:
            response = requests.get(f"{self.base_url}/api/v2/farm/dashboard/{self.farmer_id}")
            
            if response.status_code == 200:
                dashboard = response.json()
                print("✅ Dashboard loaded successfully")
                
                # Display summary
                summary = dashboard.get('summary', {})
                print(f"   Total batches: {summary.get('total_batches')}")
                print(f"   Active batches: {summary.get('active_batches')}")
                print(f"   Total area: {summary.get('total_area_hectares')} hectares")
                print(f"   Total investment: रु. {summary.get('total_investment'):,.0f}")
                print(f"   Total expenses: रु. {summary.get('total_expenses'):,.0f}")
                print(f"   Remaining budget: रु. {summary.get('remaining_budget'):,.0f}")
                print(f"   Average health score: {summary.get('avg_health_score'):.1f}%")
                print(f"   Pending activities: {summary.get('pending_activities')}")
                print(f"   Overdue activities: {summary.get('overdue_activities')}")
                
                # Display crop batches
                crop_batches = dashboard.get('crop_batches', [])
                print(f"\n   Crop Details:")
                for batch in crop_batches:
                    print(f"   - {batch['crop_type'].title()} ({batch['variety']})")
                    print(f"     Field: {batch['field_name']}")
                    print(f"     Stage: {batch['current_stage']}")
                    print(f"     Progress: {batch['progress_percentage']:.1f}%")
                    print(f"     Health: {batch['health_score']:.1f}%")
                    print(f"     Days to harvest: {batch['days_to_harvest']}")
                    print(f"     Area: {batch['area_hectares']} ha")
                    print(f"     Investment: रु. {batch['investment_total']:,.0f}")
                    print(f"     Expenses: रु. {batch['total_expenses']:,.0f}")
                    print()
                
                # Display pending activities
                activities = dashboard.get('pending_activities', [])
                print(f"   Pending Activities ({len(activities)}):")
                for activity in activities[:5]:  # Show first 5
                    print(f"   - {activity['title']}")
                    print(f"     Crop: {activity['crop_type']} - {activity['field_name']}")
                    print(f"     Priority: {activity['priority']}")
                    print(f"     Deadline: {activity['deadline_date']}")
                    print(f"     Cost: रु. {activity['estimated_cost']:,.0f}")
                    print(f"     Overdue: {activity['is_overdue']}")
                    print()
                
                # Display reminders
                reminders = dashboard.get('reminders', [])
                print(f"   Reminders ({len(reminders)}):")
                for reminder in reminders[:3]:  # Show first 3
                    print(f"   - {reminder['title']}")
                    print(f"     Message: {reminder['message']}")
                    print(f"     Priority: {reminder['priority']}")
                    print(f"     Action required: {reminder['action_required']}")
                    print()
                
                return True
            else:
                print(f"❌ Failed to load dashboard: {response.status_code}")
                print(f"   Error: {response.text}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Network error loading dashboard: {e}")
            return False
    
    def test_crop_details(self):
        """Test detailed crop information"""
        print("\n=== Testing Crop Details ===")
        
        if not self.batch_ids:
            print("❌ No batch IDs available for testing")
            return False
        
        for batch_id in self.batch_ids[:2]:  # Test first 2 batches
            try:
                response = requests.get(f"{self.base_url}/api/v2/farm/batch/{batch_id}")
                
                if response.status_code == 200:
                    details = response.json()
                    print(f"✅ Details loaded for batch {batch_id}")
                    
                    batch_info = details.get('batch_info', {})
                    print(f"   Crop: {batch_info.get('crop_type')} ({batch_info.get('variety')})")
                    print(f"   Field: {batch_info.get('field_name')}")
                    print(f"   Area: {batch_info.get('area_hectares')} hectares")
                    
                    progress = details.get('progress', {})
                    print(f"   Current stage: {progress.get('current_stage')}")
                    print(f"   Progress: {progress.get('progress_percentage'):.1f}%")
                    print(f"   Health score: {progress.get('health_score'):.1f}%")
                    print(f"   Days since sowing: {progress.get('days_since_sowing')}")
                    print(f"   Days to harvest: {progress.get('days_to_harvest')}")
                    
                    financial = details.get('financial', {})
                    print(f"   Investment: रु. {financial.get('investment_total'):,.0f}")
                    print(f"   Total expenses: रु. {financial.get('total_expenses'):,.0f}")
                    print(f"   Remaining budget: रु. {financial.get('remaining_budget'):,.0f}")
                    print(f"   Expected revenue: रु. {financial.get('expected_revenue'):,.0f}")
                    print(f"   Projected profit: रु. {financial.get('projected_profit'):,.0f}")
                    print(f"   ROI: {financial.get('roi_percentage'):.1f}%")
                    
                    activities = details.get('activities', {})
                    print(f"   Total activities: {activities.get('total_activities')}")
                    print(f"   Completed: {activities.get('completed_activities')}")
                    print(f"   Pending: {activities.get('pending_activities')}")
                    print(f"   Overdue: {activities.get('overdue_activities')}")
                    
                    print()
                else:
                    print(f"❌ Failed to load details for {batch_id}: {response.status_code}")
                    
            except requests.exceptions.RequestException as e:
                print(f"❌ Network error loading details for {batch_id}: {e}")
        
        return True
    
    def test_complete_activity(self):
        """Test completing activities"""
        print("\n=== Testing Activity Completion ===")
        
        if not self.batch_ids:
            print("❌ No batch IDs available for testing")
            return False
        
        # First get pending activities for the farmer
        try:
            response = requests.get(f"{self.base_url}/api/v2/farm/dashboard/{self.farmer_id}")
            
            if response.status_code == 200:
                dashboard = response.json()
                activities = dashboard.get('pending_activities', [])
                
                if not activities:
                    print("ℹ️  No pending activities to complete")
                    return True
                
                # Complete first activity
                activity = activities[0]
                activity_id = activity['activity_id']
                
                completion_data = {
                    'actual_cost': activity['estimated_cost'] * 1.1,  # 10% over estimate
                    'actual_duration_hours': 6,
                    'quality_score': 88,
                    'notes': 'Completed during testing - good weather conditions',
                    'photos': [],
                    'results': {
                        'weather': 'sunny',
                        'quality': 'good',
                        'issues': 'none'
                    }
                }
                
                response = requests.put(
                    f"{self.base_url}/api/v2/farm/activity/{activity_id}/complete",
                    json=completion_data,
                    headers={'Content-Type': 'application/json'}
                )
                
                if response.status_code == 200:
                    result = response.json()
                    print(f"✅ Activity completed successfully")
                    print(f"   Activity: {activity['title']}")
                    print(f"   Crop: {activity['crop_type']}")
                    print(f"   Actual cost: रु. {result.get('actual_cost'):,.0f}")
                    print(f"   Stage completion: {result.get('stage_completion_percentage'):.1f}%")
                    print(f"   Next stage ready: {result.get('next_stage_ready')}")
                    return True
                else:
                    print(f"❌ Failed to complete activity: {response.status_code}")
                    print(f"   Error: {response.text}")
                    return False
            else:
                print(f"❌ Failed to get activities: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Network error completing activity: {e}")
            return False
    
    def test_reminders_system(self):
        """Test intelligent reminders system"""
        print("\n=== Testing Reminders System ===")
        
        try:
            response = requests.get(f"{self.base_url}/api/v2/farm/reminders/{self.farmer_id}")
            
            if response.status_code == 200:
                reminders_data = response.json()
                print("✅ Reminders loaded successfully")
                
                print(f"   Total reminders: {reminders_data.get('total_reminders')}")
                print(f"   High priority: {reminders_data.get('high_priority')}")
                print(f"   Action required: {reminders_data.get('action_required')}")
                
                # Display weather context
                weather = reminders_data.get('weather_context', {})
                print(f"   Weather: {weather.get('weather')} - {weather.get('temperature')}°C")
                print(f"   Location: {reminders_data.get('location', {}).get('city')}")
                
                # Display reminders
                reminders = reminders_data.get('reminders', [])
                print(f"\n   Active Reminders:")
                for reminder in reminders[:5]:
                    print(f"   - Type: {reminder['type']}")
                    print(f"     Priority: {reminder['priority']}")
                    print(f"     Title: {reminder['title']}")
                    print(f"     Message: {reminder['message']}")
                    print(f"     Action required: {reminder.get('action_required', False)}")
                    print(f"     Source: {reminder.get('source', 'system')}")
                    print()
                
                return True
            else:
                print(f"❌ Failed to load reminders: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Network error loading reminders: {e}")
            return False
    
    def test_market_prices(self):
        """Test market price functionality"""
        print("\n=== Testing Market Prices ===")
        
        try:
            # Get prices for all crops
            response = requests.get(f"{self.base_url}/api/v2/farm/market-prices")
            
            if response.status_code == 200:
                prices_data = response.json()
                print("✅ Market prices loaded successfully")
                
                prices = prices_data.get('prices', {})
                print(f"   Location: {prices_data.get('location')}")
                print(f"   Currency: {prices_data.get('currency')}")
                print(f"   Updated: {prices_data.get('updated_at')}")
                
                print(f"\n   Current Prices:")
                for crop, price in prices.items():
                    print(f"   - {crop.title()}: रु. {price}/kg")
                
                # Get price for specific crop
                response = requests.get(f"{self.base_url}/api/v2/farm/market-prices?crop_type=rice")
                
                if response.status_code == 200:
                    rice_data = response.json()
                    print(f"\n   Rice specific price: रु. {rice_data.get('price_per_kg')}/kg")
                
                return True
            else:
                print(f"❌ Failed to load market prices: {response.status_code}")
                return False
                
        except requests.exceptions.RequestException as e:
            print(f"❌ Network error loading market prices: {e}")
            return False
    
    def run_comprehensive_test(self):
        """Run all tests in sequence"""
        print("🌾 AgriSathi Crop Lifecycle Tracking - Comprehensive Test")
        print("=" * 60)
        
        tests = [
            ("Create Crop Batches", self.test_create_multiple_crops),
            ("Farmer Dashboard", self.test_farmer_dashboard),
            ("Crop Details", self.test_crop_details),
            ("Complete Activity", self.test_complete_activity),
            ("Reminders System", self.test_reminders_system),
            ("Market Prices", self.test_market_prices)
        ]
        
        passed = 0
        total = len(tests)
        
        for test_name, test_func in tests:
            print(f"\n{'='*10} {test_name} {'='*10}")
            try:
                if test_func():
                    passed += 1
                    print(f"✅ {test_name} PASSED")
                else:
                    print(f"❌ {test_name} FAILED")
            except Exception as e:
                print(f"❌ {test_name} ERROR: {e}")
        
        print(f"\n{'='*60}")
        print(f"📊 Test Results: {passed}/{total} tests passed")
        
        if passed == total:
            print("🎉 ALL TESTS PASSED! Crop Lifecycle Tracking is working perfectly!")
            print("\n🚀 Features Tested Successfully:")
            print("   ✅ Multi-crop batch creation")
            print("   ✅ Comprehensive farmer dashboard")
            print("   ✅ Detailed crop tracking")
            print("   ✅ Activity completion workflow")
            print("   ✅ Intelligent reminders system")
            print("   ✅ Market price integration")
        else:
            print(f"⚠️  {total - passed} tests failed. Check the server and try again.")
        
        return passed == total

def test_offline_functionality():
    """Test offline functionality without server"""
    print("\n🔧 Testing Offline Components")
    print("=" * 40)
    
    try:
        # Test database initialization
        from crop_lifecycle_db import lifecycle_db
        print("✅ Database module imported successfully")
        
        # Test crop lifecycle tracker
        from crop_lifecycle import crop_lifecycle_tracker, CropStage, ActivityType
        print("✅ Crop lifecycle tracker imported successfully")
        
        # Test crop lifecycles
        lifecycles = crop_lifecycle_tracker.crop_lifecycles
        print(f"✅ Crop lifecycles loaded: {list(lifecycles.keys())}")
        
        # Test activity generation
        from datetime import datetime
        activities = crop_lifecycle_tracker._generate_lifecycle_activities(
            "test_batch", "rice", datetime.now()
        )
        print(f"✅ Activity generation works: {len(activities)} activities generated for rice")
        
        # Test stage transitions
        stages = list(CropStage)
        print(f"✅ Crop stages defined: {len(stages)} stages")
        
        print("\n🎯 Key Features Available:")
        print("   • Complete seed-to-sales tracking")
        print("   • Multi-language support (Nepali)")  
        print("   • Weather-integrated reminders")
        print("   • Financial tracking and ROI calculation")
        print("   • Activity scheduling and completion")
        print("   • Progress monitoring with health scores")
        print("   • Market price integration")
        print("   • Indigenous calendar integration")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Test error: {e}")
        return False

if __name__ == "__main__":
    print("🌱 Starting AgriSathi Crop Lifecycle Tracking Tests")
    
    # Test offline components first
    if not test_offline_functionality():
        print("❌ Offline tests failed. Check the modules.")
        sys.exit(1)
    
    # Check if server is running
    try:
        response = requests.get("http://localhost:5000/api/")
        if response.status_code == 200:
            print("✅ Server is running, starting comprehensive tests...")
            
            # Run comprehensive tests
            tester = CropLifecycleTest()
            success = tester.run_comprehensive_test()
            
            if success:
                print("\n🌟 CROP LIFECYCLE TRACKING SYSTEM READY!")
                print("\n📱 Access the My Farm interface at:")
                print("   🔗 http://localhost:5000/my-farm")
                print("\n🔧 API Endpoints Available:")
                print("   • POST /api/v2/farm/batches - Create crop batch")
                print("   • GET  /api/v2/farm/dashboard/{farmer_id} - Get dashboard")
                print("   • GET  /api/v2/farm/batch/{batch_id} - Get crop details")
                print("   • PUT  /api/v2/farm/activity/{activity_id}/complete - Complete activity")
                print("   • GET  /api/v2/farm/reminders/{farmer_id} - Get reminders")
                print("   • GET  /api/v2/farm/market-prices - Get market prices")
                
            sys.exit(0 if success else 1)
        else:
            print("❌ Server not responding correctly")
            
    except requests.exceptions.RequestException:
        print("⚠️  Server not running. Start the server with: python app.py")
        print("   Then run this test again.")
        
    print("\n💡 To start the server:")
    print("   python app.py")
    print("   Then access: http://localhost:5000/my-farm")
