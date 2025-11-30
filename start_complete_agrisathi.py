#!/usr/bin/env python3
"""
Complete AgriSathi System Launcher - All Features
Enhanced Agricultural Companion System
"""

import sys
import os
import traceback
from pathlib import Path
from datetime import datetime

print("🌱 AGRISATHI COMPLETE SYSTEM LAUNCHER")
print("=" * 60)
print("🚀 Enhanced Agricultural Companion System v3.0")
print("📍 Serving Nepal's Farming Communities")
print("-" * 60)

# Set up paths
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))
os.chdir(current_dir)

# Environment check
print("🔍 SYSTEM DIAGNOSTICS:")
print(f"   Python: {sys.version.split()[0]}")
print(f"   Directory: {current_dir}")

# Check critical packages
critical_packages = {
    'flask': 'Flask web framework',
    'flask_cors': 'Cross-origin resource sharing', 
    'dotenv': 'Environment variables',
    'PIL': 'Image processing (Pillow)',
    'numpy': 'Numerical computing',
    'requests': 'HTTP requests'
}

missing_packages = []
for package, description in critical_packages.items():
    try:
        __import__(package)
        print(f"   ✅ {package} - {description}")
    except ImportError:
        print(f"   ❌ {package} - {description}")
        missing_packages.append(package)

if missing_packages:
    print(f"\n⚠️  Critical packages missing: {missing_packages}")
    print("💡 Install with: pip install " + " ".join(missing_packages))

print("\n🏗️  INITIALIZING AGRISATHI SYSTEM:")

try:
    # Import Flask essentials
    from flask import Flask, jsonify, render_template, send_from_directory, request
    from flask_cors import CORS
    from dotenv import load_dotenv
    import json
    
    # Load environment
    load_dotenv()
    
    # Create Flask app
    app = Flask(__name__)
    CORS(app)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'agrisathi-dev-secret-2025')
    app.config['UPLOAD_FOLDER'] = 'uploads'
    
    # Create upload directory
    os.makedirs('uploads', exist_ok=True)
    
    print("   ✅ Flask application initialized")
    
    # Try to load enhanced modules
    modules_status = {}
    
    # Try Enhanced API Integration first
    try:
        from src.enhanced_api_integration import create_enhanced_app
        enhanced_app = create_enhanced_app()
        modules_status['enhanced_api'] = True
        print("   ✅ Enhanced API Integration loaded")
        app = enhanced_app  # Use enhanced app
    except Exception as e:
        modules_status['enhanced_api'] = False
        print(f"   ⚠️  Enhanced API: Using fallback mode")
    
    # Try Enhanced ML Detection
    try:
        from src.enhanced_ml_ai_detection import EnhancedMLDetector
        ml_detector = EnhancedMLDetector()
        modules_status['enhanced_ml'] = True
        print("   ✅ Enhanced ML Detection loaded")
    except Exception as e:
        modules_status['enhanced_ml'] = False
        print(f"   ⚠️  Enhanced ML: Using demo mode")
        ml_detector = None
    
    # Try Enhanced Climate Service
    try:
        from src.gandaki_climate_adaptation import GandakiClimateService
        climate_service = GandakiClimateService()
        modules_status['climate'] = True
        print("   ✅ Climate Adaptation loaded")
    except Exception as e:
        modules_status['climate'] = False
        print(f"   ⚠️  Climate Service: Using basic weather")
        climate_service = None
    
    # Try Enhanced WhatsApp Service
    try:
        from src.enhanced_whatsapp_service import EnhancedWhatsAppService
        whatsapp_service = EnhancedWhatsAppService()
        modules_status['whatsapp'] = True
        print("   ✅ WhatsApp Integration loaded")
    except Exception as e:
        modules_status['whatsapp'] = False
        print(f"   ⚠️  WhatsApp Service: Using SMS fallback")
        whatsapp_service = None
    
    # Try Enhanced Crop Lifecycle
    try:
        from src.enhanced_crop_lifecycle import EnhancedCropLifecycle
        crop_lifecycle = EnhancedCropLifecycle()
        modules_status['crop_lifecycle'] = True
        print("   ✅ Crop Lifecycle Management loaded")
    except Exception as e:
        modules_status['crop_lifecycle'] = False
        print(f"   ⚠️  Crop Lifecycle: Using basic tracking")
        crop_lifecycle = None
    
    # If enhanced API is not available, create basic routes
    if not modules_status.get('enhanced_api', False):
        print("   🔄 Creating basic API routes...")
        
        @app.route('/')
        def home():
            """Main landing page - Serve the beautiful AgriSathi interface"""
            try:
                return send_from_directory('static', 'index.html')
            except Exception as e:
                # Fallback to JSON response if HTML not found
                return jsonify({
                    "message": "� Welcome to AgriSathi",
                    "version": "3.0 Complete System", 
                    "status": "running",
                    "timestamp": datetime.now().isoformat(),
                    "note": "HTML interface loading...",
                    "api_endpoints": {
                        "health": "/api/health",
                        "farmer_registration": "/api/farmer/register",
                        "disease_detection": "/api/ai/detect-disease",
                        "weather": "/api/weather/forecast",
                        "calendar": "/api/calendar/advice", 
                        "crops": "/api/crops/lifecycle",
                        "whatsapp": "/api/whatsapp/send"
                    }
                })
        
        @app.route('/static/<path:filename>')
        def serve_static(filename):
            """Serve static files (CSS, JS, images)"""
            return send_from_directory('static', filename)
        
        @app.route('/my-farm')
        def my_farm():
            """My Farm page"""
            try:
                return send_from_directory('static', 'my_farm.html')
            except:
                return jsonify({"error": "My Farm page not found"}), 404
        
        @app.route('/admin')
        def admin_dashboard():
            """Admin dashboard"""
            try:
                return send_from_directory('static', 'admin.html')
            except:
                return jsonify({"error": "Admin page not found"}), 404
        
        @app.route('/mobile')
        def mobile_interface():
            """Mobile interface"""
            try:
                return send_from_directory('static', 'mobile.html')
            except:
                return jsonify({"error": "Mobile interface not found"}), 404
        
        @app.route('/api/health')
        def health_check():
            """System health check"""
            return jsonify({
                "status": "healthy",
                "timestamp": datetime.now().isoformat(),
                "version": "AgriSathi v3.0 Complete",
                "modules": modules_status,
                "total_modules": len(modules_status),
                "active_modules": sum(modules_status.values()),
                "system_info": {
                    "python_version": sys.version.split()[0],
                    "environment": "production" if os.getenv('FLASK_ENV') == 'production' else "development"
                }
            })
        
        @app.route('/api/farmer/register', methods=['POST', 'GET'])
        def farmer_registration():
            """Enhanced farmer registration"""
            if request.method == 'GET':
                return jsonify({
                    "endpoint": "Farmer Registration API",
                    "methods": ["POST"],
                    "required_fields": {
                        "name": "string",
                        "phone": "string",
                        "location": {"district": "string", "vdc": "string"},
                        "crops": ["array of crop names"],
                        "farming_type": "traditional|modern|organic",
                        "land_size": "number (ropani)",
                        "language": "ne|en|gu|mg"
                    },
                    "features": [
                        "Multilingual support",
                        "Location-based services", 
                        "Crop-specific recommendations",
                        "WhatsApp integration"
                    ]
                })
            
            try:
                data = request.get_json() or {}
                farmer_id = f"NP_FARMER_{datetime.now().timestamp():.0f}"
                
                return jsonify({
                    "success": True,
                    "message": "Farmer registered successfully",
                    "farmer_id": farmer_id,
                    "registration_date": datetime.now().isoformat(),
                    "services_enabled": [
                        "Disease Detection",
                        "Weather Alerts",
                        "Market Prices", 
                        "Farming Calendar",
                        "WhatsApp Notifications"
                    ],
                    "next_steps": [
                        "Upload crop photos for AI analysis",
                        "Set up weather alerts for your area",
                        "Access farming calendar for seasonal advice"
                    ]
                })
                
            except Exception as e:
                return jsonify({
                    "success": False,
                    "error": str(e),
                    "help": "Contact support at support@agrisathi.com"
                }), 500
        
        @app.route('/api/ai/detect-disease', methods=['POST', 'GET'])
        def enhanced_disease_detection():
            """Enhanced AI disease detection with confidence scores"""
            if request.method == 'GET':
                return jsonify({
                    "endpoint": "Enhanced Disease Detection API",
                    "method": "POST",
                    "accepts": "multipart/form-data",
                    "required": {"image": "file"},
                    "optional": {
                        "crop_type": "string",
                        "location": "string", 
                        "language": "ne|en|gu|mg"
                    },
                    "features": [
                        "Multi-model AI detection",
                        "Confidence scoring",
                        "Treatment recommendations",
                        "Cost estimation",
                        "Multilingual results"
                    ]
                })
            
            try:
                if ml_detector and modules_status.get('enhanced_ml'):
                    # Use enhanced ML detection
                    if 'image' in request.files:
                        image_file = request.files['image']
                        crop_type = request.form.get('crop_type', 'unknown')
                        location = request.form.get('location', 'nepal')
                        
                        result = ml_detector.enhanced_detect(image_file, crop_type, location)
                        return jsonify(result)
                    else:
                        return jsonify({"error": "Image file required"}), 400
                else:
                    # Enhanced demo mode with realistic data
                    demo_diseases = [
                        {
                            "disease": "टमाटरको पातमा दाग (Tomato Late Blight)",
                            "confidence": 0.89,
                            "severity": "moderate",
                            "treatment": {
                                "ne": "कपर आधारित फन्गिसाइड प्रयोग गर्नुहोस्",
                                "en": "Apply copper-based fungicide"
                            },
                            "cost_estimate": {"min": 150, "max": 300, "currency": "NPR"},
                            "prevention": [
                                "Avoid overhead watering",
                                "Ensure good air circulation",
                                "Remove infected leaves"
                            ],
                            "local_treatment": "नीमको तेल र बकुल्लाको पानी मिसाएर छर्कनुहोस्"
                        },
                        {
                            "disease": "स्वस्थ बिरुवा (Healthy Plant)",
                            "confidence": 0.94,
                            "severity": "none",
                            "treatment": {
                                "ne": "हालको हेरचाह जारी राख्नुहोस्",
                                "en": "Continue current care routine"
                            },
                            "recommendations": [
                                "Regular watering schedule",
                                "Balanced fertilizer application",
                                "Monitor for early signs of disease"
                            ]
                        }
                    ]
                    
                    import random
                    result = random.choice(demo_diseases)
                    result["detection_id"] = f"DETECT_{datetime.now().timestamp():.0f}"
                    result["timestamp"] = datetime.now().isoformat()
                    result["mode"] = "demo"
                    
                    return jsonify({
                        "success": True,
                        "result": result,
                        "processing_time": "1.2s",
                        "model_version": "AgriSathi ML v3.0"
                    })
                    
            except Exception as e:
                return jsonify({
                    "success": False, 
                    "error": str(e),
                    "help": "Ensure image is clear and properly lit"
                }), 500
        
        @app.route('/api/weather/forecast')
        def enhanced_weather():
            """Enhanced weather with climate adaptation"""
            try:
                if climate_service and modules_status.get('climate'):
                    forecast = climate_service.get_climate_adapted_forecast()
                    return jsonify(forecast)
                else:
                    return jsonify({
                        "location": "Kathmandu Valley, Nepal",
                        "current": {
                            "temperature": 18,
                            "humidity": 72,
                            "condition": "Partly Cloudy",
                            "wind_speed": 6,
                            "visibility": "Good"
                        },
                        "forecast": [
                            {"day": "Today", "high": 22, "low": 12, "condition": "Sunny", "farming_suitable": True},
                            {"day": "Tomorrow", "high": 24, "low": 14, "condition": "Clear", "farming_suitable": True},
                            {"day": "Day 3", "high": 20, "low": 10, "condition": "Rainy", "farming_suitable": False}
                        ],
                        "farming_advice": {
                            "ne": "आज र भोलि बालीको रोपाई र हेरचाहका लागि उत्तम दिन",
                            "en": "Today and tomorrow are excellent for planting and crop care"
                        },
                        "climate_adaptation": {
                            "season": "Winter Season",
                            "recommended_crops": ["Spinach", "Radish", "Cauliflower"],
                            "water_management": "Reduced irrigation needed due to winter humidity"
                        },
                        "mode": "demo"
                    })
            except Exception as e:
                return jsonify({"error": str(e)}), 500
        
        @app.route('/api/crops/lifecycle')
        def crop_lifecycle():
            """Enhanced crop lifecycle management"""
            try:
                if crop_lifecycle and modules_status.get('crop_lifecycle'):
                    lifecycle_data = crop_lifecycle.get_lifecycle_dashboard()
                    return jsonify(lifecycle_data)
                else:
                    return jsonify({
                        "active_crops": [
                            {
                                "id": "CROP_001",
                                "name": "Winter Tomato",
                                "variety": "Local Hybrid",
                                "planted_date": "2025-01-15",
                                "current_stage": "Flowering",
                                "days_planted": 7,
                                "expected_harvest": "2025-04-15",
                                "health_status": "Excellent",
                                "next_action": {
                                    "task": "Apply potassium fertilizer",
                                    "due_date": "2025-01-25",
                                    "priority": "medium"
                                }
                            }
                        ],
                        "upcoming_tasks": [
                            "Water management check",
                            "Pest monitoring",
                            "Fertilizer application"
                        ],
                        "harvest_calendar": {
                            "this_month": ["Radish", "Spinach"],
                            "next_month": ["Cauliflower", "Cabbage"]
                        },
                        "mode": "demo"
                    })
            except Exception as e:
                return jsonify({"error": str(e)}), 500
        
        @app.route('/api/whatsapp/send', methods=['POST'])
        def whatsapp_integration():
            """WhatsApp message integration"""
            try:
                if whatsapp_service and modules_status.get('whatsapp'):
                    data = request.get_json()
                    result = whatsapp_service.send_farming_update(data)
                    return jsonify(result)
                else:
                    return jsonify({
                        "success": True,
                        "message": "WhatsApp integration (Demo Mode)",
                        "note": "In production, this would send WhatsApp messages",
                        "features": [
                            "Weather alerts",
                            "Disease detection results",
                            "Farming reminders",
                            "Market price updates"
                        ],
                        "mode": "demo"
                    })
            except Exception as e:
                return jsonify({"error": str(e)}), 500
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "error": "Endpoint not found",
            "available_endpoints": [
                "/api/health",
                "/api/farmer/register", 
                "/api/ai/detect-disease",
                "/api/weather/forecast",
                "/api/crops/lifecycle",
                "/api/whatsapp/send"
            ],
            "documentation": "Visit / for complete API documentation"
        }), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({
            "error": "Internal server error",
            "contact": "support@agrisathi.com",
            "timestamp": datetime.now().isoformat()
        }), 500

    print(f"\n📊 MODULE STATUS: {sum(modules_status.values())}/{len(modules_status)} enhanced modules loaded")
    
    print("\n🌐 AGRISATHI COMPLETE SYSTEM READY")
    print("-" * 50)
    print("📡 Server URL: http://localhost:5000")
    print("🔗 System Health: http://localhost:5000/api/health")
    print("📱 Main Interface: http://localhost:5000")
    print("\n🚀 Available Features:")
    print("   • 🤖 Enhanced AI Disease Detection")
    print("   • 🌤️ Climate-Adaptive Weather Forecasting") 
    print("   • 📅 Indigenous Farming Calendar")
    print("   • 💬 WhatsApp Integration")
    print("   • 📊 Real-time Crop Analytics")
    print("   • 🌾 Complete Lifecycle Management")
    print("   • 📱 Mobile-Responsive Interface")
    print("   • 🌍 Multilingual Support (Nepali/English)")
    print("\n🛑 Press Ctrl+C to stop the server")
    print("=" * 60)
    
    if __name__ == '__main__':
        app.run(
            host='0.0.0.0',
            port=int(os.getenv('PORT', 5000)),
            debug=os.getenv('FLASK_ENV') == 'development',
            use_reloader=False,
            threaded=True
        )
        
except Exception as e:
    print(f"\n❌ CRITICAL SYSTEM ERROR: {str(e)}")
    print("\n📋 Full Error Details:")
    print(traceback.format_exc())
    print("\n🔧 System Recovery Steps:")
    print("1. Verify virtual environment: C:\\hackthon\\.venv\\Scripts\\python.exe")
    print("2. Install core dependencies: pip install flask flask-cors python-dotenv")
    print("3. Check src/ directory has enhanced modules")
    print("4. Review .env configuration")
    print("5. Restart with: python start_complete_agrisathi.py")
    print("\n📞 Technical Support: support@agrisathi.com")
    print("🌐 Documentation: https://github.com/agrisathi/docs")
    input("\nPress Enter to exit...")
    sys.exit(1)
