#!/usr/bin/env python3
"""
AgriSathi Enhanced RESTful API with Database Integration
Comprehensive farming companion with AI-powered features
"""

from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import os
import logging
from datetime import datetime, timedelta
from dotenv import load_dotenv
import openai
import google.generativeai as genai
from werkzeug.security import generate_password_hash, check_password_hash
import uuid
import json

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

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

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///agrisathi_enhanced.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-change-in-production')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

# Initialize extensions
db = SQLAlchemy(app)
migrate = Migrate(app, db)
jwt = JWTManager(app)

# AI API Configuration
openai.api_key = os.getenv('OPENAI_API_KEY')
if os.getenv('GOOGLE_API_KEY'):
    genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

# Database Models
class User(db.Model):
    """User model for authentication and tracking"""
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    phone = db.Column(db.String(20))
    location = db.Column(db.String(100))
    preferred_language = db.Column(db.String(20), default='nepali')
    user_type = db.Column(db.String(20), default='farmer')  # farmer, admin, extension_officer
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    diagnoses = db.relationship('Diagnosis', backref='user', lazy=True)
    feedback = db.relationship('Feedback', backref='user', lazy=True)

class Diagnosis(db.Model):
    """Disease diagnosis records"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    session_id = db.Column(db.String(36), default=lambda: str(uuid.uuid4()))
    crop_type = db.Column(db.String(50), nullable=False)
    disease = db.Column(db.String(100), nullable=False)
    confidence = db.Column(db.Float, nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    symptoms = db.Column(db.Text)
    image_path = db.Column(db.String(200))
    weather_conditions = db.Column(db.Text)  # JSON string
    location = db.Column(db.String(100))
    ai_provider = db.Column(db.String(20))  # 'local', 'openai', 'gemini'
    diagnosis_time = db.Column(db.DateTime, default=datetime.utcnow)
    treatment_given = db.Column(db.Text)
    follow_up_needed = db.Column(db.Boolean, default=False)

class Feedback(db.Model):
    """User feedback for continuous improvement"""
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    diagnosis_id = db.Column(db.Integer, db.ForeignKey('diagnosis.id'), nullable=True)
    rating = db.Column(db.Integer, nullable=False)  # 1-5 stars
    accuracy_rating = db.Column(db.Integer)  # 1-5 stars for diagnosis accuracy
    treatment_effectiveness = db.Column(db.Integer)  # 1-5 stars
    comments = db.Column(db.Text)
    feedback_time = db.Column(db.DateTime, default=datetime.utcnow)

class CropData(db.Model):
    """Crop and disease information database"""
    id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(50), nullable=False)
    disease_name = db.Column(db.String(100), nullable=False)
    symptoms = db.Column(db.Text)
    treatments = db.Column(db.Text)  # JSON string
    prevention_methods = db.Column(db.Text)
    seasonal_info = db.Column(db.Text)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

class SystemMetrics(db.Model):
    """System performance and usage metrics"""
    id = db.Column(db.Integer, primary_key=True)
    metric_name = db.Column(db.String(50), nullable=False)
    metric_value = db.Column(db.Float, nullable=False)
    metric_data = db.Column(db.Text)  # JSON string for complex data
    recorded_at = db.Column(db.DateTime, default=datetime.utcnow)

# Initialize services
legacy_db = Database()
ai_detector = PlantVillageAIDetector()
sms_service = SMSService()
calendar_service = IndigenousCalendarService()
weather_service = WeatherService()
dynamic_weather = get_dynamic_weather_instance()
dynamic_calendar = get_dynamic_calendar_instance()
dynamic_ai = get_dynamic_ai_instance()
dynamic_sms = get_dynamic_sms_instance()
image_analyzer = get_image_analyzer()

# AI Service Integration
class AIService:
    """Integrated AI service using multiple providers"""
    
    def __init__(self):
        self.providers = {
            'openai': self._use_openai,
            'gemini': self._use_gemini,
            'local': self._use_local
        }
        self.default_provider = 'local'
    
    def get_enhanced_diagnosis(self, crop_type, symptoms, weather_data, image_analysis=None):
        """Get AI-enhanced diagnosis using multiple providers"""
        try:
            # Try OpenAI first if available
            if openai.api_key:
                return self._use_openai(crop_type, symptoms, weather_data, image_analysis)
            
            # Try Gemini as fallback
            if os.getenv('GOOGLE_API_KEY'):
                return self._use_gemini(crop_type, symptoms, weather_data, image_analysis)
            
            # Use local AI as final fallback
            return self._use_local(crop_type, symptoms, weather_data, image_analysis)
        
        except Exception as e:
            logger.error(f"AI service error: {e}")
            return self._use_local(crop_type, symptoms, weather_data, image_analysis)
    
    def _use_openai(self, crop_type, symptoms, weather_data, image_analysis=None):
        """Use OpenAI for enhanced diagnosis"""
        try:
            prompt = f"""
            As an agricultural expert, analyze this crop health situation:
            
            Crop: {crop_type}
            Symptoms: {symptoms}
            Weather: {weather_data}
            Image Analysis: {image_analysis if image_analysis else 'Not provided'}
            
            Provide a comprehensive analysis including:
            1. Most likely disease(s) with confidence levels
            2. Recommended treatments with specific medication names
            3. Prevention strategies
            4. Urgency level (low/medium/high)
            5. Weather impact assessment
            6. Follow-up recommendations
            
            Format as JSON with proper structure for AgriSathi app.
            """
            
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert agricultural consultant specializing in crop diseases in Nepal."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=800,
                temperature=0.3
            )
            
            return {
                'provider': 'openai',
                'enhanced_analysis': response.choices[0].message.content,
                'confidence_boost': 0.15,
                'ai_recommendations': True
            }
        
        except Exception as e:
            logger.error(f"OpenAI error: {e}")
            return self._use_local(crop_type, symptoms, weather_data, image_analysis)
    
    def _use_gemini(self, crop_type, symptoms, weather_data, image_analysis=None):
        """Use Google Gemini for enhanced diagnosis"""
        try:
            model = genai.GenerativeModel('gemini-pro')
            
            prompt = f"""
            Agricultural Disease Analysis for Nepal:
            
            Crop: {crop_type}
            Observed Symptoms: {symptoms}
            Current Weather: {weather_data}
            Visual Analysis: {image_analysis if image_analysis else 'Not available'}
            
            Please provide detailed analysis with:
            - Disease identification with confidence percentage
            - Treatment recommendations (medications available in Nepal)
            - Prevention methods suitable for local conditions
            - Risk assessment based on weather conditions
            - Cultural practices integration
            
            Respond in JSON format suitable for mobile app display.
            """
            
            response = model.generate_content(prompt)
            
            return {
                'provider': 'gemini',
                'enhanced_analysis': response.text,
                'confidence_boost': 0.12,
                'ai_recommendations': True
            }
        
        except Exception as e:
            logger.error(f"Gemini error: {e}")
            return self._use_local(crop_type, symptoms, weather_data, image_analysis)
    
    def _use_local(self, crop_type, symptoms, weather_data, image_analysis=None):
        """Use local AI detection as fallback"""
        return {
            'provider': 'local',
            'enhanced_analysis': 'Using local AI detection system',
            'confidence_boost': 0.0,
            'ai_recommendations': False
        }

# Initialize AI service
ai_service = AIService()

# Create tables
with app.app_context():
    db.create_all()
    
    # Create default admin user if doesn't exist
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@agrisathi.com',
            password_hash=generate_password_hash('admin123'),
            user_type='admin',
            preferred_language='english'
        )
        db.session.add(admin)
        db.session.commit()
        logger.info("Default admin user created")

# Authentication endpoints
@app.route('/api/auth/register', methods=['POST'])
def register():
    """User registration endpoint"""
    try:
        data = request.get_json()
        
        # Check if user already exists
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'message': 'Username already exists'}), 400
        
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'message': 'Email already exists'}), 400
        
        # Create new user
        user = User(
            username=data['username'],
            email=data['email'],
            password_hash=generate_password_hash(data['password']),
            phone=data.get('phone'),
            location=data.get('location'),
            preferred_language=data.get('language', 'nepali')
        )
        
        db.session.add(user)
        db.session.commit()
        
        # Create access token
        access_token = create_access_token(identity=user.id)
        
        return jsonify({
            'message': 'User registered successfully',
            'access_token': access_token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'user_type': user.user_type
            }
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        
        user = User.query.filter_by(username=data['username']).first()
        
        if user and check_password_hash(user.password_hash, data['password']):
            access_token = create_access_token(identity=user.id)
            
            return jsonify({
                'message': 'Login successful',
                'access_token': access_token,
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'user_type': user.user_type,
                    'location': user.location,
                    'preferred_language': user.preferred_language
                }
            }), 200
        else:
            return jsonify({'message': 'Invalid credentials'}), 401
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/auth/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get user profile"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        return jsonify({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'phone': user.phone,
                'location': user.location,
                'preferred_language': user.preferred_language,
                'user_type': user.user_type,
                'created_at': user.created_at.isoformat(),
                'total_diagnoses': len(user.diagnoses)
            }
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Enhanced diagnosis endpoints
@app.route('/api/v2/diagnose', methods=['POST'])
def enhanced_diagnose():
    """Enhanced AI-powered crop disease detection with database integration"""
    try:
        user_id = None
        if 'Authorization' in request.headers:
            try:
                from flask_jwt_extended import decode_token
                token = request.headers['Authorization'].split(' ')[1]
                decoded = decode_token(token)
                user_id = decoded['sub']
            except:
                pass
        
        # Get form data
        language = request.form.get('language', 'english')
        crop_type = request.form.get('crop_type', 'rice')
        symptoms = request.form.get('symptoms', '')
        location = request.form.get('location', 'Kathmandu')
        symptom_only = request.form.get('symptom_only', 'false').lower() == 'true'
        
        # Get current weather conditions
        current_weather = dynamic_weather.get_realistic_weather(location)
        
        # Initialize result
        result = {}
        image_analysis = None
        
        if not symptom_only and 'image' in request.files:
            # Process image
            image = request.files['image']
            image_data = image.read()
            
            # Use enhanced image analysis
            result = image_analyzer.detect_disease_from_image(image_data, crop_type, current_weather)
            
            # Get AI enhancement
            ai_enhancement = ai_service.get_enhanced_diagnosis(crop_type, symptoms, current_weather, result)
            result.update(ai_enhancement)
        else:
            # Use symptom-based detection
            result = dynamic_ai.detect_disease_dynamic(crop_type, current_weather)
            
            # Get AI enhancement
            ai_enhancement = ai_service.get_enhanced_diagnosis(crop_type, symptoms, current_weather)
            result.update(ai_enhancement)
        
        # Save diagnosis to database
        diagnosis = Diagnosis(
            user_id=user_id,
            crop_type=crop_type,
            disease=result.get('disease', 'unknown'),
            confidence=result.get('confidence', 0.0),
            severity=result.get('severity', 'unknown'),
            symptoms=symptoms,
            weather_conditions=json.dumps(current_weather),
            location=location,
            ai_provider=result.get('provider', 'local'),
            treatment_given=json.dumps(result.get('treatment', {}))
        )
        
        db.session.add(diagnosis)
        db.session.commit()
        
        # Add diagnosis ID to result
        result['diagnosis_id'] = diagnosis.id
        result['timestamp'] = diagnosis.diagnosis_time.isoformat()
        
        # Log for legacy system
        legacy_db.log_diagnosis(result)
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Enhanced diagnose error: {e}")
        return jsonify({'error': str(e)}), 500

# Admin and Dashboard endpoints
@app.route('/api/admin/dashboard', methods=['GET'])
@jwt_required()
def admin_dashboard():
    """Admin dashboard with comprehensive statistics"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.user_type != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        # Get dashboard statistics
        total_users = User.query.count()
        total_diagnoses = Diagnosis.query.count()
        today_diagnoses = Diagnosis.query.filter(
            Diagnosis.diagnosis_time >= datetime.utcnow().date()
        ).count()
        
        # Disease distribution
        disease_stats = db.session.query(
            Diagnosis.disease,
            db.func.count(Diagnosis.disease).label('count')
        ).group_by(Diagnosis.disease).all()
        
        # Crop distribution
        crop_stats = db.session.query(
            Diagnosis.crop_type,
            db.func.count(Diagnosis.crop_type).label('count')
        ).group_by(Diagnosis.crop_type).all()
        
        # Recent diagnoses
        recent_diagnoses = Diagnosis.query.order_by(
            Diagnosis.diagnosis_time.desc()
        ).limit(10).all()
        
        # User engagement
        active_users = User.query.filter_by(is_active=True).count()
        
        # Feedback summary
        avg_rating = db.session.query(db.func.avg(Feedback.rating)).scalar()
        feedback_count = Feedback.query.count()
        
        return jsonify({
            'overview': {
                'total_users': total_users,
                'active_users': active_users,
                'total_diagnoses': total_diagnoses,
                'today_diagnoses': today_diagnoses,
                'avg_rating': round(avg_rating, 2) if avg_rating else 0,
                'feedback_count': feedback_count
            },
            'disease_distribution': [
                {'disease': stat.disease, 'count': stat.count}
                for stat in disease_stats
            ],
            'crop_distribution': [
                {'crop': stat.crop_type, 'count': stat.count}
                for stat in crop_stats
            ],
            'recent_diagnoses': [
                {
                    'id': d.id,
                    'crop': d.crop_type,
                    'disease': d.disease,
                    'confidence': d.confidence,
                    'severity': d.severity,
                    'location': d.location,
                    'timestamp': d.diagnosis_time.isoformat(),
                    'user': d.user.username if d.user else 'Anonymous'
                }
                for d in recent_diagnoses
            ]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/users', methods=['GET'])
@jwt_required()
def admin_get_users():
    """Get all users for admin management"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.user_type != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        
        users = User.query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'users': [
                {
                    'id': u.id,
                    'username': u.username,
                    'email': u.email,
                    'phone': u.phone,
                    'location': u.location,
                    'user_type': u.user_type,
                    'created_at': u.created_at.isoformat(),
                    'is_active': u.is_active,
                    'total_diagnoses': len(u.diagnoses)
                }
                for u in users.items
            ],
            'pagination': {
                'page': users.page,
                'pages': users.pages,
                'per_page': users.per_page,
                'total': users.total
            }
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/users/<int:user_id>', methods=['PUT'])
@jwt_required()
def admin_update_user(user_id):
    """Update user details (admin only)"""
    try:
        current_user_id = get_jwt_identity()
        current_user = User.query.get(current_user_id)
        
        if current_user.user_type != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        target_user = User.query.get(user_id)
        if not target_user:
            return jsonify({'message': 'User not found'}), 404
        
        data = request.get_json()
        
        # Update allowed fields
        if 'is_active' in data:
            target_user.is_active = data['is_active']
        if 'user_type' in data:
            target_user.user_type = data['user_type']
        if 'location' in data:
            target_user.location = data['location']
        
        db.session.commit()
        
        return jsonify({
            'message': 'User updated successfully',
            'user': {
                'id': target_user.id,
                'username': target_user.username,
                'email': target_user.email,
                'user_type': target_user.user_type,
                'is_active': target_user.is_active,
                'location': target_user.location
            }
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/diagnoses', methods=['GET'])
@jwt_required()
def admin_get_diagnoses():
    """Get all diagnoses for admin analysis"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.user_type != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 50, type=int)
        crop_filter = request.args.get('crop')
        disease_filter = request.args.get('disease')
        
        query = Diagnosis.query
        
        if crop_filter:
            query = query.filter_by(crop_type=crop_filter)
        if disease_filter:
            query = query.filter_by(disease=disease_filter)
        
        diagnoses = query.order_by(
            Diagnosis.diagnosis_time.desc()
        ).paginate(page=page, per_page=per_page, error_out=False)
        
        return jsonify({
            'diagnoses': [
                {
                    'id': d.id,
                    'crop_type': d.crop_type,
                    'disease': d.disease,
                    'confidence': d.confidence,
                    'severity': d.severity,
                    'symptoms': d.symptoms,
                    'location': d.location,
                    'ai_provider': d.ai_provider,
                    'diagnosis_time': d.diagnosis_time.isoformat(),
                    'user': d.user.username if d.user else 'Anonymous',
                    'follow_up_needed': d.follow_up_needed
                }
                for d in diagnoses.items
            ],
            'pagination': {
                'page': diagnoses.page,
                'pages': diagnoses.pages,
                'per_page': diagnoses.per_page,
                'total': diagnoses.total
            }
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/admin/analytics', methods=['GET'])
@jwt_required()
def admin_analytics():
    """Advanced analytics for admin dashboard"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if user.user_type != 'admin':
            return jsonify({'message': 'Admin access required'}), 403
        
        # Time-based analytics
        from datetime import datetime, timedelta
        
        # Last 30 days diagnoses
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        recent_diagnoses = Diagnosis.query.filter(
            Diagnosis.diagnosis_time >= thirty_days_ago
        ).all()
        
        # Daily breakdown
        daily_stats = {}
        for d in recent_diagnoses:
            date_key = d.diagnosis_time.strftime('%Y-%m-%d')
            if date_key not in daily_stats:
                daily_stats[date_key] = 0
            daily_stats[date_key] += 1
        
        # AI provider usage
        ai_usage = db.session.query(
            Diagnosis.ai_provider,
            db.func.count(Diagnosis.ai_provider).label('count')
        ).group_by(Diagnosis.ai_provider).all()
        
        # Confidence distribution
        confidence_stats = {
            'high': Diagnosis.query.filter(Diagnosis.confidence >= 0.8).count(),
            'medium': Diagnosis.query.filter(
                Diagnosis.confidence >= 0.5,
                Diagnosis.confidence < 0.8
            ).count(),
            'low': Diagnosis.query.filter(Diagnosis.confidence < 0.5).count()
        }
        
        # Location-based stats
        location_stats = db.session.query(
            Diagnosis.location,
            db.func.count(Diagnosis.location).label('count')
        ).group_by(Diagnosis.location).all()
        
        return jsonify({
            'time_series': {
                'daily_diagnoses': daily_stats
            },
            'ai_provider_usage': [
                {'provider': stat.ai_provider, 'count': stat.count}
                for stat in ai_usage
            ],
            'confidence_distribution': confidence_stats,
            'location_distribution': [
                {'location': stat.location, 'count': stat.count}
                for stat in location_stats
            ]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# User feedback endpoints
@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Submit user feedback"""
    try:
        user_id = None
        if 'Authorization' in request.headers:
            try:
                from flask_jwt_extended import decode_token
                token = request.headers['Authorization'].split(' ')[1]
                decoded = decode_token(token)
                user_id = decoded['sub']
            except:
                pass
        
        data = request.get_json()
        
        feedback = Feedback(
            user_id=user_id,
            diagnosis_id=data.get('diagnosis_id'),
            rating=data['rating'],
            accuracy_rating=data.get('accuracy_rating'),
            treatment_effectiveness=data.get('treatment_effectiveness'),
            comments=data.get('comments')
        )
        
        db.session.add(feedback)
        db.session.commit()
        
        return jsonify({
            'message': 'Feedback submitted successfully',
            'feedback_id': feedback.id
        }), 201
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/feedback/<int:diagnosis_id>', methods=['GET'])
def get_feedback(diagnosis_id):
    """Get feedback for a specific diagnosis"""
    try:
        feedback = Feedback.query.filter_by(diagnosis_id=diagnosis_id).all()
        
        return jsonify({
            'feedback': [
                {
                    'id': f.id,
                    'rating': f.rating,
                    'accuracy_rating': f.accuracy_rating,
                    'treatment_effectiveness': f.treatment_effectiveness,
                    'comments': f.comments,
                    'feedback_time': f.feedback_time.isoformat()
                }
                for f in feedback
            ]
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Static file serving
@app.route('/')
def user_panel():
    """Main user panel - Mobile-friendly interface"""
    return send_from_directory('static', 'index.html')

@app.route('/admin')
def admin_panel():
    """Admin panel - Analytics and management dashboard"""
    return send_from_directory('static', 'admin.html')

@app.route('/dashboard')
def dashboard():
    """Analytics dashboard"""
    return send_from_directory('dashboard', 'main.py')

@app.route('/static/<path:filename>')
def serve_static(filename):
    """Serve static files"""
    return send_from_directory('static', filename)

# Legacy API endpoints for backward compatibility
@app.route('/api/diagnose', methods=['POST'])
def legacy_diagnose():
    """Legacy diagnosis endpoint for backward compatibility"""
    return enhanced_diagnose()

@app.route('/api/weather/current', methods=['GET'])
def get_current_weather():
    """Get current weather conditions"""
    try:
        location = request.args.get('location', 'Kathmandu')
        language = request.args.get('language', 'english')
        
        weather = dynamic_weather.get_realistic_weather(location)
        
        return jsonify(weather), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/calendar/current', methods=['GET'])
def get_calendar():
    """Get current calendar information"""
    try:
        language = request.args.get('language', 'nepali')
        
        current_weather = dynamic_weather.get_realistic_weather('Pokhara')
        calendar_data = dynamic_calendar.get_current_calendar(language, current_weather)
        
        return jsonify(calendar_data), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """System health check"""
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.utcnow().isoformat(),
        'version': '2.0.0',
        'database': 'connected',
        'ai_providers': {
            'openai': bool(openai.api_key),
            'gemini': bool(os.getenv('GOOGLE_API_KEY')),
            'local': True
        }
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
