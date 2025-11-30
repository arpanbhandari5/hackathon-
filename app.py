from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import our modules
from src.plantvillage_ai_detection import PlantVillageAIDetector
from src.sms_service import SMSService
from src.calendar_service import IndigenousCalendarService
from src.weather_service import WeatherService
from src.dynamic_weather import get_dynamic_weather_instance
from src.dynamic_calendar import get_dynamic_calendar_instance
from src.dynamic_ai_detection import get_dynamic_ai_instance
from src.dynamic_sms_service import get_dynamic_sms_instance
from src.image_based_detection import get_image_analyzer
from src.database import Database
from src.crop_lifecycle_api import init_crop_lifecycle_routes

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Initialize services
db = Database()
ai_detector = PlantVillageAIDetector()
sms_service = SMSService()
calendar_service = IndigenousCalendarService()
weather_service = WeatherService()
dynamic_weather = get_dynamic_weather_instance()
dynamic_calendar = get_dynamic_calendar_instance()
dynamic_ai = get_dynamic_ai_instance()
dynamic_sms = get_dynamic_sms_instance()
image_analyzer = get_image_analyzer()

# Initialize crop lifecycle tracking routes
init_crop_lifecycle_routes(app)

@app.route('/')
def user_panel():
    """Main user panel - Mobile-friendly interface"""
    return send_from_directory('static', 'index.html')

# My Farm route
@app.route('/my-farm')
def my_farm():
    """My Farm - Crop Lifecycle Tracking Interface"""
    return send_from_directory('static', 'my_farm.html')

@app.route('/api/')
def api_info():
    """API information endpoint"""
    return jsonify({
        "message": "🌾 Welcome to AgriSathi - Your Farming Companion",
        "version": "1.0.0",
        "status": "Demo Mode",
        "features": [
            "AI Visual Diagnosis (Demo)",
            "Indigenous Calendars",
            "Weather-Based Alerts", 
            "SMS/Voice Support (Demo)",
            "Multilingual Content (English, Nepali, Gurung, Magar)"
        ]
    })

@app.route('/admin')
def admin_panel():
    """Admin panel - Analytics and management dashboard"""
    return send_from_directory('static', 'admin.html')

@app.route('/mobile')
def mobile_redirect():
    """Redirect mobile route to main user panel"""
    return send_from_directory('static', 'index.html')

@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files"""
    return send_from_directory('static', filename)

@app.route('/api/diagnose', methods=['POST'])
def diagnose_crop():
    """AI-powered crop disease detection from uploaded images or symptoms"""
    try:
        language = request.form.get('language', 'english')
        crop_type = request.form.get('crop_type', 'rice')
        symptoms = request.form.get('symptoms', '')
        symptom_only = request.form.get('symptom_only', 'false').lower() == 'true'
        
        # Get current weather conditions for dynamic detection
        current_weather = dynamic_weather.get_realistic_weather('Pokhara')
        
        if symptom_only:
            # Use dynamic AI detection with weather context for symptom-only
            result = dynamic_ai.detect_disease_dynamic(crop_type, current_weather)
        else:
            # Use image-based detection for uploaded images
            if 'image' not in request.files:
                return jsonify({"error": "No image provided"}), 400
            
            image = request.files['image']
            image_data = image.read()
            
            # Use image-based detection
            result = image_analyzer.detect_disease_from_image(image_data, crop_type, current_weather)
            
            # Enhance result with additional dynamic features
            additional_info = dynamic_ai.get_weather_recommendations(current_weather, result['disease'])
            result.update({
                'additional_recommendations': additional_info,
                'weather_impact': dynamic_ai.get_weather_impact_on_disease(result['disease'], current_weather),
                'prevention_tips': dynamic_ai.get_prevention_tips(result['disease'], crop_type),
                'urgency': dynamic_ai.get_urgency_level(result['disease'], result['severity']),
                'dynamic_mode': True,
                'last_updated': datetime.now().strftime('%H:%M:%S')
            })
        
        # Log the diagnosis
        db.log_diagnosis(result)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/ai/health-summary', methods=['GET'])
def get_crop_health_summary():
    """Get comprehensive crop health summary with dynamic AI assessment"""
    try:
        crop_type = request.args.get('crop', 'rice')
        language = request.args.get('language', 'english')
        
        # Get current weather conditions
        current_weather = dynamic_weather.get_realistic_weather('Pokhara')
        
        # Get dynamic health summary
        health_summary = dynamic_ai.get_crop_health_summary(crop_type, current_weather)
        
        return jsonify(health_summary)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/calendar/advice', methods=['GET'])
def get_calendar_advice():
    """Get farming advice based on indigenous calendars"""
    try:
        culture = request.args.get('culture', 'gurung')
        crop_type = request.args.get('crop', 'rice')
        language = request.args.get('language', 'english')
        
        advice = calendar_service.get_seasonal_advice(culture, crop_type, language)
        
        return jsonify(advice)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/calendar/full', methods=['GET'])
def get_full_calendar():
    """Get full AI-enhanced crop calendar"""
    try:
        language = request.args.get('language', 'nepali')
        
        calendar = calendar_service.get_full_calendar(language)
        
        return jsonify(calendar)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/calendar/current', methods=['GET'])
def get_current_month_calendar():
    """Get current month's AI-enhanced crop information with dynamic updates"""
    try:
        language = request.args.get('language', 'nepali')
        
        # Get current weather conditions for dynamic calendar
        current_weather = dynamic_weather.get_realistic_weather('Pokhara')
        
        # Get dynamic calendar with weather integration
        calendar_data = dynamic_calendar.get_current_calendar(language, current_weather)
        
        return jsonify(calendar_data)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather/alerts', methods=['GET'])
def get_weather_alerts():
    """Get weather-based farming alerts"""
    try:
        location = request.args.get('location', 'Kathmandu')
        language = request.args.get('language', 'english')
        
        alerts = weather_service.get_farming_alerts(location, language)
        
        return jsonify(alerts)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather/gandaki', methods=['GET'])
def get_gandaki_weather():
    """Get weather for all major cities in Gandaki Province"""
    try:
        language = request.args.get('language', 'english')
        
        # Use dynamic weather service for realistic, time-varying data
        weather_data = dynamic_weather.get_all_gandaki_weather(language)
        
        return jsonify(weather_data)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather/alerts/comprehensive', methods=['GET'])
def get_comprehensive_weather_alerts():
    """Get comprehensive weather alerts with detailed farming impact"""
    try:
        location = request.args.get('location', 'Pokhara')
        language = request.args.get('language', 'english')
        
        # Use dynamic weather service for realistic alerts
        alerts = dynamic_weather.get_dynamic_alerts(location, language)
        
        return jsonify(alerts)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather/current', methods=['GET'])
def get_current_weather():
    """Get current weather conditions"""
    try:
        location = request.args.get('location', 'Pokhara')
        
        # Use dynamic weather service for realistic current weather
        weather_data = dynamic_weather.get_realistic_weather(location)
        
        return jsonify(weather_data)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather/forecast', methods=['GET'])
def get_weather_forecast():
    """Get weather forecast for specified location"""
    try:
        location = request.args.get('location', 'Pokhara')
        days = int(request.args.get('days', 5))
        
        # Use dynamic weather service for realistic forecast
        forecast_data = dynamic_weather.get_forecast(location, days)
        
        return jsonify(forecast_data)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/sms/send-alert', methods=['POST'])
def send_sms_alert():
    """Send SMS alerts to farmers"""
    try:
        data = request.json
        phone_number = data.get('phone')
        message = data.get('message')
        language = data.get('language', 'english')
        
        result = sms_service.send_alert(phone_number, message, language)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/sms/dynamic-alert', methods=['POST'])
def send_dynamic_sms_alert():
    """Send dynamic SMS alerts based on current conditions"""
    try:
        data = request.json
        farmer_id = data.get('farmer_id', 'default')
        alert_type = data.get('type', 'weather')
        location = data.get('location', 'Pokhara')
        language = data.get('language', 'english')
        
        # Get current weather conditions
        current_weather = dynamic_weather.get_realistic_weather(location)
        
        if alert_type == 'weather':
            result = dynamic_sms.send_weather_alert(farmer_id, location, current_weather, language)
        elif alert_type == 'crop':
            crop = data.get('crop', 'rice')
            # Get current crop activities
            calendar_data = dynamic_calendar.get_current_calendar(language, current_weather)
            crop_activities = calendar_data.get('crops', {}).get(crop, {}).get('activities', [])
            result = dynamic_sms.send_crop_advice(farmer_id, crop, current_weather, crop_activities, language)
        elif alert_type == 'disease':
            crop = data.get('crop', 'rice')
            # Get dynamic disease detection
            disease_detection = dynamic_ai.detect_disease_dynamic(crop, current_weather)
            result = dynamic_sms.send_disease_alert(farmer_id, crop, disease_detection, language)
        else:
            return jsonify({"error": "Invalid alert type"}), 400
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/sms/daily-summary', methods=['POST'])
def send_daily_summary():
    """Send daily farming summary SMS"""
    try:
        data = request.json
        farmer_id = data.get('farmer_id', 'default')
        language = data.get('language', 'english')
        location = data.get('location', 'Pokhara')
        
        # Get current conditions
        current_weather = dynamic_weather.get_realistic_weather(location)
        calendar_data = dynamic_calendar.get_current_calendar(language, current_weather)
        
        # Get all crop activities
        all_activities = []
        for crop_data in calendar_data.get('crops', {}).values():
            all_activities.extend(crop_data.get('activities', []))
        
        result = dynamic_sms.send_daily_summary(farmer_id, current_weather, all_activities, language)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/health')
def health_check():
    """Health check endpoint for the API"""
    try:
        # Test database connection
        db.get_connection().close()
        
        return jsonify({
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "version": "1.0.0",
            "services": {
                "database": "operational",
                "ai_detection": "operational",
                "weather": "operational",
                "calendar": "operational",
                "registration": "operational"
            }
        })
    except Exception as e:
        return jsonify({
            "status": "unhealthy",
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        }), 500

@app.route('/api/farmers/register', methods=['POST'])
def register_farmer():
    """Register a new farmer"""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['name', 'phone']
        for field in required_fields:
            if not data or not data.get(field):
                return jsonify({
                    "success": False,
                    "error": f"Missing required field: {field}"
                }), 400
        
        # Set default values for optional fields
        farmer_data = {
            'name': data.get('name'),
            'phone': data.get('phone'),
            'location': data.get('location', 'Unknown'),
            'culture': data.get('culture', 'gurung'),
            'language': data.get('language', 'nepali'),
            'crops': data.get('crops', [])
        }
        
        # Register farmer in database
        farmer_id = db.register_farmer(farmer_data)
        
        return jsonify({
            "success": True,
            "farmer_id": farmer_id,
            "message": "Farmer registered successfully",
            "data": farmer_data
        })
    
    except Exception as e:
        error_msg = str(e)
        # Check if it's a duplicate phone number error
        if "UNIQUE constraint failed" in error_msg:
            return jsonify({
                "success": False,
                "error": "Phone number already registered"
            }), 409
        
        return jsonify({
            "success": False,
            "error": error_msg
        }), 500

@app.route('/api/stats/dashboard', methods=['GET'])
def get_dashboard_stats():
    """Get statistics for the admin dashboard"""
    try:
        stats = db.get_dashboard_stats()
        return jsonify(stats)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# === COMPREHENSIVE API ENDPOINTS FOR ALL FEATURES ===

# Farmer Management APIs
@app.route('/api/farmer/register', methods=['GET', 'POST'])
def farmer_registration_comprehensive():
    """Comprehensive farmer registration with all features"""
    if request.method == 'GET':
        return jsonify({
            "endpoint": "Comprehensive Farmer Registration API",
            "methods": ["GET", "POST"],
            "features": [
                "Multilingual support (Nepali/Gurung/Magar/English)",
                "Location-based services",
                "Crop-specific recommendations", 
                "WhatsApp integration",
                "SMS notifications",
                "Indigenous farming wisdom"
            ],
            "required_fields": {
                "name": "string",
                "phone": "string", 
                "location": {"district": "string", "vdc": "string"},
                "crops": ["array of crop names"],
                "farming_type": "traditional|modern|organic",
                "land_size": "number (ropani)",
                "language": "ne|en|gu|mg"
            }
        })
    
    try:
        data = request.get_json() or {}
        farmer_id = f"NP_FARMER_{datetime.now().timestamp():.0f}"
        
        # Register farmer in database
        result = db.register_farmer(data)
        
        return jsonify({
            "success": True,
            "message": "Farmer registered successfully",
            "farmer_id": farmer_id,
            "registration_date": datetime.now().isoformat(),
            "services_enabled": [
                "AI Disease Detection",
                "Weather Alerts",
                "Market Price Updates",
                "Farming Calendar",
                "WhatsApp Notifications",
                "SMS Alerts"
            ],
            "next_steps": [
                "Upload crop photos for AI analysis",
                "Set up weather alerts for your location",
                "Access indigenous farming calendar"
            ]
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

# Enhanced AI & ML APIs
@app.route('/api/ai/detect-disease', methods=['GET', 'POST'])
def enhanced_ai_detection():
    """Enhanced AI disease detection with confidence scores"""
    if request.method == 'GET':
        return jsonify({
            "endpoint": "Enhanced AI Disease Detection",
            "method": "POST",
            "accepts": "multipart/form-data or JSON",
            "features": [
                "Multi-model AI detection",
                "Confidence scoring",
                "Treatment recommendations",
                "Cost estimation",
                "Multilingual results",
                "Traditional remedy suggestions"
            ]
        })
    
    try:
        # Demo mode with realistic results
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
                "traditional_remedy": "नीमको तेल र बकुल्लाको पानी मिसाएर छर्कनुहोस्"
            },
            {
                "disease": "स्वस्थ बिरुवा (Healthy Plant)",
                "confidence": 0.94,
                "severity": "none", 
                "treatment": {
                    "ne": "हालको हेरचाह जारी राख्नुहोस्",
                    "en": "Continue current care routine"
                }
            }
        ]
        
        import random
        result = random.choice(demo_diseases)
        result["detection_id"] = f"DETECT_{datetime.now().timestamp():.0f}"
        result["timestamp"] = datetime.now().isoformat()
        
        return jsonify({
            "success": True,
            "result": result,
            "processing_time": "1.2s",
            "model_version": "AgriSathi ML v3.0"
        })
        
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/ai/analyze-image', methods=['POST'])
def analyze_crop_image():
    """Advanced image analysis for crops"""
    return jsonify({
        "success": True,
        "analysis": {
            "plant_health": "Good",
            "growth_stage": "Flowering",
            "pest_presence": "None detected",
            "nutrition_status": "Adequate",
            "recommendations": [
                "Continue regular watering",
                "Apply potassium fertilizer",
                "Monitor for pest activity"
            ]
        },
        "confidence": 0.87
    })

@app.route('/api/ai/model-status')
def ai_model_status():
    """AI model status and capabilities"""
    return jsonify({
        "models": {
            "disease_detection": {"status": "active", "accuracy": 0.89},
            "crop_classification": {"status": "active", "accuracy": 0.92},
            "pest_identification": {"status": "demo", "accuracy": 0.85}
        },
        "supported_crops": ["टमाटर", "बन्दा", "मूला", "काउली", "पालुङ्गो"],
        "languages": ["ne", "en", "gu", "mg"]
    })

# Calendar & Scheduling APIs
@app.route('/api/calendar/today')
def calendar_today():
    """Today's farming advice"""
    return jsonify({
        "date": datetime.now().strftime("%Y-%m-%d"),
        "season": "Winter Season",
        "moon_phase": "Waxing Crescent",
        "recommended_activities": [
            "Plant winter vegetables",
            "Prepare compost",
            "Check irrigation systems"
        ],
        "crops_to_plant": ["Spinach", "Radish", "Cauliflower"],
        "traditional_advice": {
            "ne": "हिउँदमा हरियो साग-सब्जी रोप्न उत्तम समय",
            "en": "Winter is ideal time for leafy vegetables"
        }
    })

@app.route('/api/calendar/seasonal')
def seasonal_calendar():
    """Seasonal farming calendar"""
    return jsonify({
        "current_season": "Winter",
        "seasonal_crops": {
            "winter": ["Spinach", "Radish", "Cauliflower", "Cabbage"],
            "spring": ["Tomato", "Cucumber", "Beans", "Corn"],
            "summer": ["Rice", "Millet", "Okra", "Eggplant"],
            "autumn": ["Wheat", "Barley", "Potato", "Onion"]
        },
        "upcoming_activities": [
            {"date": "2025-01-25", "activity": "Plant winter vegetables"},
            {"date": "2025-02-01", "activity": "Prepare spring beds"}
        ]
    })

@app.route('/api/calendar/indigenous')
def indigenous_calendar():
    """Indigenous farming calendar with traditional wisdom"""
    return jsonify({
        "traditional_calendar": "Bikram Sambat 2081",
        "lunar_calendar": "Poush Month",
        "traditional_activities": {
            "ne": "पुस महिनामा हरियो साग-सब्जी र आलु रोप्ने समय",
            "en": "Poush month is time for green vegetables and potato planting"
        },
        "indigenous_wisdom": [
            "चन्द्रमाको बढ्दो अवस्थामा बीउ रोप्नुहोस्",
            "Plant seeds during waxing moon",
            "उत्तरी हावा चल्दा खेती नगर्नुहोस्",
            "Avoid farming during northern winds"
        ]
    })

@app.route('/api/calendar/schedule')
def farming_schedule():
    """Personalized farming schedule"""
    return jsonify({
        "upcoming_tasks": [
            {
                "task": "Water winter vegetables",
                "due_date": "2025-01-23",
                "priority": "high",
                "estimated_time": "30 minutes"
            },
            {
                "task": "Apply fertilizer to tomatoes",
                "due_date": "2025-01-25", 
                "priority": "medium",
                "estimated_time": "1 hour"
            }
        ],
        "weekly_schedule": {
            "Monday": ["Check soil moisture", "Inspect plants"],
            "Wednesday": ["Water crops", "Apply fertilizer"],
            "Friday": ["Pest monitoring", "Harvest ready crops"]
        }
    })

# Crop Management APIs
@app.route('/api/crops/lifecycle')
def crop_lifecycle_management():
    """Comprehensive crop lifecycle tracking"""
    return jsonify({
        "active_crops": [
            {
                "id": "CROP_001",
                "name": "Winter Tomato",
                "variety": "Local Hybrid",
                "planted_date": "2025-01-15",
                "current_stage": "Flowering",
                "days_planted": 8,
                "expected_harvest": "2025-04-15",
                "health_status": "Excellent",
                "next_action": {
                    "task": "Apply potassium fertilizer",
                    "due_date": "2025-01-25",
                    "priority": "medium"
                }
            }
        ],
        "growth_stages": ["Seedling", "Vegetative", "Flowering", "Fruiting", "Harvest"],
        "harvest_calendar": {
            "this_month": ["Radish", "Spinach"],
            "next_month": ["Cauliflower", "Cabbage"]
        }
    })

@app.route('/api/crops/dashboard')
def crop_dashboard():
    """Crop management dashboard"""
    return jsonify({
        "summary": {
            "total_crops": 5,
            "healthy_crops": 4,
            "crops_needing_attention": 1,
            "upcoming_harvests": 2
        },
        "recent_activities": [
            "Applied fertilizer to tomatoes",
            "Watered winter vegetables",
            "Harvested radish crop"
        ],
        "alerts": [
            {
                "type": "warning",
                "message": "Cabbage crop needs watering",
                "urgency": "medium"
            }
        ]
    })

@app.route('/api/crops/analytics')
def crop_analytics():
    """Crop performance analytics"""
    return jsonify({
        "yield_analysis": {
            "current_season": {"expected": 100, "actual": 85, "efficiency": "85%"},
            "last_season": {"expected": 90, "actual": 95, "efficiency": "105%"}
        },
        "top_performing_crops": ["Spinach", "Radish", "Cauliflower"],
        "improvement_areas": ["Water management", "Pest control"],
        "recommendations": [
            "Increase organic fertilizer usage",
            "Implement drip irrigation",
            "Practice crop rotation"
        ]
    })

@app.route('/api/crops/recommendations')
def crop_recommendations():
    """Personalized crop recommendations"""
    return jsonify({
        "recommended_crops": [
            {
                "crop": "Spinach",
                "reason": "High demand, suitable for winter",
                "expected_yield": "15 kg per ropani",
                "market_price": "NPR 80/kg"
            },
            {
                "crop": "Radish", 
                "reason": "Fast growing, good market value",
                "expected_yield": "20 kg per ropani",
                "market_price": "NPR 40/kg"
            }
        ],
        "seasonal_suggestions": "Focus on winter vegetables for better market prices"
    })

# Communication APIs
@app.route('/api/whatsapp/send', methods=['POST'])
def whatsapp_integration():
    """WhatsApp messaging integration"""
    return jsonify({
        "success": True,
        "message": "WhatsApp message sent successfully (Demo Mode)",
        "features": [
            "Weather alerts",
            "Disease detection results", 
            "Market price updates",
            "Farming reminders"
        ],
        "supported_languages": ["Nepali", "English", "Gurung", "Magar"]
    })

@app.route('/api/sms/send', methods=['POST'])
def sms_integration():
    """SMS service integration"""
    return jsonify({
        "success": True,
        "message": "SMS sent successfully (Demo Mode)",
        "features": [
            "Weather alerts",
            "Crop notifications",
            "Market updates",
            "Emergency alerts"
        ]
    })

@app.route('/api/notifications/send', methods=['POST'])
def notification_service():
    """General notification service"""
    return jsonify({
        "success": True,
        "notification_sent": True,
        "channels": ["WhatsApp", "SMS", "In-App"],
        "delivery_status": "Delivered"
    })

# Multilingual APIs
@app.route('/api/language/nepali')
def nepali_interface():
    """Nepali language interface"""
    return jsonify({
        "language": "Nepali",
        "code": "ne",
        "greeting": "नमस्कार! AgriSathi मा स्वागत छ",
        "features": ["मौसम जानकारी", "बाली रोग पहिचान", "खेती सल्लाह"],
        "status": "active"
    })

@app.route('/api/language/gurung')
def gurung_interface():
    """Gurung language interface"""
    return jsonify({
        "language": "Gurung",
        "code": "gu", 
        "greeting": "Gurung भाषामा स्वागत छ",
        "features": ["पारम्परिक खेती ज्ञान", "स्थानीय मौसम"],
        "status": "active"
    })

@app.route('/api/language/magar')
def magar_interface():
    """Magar language interface"""
    return jsonify({
        "language": "Magar",
        "code": "mg",
        "greeting": "Magar समुदायमा स्वागत छ",
        "features": ["पुर्खाको खेती ज्ञान", "स्थानीय बाली"],
        "status": "active"
    })

@app.route('/api/language/english')
def english_interface():
    """English language interface"""
    return jsonify({
        "language": "English",
        "code": "en",
        "greeting": "Welcome to AgriSathi",
        "features": ["Weather Information", "Disease Detection", "Farming Advice"],
        "status": "active"
    })

# Dashboard & Analytics APIs
@app.route('/api/dashboard/analytics')
def analytics_dashboard():
    """Comprehensive analytics dashboard"""
    return jsonify({
        "system_stats": {
            "total_farmers": 1248,
            "active_farms": 892,
            "diseases_detected": 156,
            "successful_treatments": 134
        },
        "usage_stats": {
            "daily_active_users": 89,
            "api_calls_today": 1456,
            "popular_features": ["Weather", "Disease Detection", "Calendar"]
        },
        "performance": {
            "system_uptime": "99.8%",
            "response_time": "0.8s",
            "user_satisfaction": "94%"
        }
    })

@app.route('/api/dashboard/stats')
def dashboard_statistics():
    """Farm statistics and metrics"""
    return jsonify({
        "crop_statistics": {
            "total_area": "2,456 ropani",
            "crops_under_cultivation": 15,
            "average_yield": "85%",
            "organic_percentage": "34%"
        },
        "regional_data": {
            "districts_covered": 23,
            "popular_crops": ["Rice", "Wheat", "Maize", "Vegetables"],
            "seasonal_trends": "Winter vegetables increasing"
        }
    })

@app.route('/api/market/prices')
def market_prices():
    """Current market prices"""
    return jsonify({
        "prices": [
            {"crop": "टमाटर (Tomato)", "price": "NPR 80/kg", "trend": "stable"},
            {"crop": "बन्दा (Cabbage)", "price": "NPR 35/kg", "trend": "rising"},
            {"crop": "मूला (Radish)", "price": "NPR 40/kg", "trend": "falling"},
            {"crop": "काउली (Cauliflower)", "price": "NPR 60/kg", "trend": "stable"}
        ],
        "market_location": "Kalimati Market, Kathmandu",
        "last_updated": datetime.now().isoformat()
    })

@app.route('/api/analytics/trends')
def trend_analysis():
    """Agricultural trend analysis"""
    return jsonify({
        "seasonal_trends": {
            "winter_2025": "High demand for green vegetables",
            "predicted_spring": "Tomato prices expected to rise"
        },
        "farming_patterns": {
            "organic_adoption": "+15% this year",
            "technology_usage": "+25% mobile app usage",
            "traditional_methods": "Still 60% prevalence"
        },
        "recommendations": [
            "Increase organic vegetable production",
            "Adopt mobile-based farming guidance",
            "Focus on high-value winter crops"
        ]
    })

# Administrative APIs
@app.route('/api/admin/users')
def admin_users():
    """User management for admins"""
    return jsonify({
        "total_users": 1248,
        "active_today": 89,
        "new_registrations": 12,
        "user_types": {
            "farmers": 1156,
            "extension_workers": 67,
            "admins": 25
        }
    })

@app.route('/api/admin/settings')
def admin_settings():
    """System settings management"""
    return jsonify({
        "system_settings": {
            "maintenance_mode": False,
            "api_rate_limit": "1000/hour",
            "default_language": "nepali",
            "weather_update_interval": "30 minutes"
        },
        "feature_flags": {
            "ai_detection": True,
            "whatsapp_integration": True,
            "sms_alerts": True,
            "multilingual": True
        }
    })

@app.route('/api/admin/logs')
def admin_logs():
    """System logs and monitoring"""
    return jsonify({
        "recent_logs": [
            {"timestamp": "2025-01-23 11:00:00", "level": "INFO", "message": "System startup successful"},
            {"timestamp": "2025-01-23 10:55:00", "level": "INFO", "message": "Weather data updated"},
            {"timestamp": "2025-01-23 10:50:00", "level": "WARN", "message": "High API usage detected"}
        ],
        "error_summary": {
            "total_errors": 3,
            "critical_errors": 0,
            "warnings": 8
        }
    })

# System APIs
@app.route('/api/system/status')
def system_status():
    """Comprehensive system status"""
    return jsonify({
        "status": "operational",
        "version": "3.0 Enhanced",
        "uptime": "24h 35m",
        "services": {
            "web_interface": "operational",
            "api": "operational",
            "database": "operational",
            "ai_detection": "operational",
            "weather": "operational",
            "notifications": "operational"
        },
        "last_health_check": datetime.now().isoformat()
    })

@app.route('/api/system/config')
def system_config():
    """System configuration"""
    return jsonify({
        "environment": "development",
        "version": "3.0.0",
        "features_enabled": [
            "ai_detection",
            "weather_integration", 
            "whatsapp_service",
            "multilingual_support",
            "crop_management",
            "analytics_dashboard"
        ],
        "supported_languages": ["ne", "en", "gu", "mg"],
        "api_version": "v3"
    })

# Climate Adaptation API
@app.route('/api/climate/adaptation')
def climate_adaptation():
    """Climate adaptation recommendations"""
    return jsonify({
        "climate_zone": "Gandaki Province",
        "adaptation_strategies": [
            "Drought-resistant crop varieties",
            "Water conservation techniques",
            "Soil health improvement",
            "Integrated pest management"
        ],
        "seasonal_adjustments": {
            "winter": "Focus on cold-resistant varieties",
            "summer": "Implement water-saving irrigation"
        },
        "traditional_knowledge": {
            "ne": "पुर्खाको ज्ञान अनुसार मौसम परिवर्तनसँग अनुकूलन",
            "en": "Adaptation using ancestral knowledge of climate change"
        }
    })

# ========================================
# ADDITIONAL MISSING API ENDPOINTS FOR FRONTEND INTEGRATION  
# ========================================

# Fix farmer registration endpoint (frontend calls /api/farmer/register)
@app.route('/api/farmer/register', methods=['POST'])
def register_farmer_alt():
    """Alternative farmer registration endpoint for frontend compatibility"""
    return register_farmer()

# Crop Lifecycle Management
@app.route('/api/crop-lifecycle/<crop>', methods=['GET'])
def get_crop_lifecycle(crop):
    """Get crop lifecycle information"""
    language = request.args.get('language', 'nepali')
    
    lifecycle_data = {
        'rice': {
            'name': 'धान' if language == 'nepali' else 'Rice',
            'duration': '120-150 दिन' if language == 'nepali' else '120-150 days',
            'season': 'आषाढ-कार्तिक' if language == 'nepali' else 'June-November',
            'planting_date': 'आषाढ १५' if language == 'nepali' else 'June 30'
        },
        'wheat': {
            'name': 'गहुँ' if language == 'nepali' else 'Wheat',
            'duration': '110-130 दिन' if language == 'nepali' else '110-130 days',
            'season': 'मंसिर-चैत' if language == 'nepali' else 'November-March',
            'planting_date': 'मंसिर १५' if language == 'nepali' else 'November 30'
        },
        'maize': {
            'name': 'मकै' if language == 'nepali' else 'Maize',
            'duration': '90-120 दिन' if language == 'nepali' else '90-120 days',
            'season': 'चैत-साउन' if language == 'nepali' else 'March-July',
            'planting_date': 'चैत १५' if language == 'nepali' else 'March 30'
        },
        'potato': {
            'name': 'आलु' if language == 'nepali' else 'Potato',
            'duration': '80-100 दिन' if language == 'nepali' else '80-100 days',
            'season': 'कार्तिक-माघ' if language == 'nepali' else 'October-January',
            'planting_date': 'कार्तिक १५' if language == 'nepali' else 'October 30'
        }
    }
    
    if crop not in lifecycle_data:
        return jsonify({
            'status': 'error',
            'message': 'Crop not found'
        }), 404
    
    crop_info = lifecycle_data[crop]
    
    return jsonify({
        'status': 'success',
        'crop_info': crop_info,
        'lifecycle_stages': [
            {
                'stage': 'बीउ छान्ने' if language == 'nepali' else 'Seed Selection',
                'description': 'राम्रो बीउ छान्नुहोस्' if language == 'nepali' else 'Select quality seeds',
                'duration': '1-2 दिन' if language == 'nepali' else '1-2 days'
            },
            {
                'stage': 'जग्गा तयारी' if language == 'nepali' else 'Land Preparation',
                'description': 'जग्गा राम्रोसँग जोत्नुहोस्' if language == 'nepali' else 'Plow the field properly',
                'duration': '3-5 दिन' if language == 'nepali' else '3-5 days'
            },
            {
                'stage': 'रोप्ने' if language == 'nepali' else 'Planting',
                'description': 'उचित दूरीमा रोप्नुहोस्' if language == 'nepali' else 'Plant at proper spacing',
                'duration': '1-2 दिन' if language == 'nepali' else '1-2 days'
            },
            {
                'stage': 'हेरचाह' if language == 'nepali' else 'Care & Maintenance',
                'description': 'सिंचाई र मल दिनुहोस्' if language == 'nepali' else 'Water and fertilize regularly',
                'duration': crop_info['duration']
            },
            {
                'stage': 'फसल' if language == 'nepali' else 'Harvest',
                'description': 'पाकेपछि काट्नुहोस्' if language == 'nepali' else 'Harvest when ripe',
                'duration': '3-7 दिन' if language == 'nepali' else '3-7 days'
            }
        ],
        'recommendations': [
            'उचित मौसममा रोप्नुहोस्' if language == 'nepali' else 'Plant in proper season',
            'नियमित पानी दिनुहोस्' if language == 'nepali' else 'Water regularly',
            'जैविक मल प्रयोग गर्नुहोस्' if language == 'nepali' else 'Use organic fertilizer',
            'रोग-कीरा नियन्त्रण गर्नुहोस्' if language == 'nepali' else 'Control pests and diseases'
        ]
    })

# WhatsApp Service
@app.route('/api/whatsapp/send', methods=['POST'])
def send_whatsapp():
    """Send WhatsApp message"""
    data = request.get_json()
    phone = data.get('phone')
    message = data.get('message')
    language = data.get('language', 'nepali')
    
    if not phone or not message:
        return jsonify({
            'status': 'error',
            'message': 'Phone and message are required'
        }), 400
    
    return jsonify({
        'status': 'success',
        'message': 'WhatsApp message sent successfully (Demo Mode)',
        'message_id': f'wa_{datetime.now().strftime("%Y%m%d_%H%M%S")}',
        'phone': phone,
        'sent_message': message,
        'language': language,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/whatsapp/status', methods=['GET'])  
def get_whatsapp_status():
    """Get WhatsApp service status"""
    return jsonify({
        'status': 'success',
        'service_status': 'active',
        'is_connected': True,
        'last_check': datetime.now().isoformat(),
        'messages_sent_today': 42,
        'connection_quality': 'excellent'
    })

# Enhanced SMS Service
@app.route('/api/sms/send', methods=['POST'])
def send_sms_new():
    """Enhanced SMS sending endpoint"""
    data = request.get_json()
    phone = data.get('phone')
    message = data.get('message')
    language = data.get('language', 'nepali')
    
    if not phone or not message:
        return jsonify({
            'status': 'error',
            'message': 'Phone and message are required'
        }), 400
    
    return jsonify({
        'status': 'success',
        'message': 'SMS sent successfully (Demo Mode)',
        'message_id': f'sms_{datetime.now().strftime("%Y%m%d_%H%M%S")}',
        'phone': phone,
        'sent_message': message[:160],
        'language': language,
        'delivery_status': 'delivered',
        'timestamp': datetime.now().isoformat()
    })

# Translation Service
@app.route('/api/translate', methods=['POST'])
def translate_text():
    """Translate text between languages"""
    data = request.get_json()
    text = data.get('text')
    target_language = data.get('target_language', 'nepali')
    source_language = data.get('source_language', 'english')
    
    if not text:
        return jsonify({
            'status': 'error',
            'message': 'Text is required for translation'
        }), 400
    
    # Demo translation mappings
    translations = {
        'hello': {
            'nepali': 'नमस्ते',
            'gurung': 'सलाम',
            'magar': 'नमस्कार'
        },
        'farmer': {
            'nepali': 'किसान',
            'gurung': 'किसान',
            'magar': 'कृषक'
        },
        'crop': {
            'nepali': 'बाली',
            'gurung': 'बाली',
            'magar': 'फसल'
        },
        'weather': {
            'nepali': 'मौसम',
            'gurung': 'मौसम',
            'magar': 'हावापानी'
        },
        'rain': {
            'nepali': 'पानी पर्ने',
            'gurung': 'पानी',
            'magar': 'वर्षा'
        }
    }
    
    # Simple translation logic
    text_lower = text.lower().strip()
    translated = translations.get(text_lower, {}).get(target_language, text)
    
    return jsonify({
        'status': 'success',
        'translated_text': translated,
        'original_text': text,
        'source_language': source_language,
        'target_language': target_language,
        'confidence': 85
    })

if __name__ == '__main__':
    # Initialize database
    db.init_db()
    
    # Start the Flask app
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_ENV') == 'development'
    )
