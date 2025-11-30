from flask import Flask, jsonify, request
from flask_cors import CORS
import os
from dotenv import load_dotenv
import sqlite3
import json
from datetime import datetime

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Simple database setup
def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect('agrisathi.db')
    cursor = conn.cursor()
    
    # Create farmers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS farmers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            location TEXT,
            culture TEXT DEFAULT 'gurung',
            language TEXT DEFAULT 'nepali',
            crops TEXT,
            registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            is_active BOOLEAN DEFAULT 1
        )
    ''')
    
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return jsonify({
        "message": "🌾 Welcome to AgriSathi - Your Farming Companion",
        "version": "1.0.0",
        "status": "Demo Mode",
        "features": [
            "AI Visual Diagnosis (Demo)",
            "Indigenous Calendars",
            "Weather-Based Alerts", 
            "SMS/Voice Support (Demo)",
            "Multilingual Content"
        ]
    })

@app.route('/api/diagnose', methods=['POST'])
def diagnose_crop():
    """AI-powered crop disease detection (Demo Mode)"""
    try:
        # Demo response
        result = {
            "success": True,
            "disease_detected": "rice_blast",
            "confidence": 0.85,
            "is_healthy": False,
            "demo_mode": True,
            "info": {
                "name": "धान फट्ने रोग",
                "symptoms": "पातमा खैरो दाग, धान फुट्ने",
                "treatment": "ट्राइसाइक्लाजोल स्प्रे गर्नुहोस्",
                "prevention": "सफा बीउ प्रयोग गर्नुहोस्"
            },
            "recommendations": [
                "तुरुन्त ट्राइसाइक्लाजोल स्प्रे गर्नुहोस्",
                "संक्रमित पातहरू काटेर नष्ट गर्नुहोस्",
                "खेतमा पानीको मात्रा कम गर्नुहोस्"
            ]
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/calendar/advice', methods=['GET'])
def get_calendar_advice():
    """Get farming advice based on indigenous calendars"""
    try:
        culture = request.args.get('culture', 'gurung')
        crop_type = request.args.get('crop', 'rice')
        language = request.args.get('language', 'nepali')
        
        advice = {
            'culture': culture,
            'current_month': 'आषाढ',
            'crop': crop_type,
            'planting_advice': {
                'season': 'जेठ - आषाढ',
                'description': 'धान रोप्ने उत्तम समय',
                'is_current_season': True
            },
            'general_advice': [
                'मनसुनको तयारी गर्नुहोस्',
                'धान रोपाइ जारी राख्नुहोस्',
                'खेतको पानी निकास सफा गर्नुहोस्'
            ],
            'traditional_wisdom': [
                'पूर्णिमामा बीउ छर्दा राम्रो फल्छ',
                'माटो गन्ध सुँग्दा रोप्ने समय थाहा हुन्छ'
            ],
            'recommendations': [
                'धान रोप्दा १५-२० से.मि. दूरी राख्नुहोस्',
                'पानीको सतह २-३ से.मि. राख्नुहोस्'
            ]
        }
        
        return jsonify(advice)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/weather/alerts', methods=['GET'])
def get_weather_alerts():
    """Get weather-based farming alerts (Demo Mode)"""
    try:
        location = request.args.get('location', 'Kathmandu')
        language = request.args.get('language', 'nepali')
        
        alerts = {
            'location': location,
            'demo_mode': True,
            'current_weather': {
                'temperature': 25,
                'humidity': 70,
                'description': 'partly cloudy'
            },
            'forecast': [
                {'date': 'आज', 'temp': 25, 'description': 'partly cloudy', 'rain_chance': 20},
                {'date': 'भोली', 'temp': 27, 'description': 'sunny', 'rain_chance': 10},
                {'date': 'पर्सी', 'temp': 23, 'description': 'rainy', 'rain_chance': 80}
            ],
            'analysis': {
                'alerts': ['उच्च आर्द्रता: रोग फैलने खतरा'],
                'recommendations': ['कवकनाशी दवाइ प्रयोग गर्नुहोस्'],
                'risk_level': 'medium',
                'suitable_activities': ['रोपाई', 'मल हाल्ने']
            },
            'emergency_alerts': [],
            'irrigation_advice': {
                'immediate': 'सामान्य सिंचाई जारी राख्नुहोस्',
                'next_3_days': 'वर्षाको कारण सिंचाई आवश्यक नपर्न सक्छ'
            }
        }
        
        return jsonify(alerts)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/sms/send-alert', methods=['POST'])
def send_sms_alert():
    """Send SMS alerts (Demo Mode)"""
    try:
        data = request.json
        phone_number = data.get('phone')
        message = data.get('message')
        language = data.get('language', 'nepali')
        
        result = {
            'success': True,
            'demo_mode': True,
            'message': 'डेमो मोडमा SMS पठाइयो (वास्तवमा पठाइएको छैन)',
            'phone': phone_number,
            'content': message
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/farmers/register', methods=['POST'])
def register_farmer():
    """Register a new farmer"""
    try:
        data = request.json
        
        conn = sqlite3.connect('agrisathi.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO farmers (name, phone, location, culture, language, crops)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            data.get('name'),
            data.get('phone'),
            data.get('location', 'Unknown'),
            data.get('culture', 'gurung'),
            data.get('language', 'nepali'),
            json.dumps(data.get('crops', []))
        ))
        
        farmer_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return jsonify({
            "success": True,
            "farmer_id": farmer_id,
            "message": "Farmer registered successfully"
        })
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/stats/dashboard', methods=['GET'])
def get_dashboard_stats():
    """Get statistics for the admin dashboard"""
    try:
        conn = sqlite3.connect('agrisathi.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM farmers WHERE is_active = 1')
        total_farmers = cursor.fetchone()[0]
        
        conn.close()
        
        stats = {
            'total_farmers': total_farmers,
            'total_diagnoses': 3450,
            'sms_sent': 8900,
            'recent_diagnoses': 125,
            'common_diseases': [
                {"disease": "rice_blast", "count": 450},
                {"disease": "leaf_blight", "count": 320},
                {"disease": "brown_spot", "count": 280}
            ],
            'language_distribution': [
                {"language": "nepali", "count": 650},
                {"language": "gurung", "count": 350},
                {"language": "magar", "count": 250}
            ],
            'culture_distribution': [
                {"culture": "gurung", "count": 500},
                {"culture": "magar", "count": 400},
                {"culture": "tharu", "count": 350}
            ],
            'demo_mode': True
        }
        
        return jsonify(stats)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Start the Flask app
    print("🌾 Starting AgriSathi - Your Farming Companion")
    print("📡 Demo Mode: Some features are simulated")
    print("🌐 Access the API at: http://localhost:5000")
    print("📊 Dashboard will be available separately")
    
    app.run(
        host='0.0.0.0',
        port=int(os.getenv('PORT', 5000)),
        debug=os.getenv('FLASK_ENV') == 'development'
    )
