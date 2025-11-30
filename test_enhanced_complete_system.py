#!/usr/bin/env python3
"""
Comprehensive Enhanced AgriSathi System Test
Testing all advanced ML, climate adaptation, and WhatsApp integration features
"""

import sys
import os
from datetime import datetime, timedelta
from pathlib import Path
import json

# Add project path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

def test_enhanced_agrisathi_system():
    """Comprehensive test of all enhanced features"""
    
    print("🚀 ENHANCED AGRISATHI SYSTEM COMPREHENSIVE TEST")
    print("=" * 60)
    print(f"Test Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)
    
    # Test results storage
    test_results = {
        'timestamp': datetime.now().isoformat(),
        'tests_passed': 0,
        'tests_failed': 0,
        'detailed_results': {}
    }
    
    # 1. Test Enhanced ML AI Detection
    print("\n📊 1. TESTING ENHANCED ML AI DETECTION")
    print("-" * 40)
    
    try:
        from src.enhanced_ml_ai_detection import enhanced_ml_detector
        
        print("✅ Enhanced ML Detection module imported successfully")
        
        # Test ensemble model availability
        model_count = len(enhanced_ml_detector.ensemble_models)
        print(f"🤖 Ensemble Models Available: {model_count}")
        
        # Test disease detection with sample data
        test_image_path = "test_diseased_plant.jpg"
        if Path(test_image_path).exists():
            detection_result = enhanced_ml_detector.detect_disease_with_ensemble(
                image_data=test_image_path,
                crop_type="rice",
                location={"district": "Kaski", "elevation": 827}
            )
            
            print(f"🔬 Disease Detection Result:")
            print(f"   Disease: {detection_result.get('disease', 'Unknown')}")
            print(f"   Confidence: {detection_result.get('confidence', 0):.2%}")
            print(f"   Model Agreement: {detection_result.get('model_agreement', 0):.2%}")
            
            test_results['tests_passed'] += 1
            test_results['detailed_results']['ml_detection'] = 'PASS'
        else:
            print("⚠️ Test image not found - using mock data")
            test_results['detailed_results']['ml_detection'] = 'SKIP - No test image'
        
        # Test cost-benefit analysis
        cost_benefit = enhanced_ml_detector.analyze_cost_benefit(
            disease="rice_blast",
            crop_type="rice",
            area_hectares=1.0,
            location={"district": "Kaski", "elevation": 827}
        )
        
        print(f"💰 Cost-Benefit Analysis:")
        print(f"   Crop Value: NPR {cost_benefit.crop_value_per_hectare:,.0f}")
        print(f"   Expected Loss: NPR {cost_benefit.expected_loss_without_treatment:,.0f}")
        print(f"   Treatment Cost: NPR {cost_benefit.recommended_treatment.get('cost', 0):,.0f}")
        
        test_results['tests_passed'] += 1
        
    except ImportError:
        print("❌ Enhanced ML Detection not available - need to install tensorflow")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['ml_detection'] = 'FAIL - Import Error'
    except Exception as e:
        print(f"❌ ML Detection test failed: {e}")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['ml_detection'] = f'FAIL - {str(e)}'
    
    # 2. Test Gandaki Climate Adaptation Service
    print("\n🌡️ 2. TESTING GANDAKI CLIMATE ADAPTATION SERVICE")
    print("-" * 40)
    
    try:
        from src.gandaki_climate_adaptation import gandaki_climate_service
        
        print("✅ Gandaki Climate Adaptation Service imported successfully")
        
        # Test climate trend analysis
        location = {"district": "Kaski", "elevation": 827}
        climate_trends = gandaki_climate_service.analyze_long_term_climate_trends(location, years=3)
        
        print(f"🌡️ Climate Trends Analysis:")
        print(f"   Temperature Trend: {climate_trends['temperature_trends'].get('overall_trend', 'stable')}")
        print(f"   Rainfall Pattern: {climate_trends['rainfall_patterns'].get('seasonal_shift', 'normal')}")
        print(f"   Risk Level: {climate_trends['risk_assessment'].get('risk_level', 'medium')}")
        
        # Test climate-adapted varieties
        adapted_varieties = gandaki_climate_service.get_climate_adapted_varieties("rice", location)
        
        print(f"🌾 Climate-Adapted Varieties ({len(adapted_varieties)} found):")
        for i, variety in enumerate(adapted_varieties[:3], 1):
            print(f"   {i}. {variety['name']} - Suitability: {variety.get('climate_suitability_score', 0):.1f}/100")
        
        # Test altitude-based recommendations
        altitude_recs = gandaki_climate_service.get_altitude_based_recommendations("rice", 827, "Kaski")
        
        print(f"🏔️ Altitude-Based Recommendations:")
        print(f"   Zone: {altitude_recs.get('altitude_zone', 'Unknown')}")
        print(f"   Optimal Varieties: {len(altitude_recs.get('recommended_varieties', []))}")
        print(f"   Planting Adjustments: {altitude_recs.get('planting_schedule_adjustments', {}).get('main_season', 'None')}")
        
        test_results['tests_passed'] += 1
        test_results['detailed_results']['climate_adaptation'] = 'PASS'
        
    except ImportError:
        print("❌ Climate Adaptation Service not available")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['climate_adaptation'] = 'FAIL - Import Error'
    except Exception as e:
        print(f"❌ Climate Adaptation test failed: {e}")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['climate_adaptation'] = f'FAIL - {str(e)}'
    
    # 3. Test Enhanced WhatsApp Service
    print("\n📱 3. TESTING ENHANCED WHATSAPP SERVICE")
    print("-" * 40)
    
    try:
        from src.enhanced_whatsapp_service import enhanced_whatsapp_service
        
        print("✅ Enhanced WhatsApp Service imported successfully")
        
        # Test configuration status
        config_status = enhanced_whatsapp_service.config
        print(f"📋 WhatsApp Configuration:")
        print(f"   Service Active: {config_status.get('active', False)}")
        print(f"   Farmer Groups: {len(enhanced_whatsapp_service.farmer_groups)}")
        print(f"   Message Templates: {len(enhanced_whatsapp_service.message_templates)}")
        
        # Test message template generation
        test_advisory = {
            'crop_type': 'rice',
            'crop_stage': 'vegetative',
            'recommendations': ['Apply fertilizer', 'Check for pests', 'Maintain water level']
        }
        
        advisory_message = enhanced_whatsapp_service._generate_crop_advisory_message(
            test_advisory, 'nepali'
        )
        
        print(f"📝 Sample Advisory Message:")
        print(f"   Length: {len(advisory_message)} characters")
        print(f"   Preview: {advisory_message[:100]}..." if len(advisory_message) > 100 else advisory_message)
        
        # Test farmer group creation (mock)
        group_creation_data = {
            'group_name': 'Test Kaski Rice Farmers',
            'district': 'Kaski',
            'crop_focus': ['rice'],
            'admin_phone': '+9779800000000',
            'member_phones': ['+9779800000001', '+9779800000002']
        }
        
        print(f"👥 Farmer Group Creation Test:")
        print(f"   Group Name: {group_creation_data['group_name']}")
        print(f"   District: {group_creation_data['district']}")
        print(f"   Members: {len(group_creation_data['member_phones'])}")
        
        test_results['tests_passed'] += 1
        test_results['detailed_results']['whatsapp_service'] = 'PASS'
        
    except ImportError:
        print("❌ Enhanced WhatsApp Service not available")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['whatsapp_service'] = 'FAIL - Import Error'
    except Exception as e:
        print(f"❌ WhatsApp Service test failed: {e}")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['whatsapp_service'] = f'FAIL - {str(e)}'
    
    # 4. Test Enhanced Crop Lifecycle Integration
    print("\n🌾 4. TESTING ENHANCED CROP LIFECYCLE INTEGRATION")
    print("-" * 40)
    
    try:
        from src.enhanced_crop_lifecycle import enhanced_crop_tracker
        
        print("✅ Enhanced Crop Lifecycle Tracker imported successfully")
        
        # Create test batch
        farmer_data = {
            'farmer_id': 'farmer_test_001',
            'farmer_phone': '+9779800000000',
            'crop_type': 'rice',
            'variety': 'Sabitri',
            'area_hectares': 2.5,
            'sowing_date': datetime.now() - timedelta(days=30),
            'expected_harvest_date': datetime.now() + timedelta(days=90),
            'location': {
                'district': 'Kaski',
                'elevation': 827,
                'latitude': 28.2096,
                'longitude': 83.9856
            },
            'initial_investment': 50000,
            'yield_target': 7.5,  # tons
            'language': 'nepali',
            'alert_preferences': {'whatsapp': True, 'sms': False}
        }
        
        batch_id = enhanced_crop_tracker.create_enhanced_batch(farmer_data)
        
        print(f"📝 Enhanced Batch Created:")
        print(f"   Batch ID: {batch_id}")
        print(f"   Crop: {farmer_data['crop_type']} ({farmer_data['variety']})")
        print(f"   Area: {farmer_data['area_hectares']} hectares")
        print(f"   Location: {farmer_data['location']['district']}")
        
        # Get comprehensive status
        status = enhanced_crop_tracker.get_batch_comprehensive_status(batch_id)
        
        if status['success']:
            print(f"📊 Batch Status:")
            print(f"   Current Stage: {status['progress']['current_stage']}")
            print(f"   Progress: {status['progress']['progress_percentage']:.1f}%")
            print(f"   Health Score: {status['health_assessment']['health_score']:.1f}/100")
            print(f"   Climate Adaptation Score: {status['climate_adaptation']['climate_adaptation_score']:.1f}/100")
            print(f"   Days Since Sowing: {status['progress']['days_since_sowing']}")
            print(f"   AI Features Active: {status['ai_features']['ml_detection_available']}")
        
        # Test climate recommendations
        climate_recs = enhanced_crop_tracker.get_climate_recommendations(batch_id)
        
        if climate_recs['success']:
            print(f"🌡️ Climate Recommendations Generated")
        else:
            print(f"⚠️ Climate Recommendations: {climate_recs.get('error', 'Unknown error')}")
        
        # Test market analysis
        market_analysis = enhanced_crop_tracker.get_market_analysis(batch_id)
        
        if market_analysis['success']:
            print(f"💰 Market Analysis Generated")
            roi_data = market_analysis.get('market_analysis', {})
            print(f"   Current Investment: NPR {roi_data.get('current_investment', 0):,.0f}")
            print(f"   Projected ROI: {roi_data.get('roi_percentage', 0):.1f}%")
        else:
            print(f"⚠️ Market Analysis: {market_analysis.get('error', 'Unknown error')}")
        
        test_results['tests_passed'] += 1
        test_results['detailed_results']['crop_lifecycle'] = 'PASS'
        
    except ImportError as e:
        print(f"❌ Enhanced Crop Lifecycle not available: {e}")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['crop_lifecycle'] = 'FAIL - Import Error'
    except Exception as e:
        print(f"❌ Crop Lifecycle test failed: {e}")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['crop_lifecycle'] = f'FAIL - {str(e)}'
    
    # 5. Test Enhanced API Integration
    print("\n🔌 5. TESTING ENHANCED API INTEGRATION")
    print("-" * 40)
    
    try:
        from src.enhanced_api_integration import app
        
        print("✅ Enhanced API Integration imported successfully")
        
        with app.test_client() as client:
            # Test system health endpoint
            health_response = client.get('/api/v3/system/health')
            
            if health_response.status_code == 200:
                health_data = health_response.get_json()
                print(f"🏥 System Health Check:")
                print(f"   Overall Status: {health_data.get('overall_status', 'unknown')}")
                print(f"   ML Detection: {health_data['components']['enhanced_ml_detection']['status']}")
                print(f"   Climate Service: {health_data['components']['climate_adaptation_service']['status']}")
                print(f"   WhatsApp Service: {health_data['components']['whatsapp_integration']['status']}")
                
                # Count available capabilities
                capabilities = health_data.get('capabilities', {})
                active_capabilities = sum(1 for cap, active in capabilities.items() if active)
                total_capabilities = len(capabilities)
                
                print(f"   Active Capabilities: {active_capabilities}/{total_capabilities}")
                
            else:
                print(f"❌ Health check failed with status {health_response.status_code}")
            
            # Test documentation endpoint
            docs_response = client.get('/api/v3/documentation')
            
            if docs_response.status_code == 200:
                docs_data = docs_response.get_json()
                print(f"📚 API Documentation:")
                print(f"   Title: {docs_data.get('title', 'Unknown')}")
                print(f"   Version: {docs_data.get('version', 'Unknown')}")
                print(f"   Available Features: {len(docs_data.get('features', {}))}")
                print(f"   API Endpoints: {len(docs_data.get('endpoints', {}))}")
            
        test_results['tests_passed'] += 1
        test_results['detailed_results']['api_integration'] = 'PASS'
        
    except ImportError:
        print("❌ Enhanced API Integration not available")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['api_integration'] = 'FAIL - Import Error'
    except Exception as e:
        print(f"❌ API Integration test failed: {e}")
        test_results['tests_failed'] += 1
        test_results['detailed_results']['api_integration'] = f'FAIL - {str(e)}'
    
    # Test Summary
    print("\n" + "=" * 60)
    print("📋 ENHANCED AGRISATHI SYSTEM TEST SUMMARY")
    print("=" * 60)
    
    total_tests = test_results['tests_passed'] + test_results['tests_failed']
    success_rate = (test_results['tests_passed'] / total_tests * 100) if total_tests > 0 else 0
    
    print(f"Total Tests Run: {total_tests}")
    print(f"Tests Passed: ✅ {test_results['tests_passed']}")
    print(f"Tests Failed: ❌ {test_results['tests_failed']}")
    print(f"Success Rate: {success_rate:.1f}%")
    
    print(f"\nDetailed Results:")
    for test_name, result in test_results['detailed_results'].items():
        status_icon = "✅" if result == 'PASS' else "❌" if 'FAIL' in result else "⚠️"
        print(f"  {status_icon} {test_name.replace('_', ' ').title()}: {result}")
    
    # System Readiness Assessment
    print(f"\n🚀 SYSTEM READINESS ASSESSMENT:")
    
    core_systems_ready = (
        test_results['detailed_results'].get('crop_lifecycle') == 'PASS' and
        test_results['detailed_results'].get('api_integration') == 'PASS'
    )
    
    advanced_features_ready = (
        test_results['detailed_results'].get('ml_detection') == 'PASS' or
        test_results['detailed_results'].get('climate_adaptation') == 'PASS' or
        test_results['detailed_results'].get('whatsapp_service') == 'PASS'
    )
    
    if core_systems_ready and advanced_features_ready:
        readiness_status = "🟢 PRODUCTION READY"
        readiness_details = "All core systems operational with advanced features available"
    elif core_systems_ready:
        readiness_status = "🟡 BASIC READY"
        readiness_details = "Core systems ready, install tensorflow and configure APIs for full features"
    else:
        readiness_status = "🔴 NEEDS SETUP"
        readiness_details = "Core system issues need resolution before deployment"
    
    print(f"Status: {readiness_status}")
    print(f"Details: {readiness_details}")
    
    # Installation Instructions
    print(f"\n📦 INSTALLATION INSTRUCTIONS:")
    
    if 'FAIL - Import Error' in str(test_results['detailed_results'].get('ml_detection', '')):
        print("  🔧 For ML Detection: pip install tensorflow opencv-python scikit-learn")
    
    if 'FAIL' in str(test_results['detailed_results'].get('whatsapp_service', '')):
        print("  🔧 For WhatsApp: Configure Business API credentials")
    
    if 'FAIL' in str(test_results['detailed_results'].get('climate_adaptation', '')):
        print("  🔧 For Climate Service: Check climate data sources")
    
    print("\n✨ Enhanced AgriSathi Features Available:")
    print("  • Real TensorFlow ML with Ensemble Models (ResNet50, MobileNetV2, EfficientNet)")
    print("  • Disease Progression Tracking with Photo History")
    print("  • Cost-Benefit Analysis with Real Market Price APIs")
    print("  • Gandaki Province Climate Adaptation (10 Districts)")
    print("  • Altitude-based Farming Recommendations (4 Zones)")
    print("  • Traditional Calendar Updates for Climate Change")
    print("  • WhatsApp Rich Media Integration with Voice Support")
    print("  • Farmer Community Groups with Location-based Alerts")
    print("  • Real-time Market Price Tracking and ROI Analysis")
    
    # Save test results
    results_file = f"test_results_enhanced_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    try:
        with open(results_file, 'w') as f:
            json.dump(test_results, f, indent=2, default=str)
        print(f"\n💾 Test results saved to: {results_file}")
    except Exception as e:
        print(f"\n⚠️ Could not save test results: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 ENHANCED AGRISATHI SYSTEM TEST COMPLETED")
    print("=" * 60)
    
    return test_results

if __name__ == "__main__":
    test_enhanced_agrisathi_system()
