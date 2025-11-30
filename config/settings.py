# AgriSathi Configuration

import os
from pathlib import Path

# Base configuration
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
LOGS_DIR = BASE_DIR / "logs"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
MODELS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)

# Application settings
class Config:
    """Base configuration"""
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    DEBUG = os.getenv('FLASK_ENV') == 'development'
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', f'sqlite:///{DATA_DIR}/agrisathi.db')
    
    # External APIs
    TWILIO_ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
    TWILIO_AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
    TWILIO_PHONE_NUMBER = os.getenv('TWILIO_PHONE_NUMBER')
    
    SPARROW_SMS_TOKEN = os.getenv('SPARROW_SMS_TOKEN')
    SPARROW_SMS_FROM = os.getenv('SPARROW_SMS_FROM')
    
    OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY')
    
    # Firebase
    FIREBASE_CREDENTIALS_PATH = os.getenv('FIREBASE_CREDENTIALS_PATH')
    FIREBASE_DATABASE_URL = os.getenv('FIREBASE_DATABASE_URL')
    
    # AI Model settings
    MODEL_PATH = os.getenv('MODEL_PATH', str(MODELS_DIR / 'crop_disease_model.tflite'))
    CONFIDENCE_THRESHOLD = float(os.getenv('CONFIDENCE_THRESHOLD', '0.7'))
    
    # Language settings
    DEFAULT_LANGUAGE = os.getenv('DEFAULT_LANGUAGE', 'nepali')
    SUPPORTED_LANGUAGES = os.getenv('SUPPORTED_LANGUAGES', 'nepali,gurung,magar').split(',')
    
    # File upload settings
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    UPLOAD_FOLDER = DATA_DIR / 'uploads'
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp'}
    
    # SMS settings
    SMS_RATE_LIMIT = 100  # messages per hour per farmer
    SMS_CHARACTER_LIMIT = 160
    
    # Weather settings
    WEATHER_CACHE_TIMEOUT = 1800  # 30 minutes
    WEATHER_ALERT_THRESHOLD = {
        'heavy_rain': 50,  # mm per day
        'high_temp': 35,   # Celsius
        'low_temp': 5,     # Celsius
        'strong_wind': 25  # km/h
    }

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False
    
    # Use environment variables for sensitive data
    SECRET_KEY = os.getenv('SECRET_KEY')
    if not SECRET_KEY:
        raise ValueError("SECRET_KEY environment variable is required in production")

class TestingConfig(Config):
    """Testing configuration"""
    TESTING = True
    DATABASE_URL = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False

# Configuration mapping
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}

# Nepali calendar mapping (simplified)
NEPALI_MONTHS = [
    'पौष', 'माघ', 'फागुन', 'चैत', 'बैशाख', 'जेठ',
    'आषाढ', 'साउन', 'भदौ', 'आश्विन', 'कार्तिक', 'मंसिर'
]

# Crop types supported
SUPPORTED_CROPS = [
    'rice', 'wheat', 'maize', 'millet', 'barley', 'sugarcane',
    'mustard', 'buckwheat', 'potato', 'tomato'
]

# Cultural groups supported
SUPPORTED_CULTURES = ['gurung', 'magar', 'tharu', 'tamang', 'newari', 'other']

# Disease categories
DISEASE_CATEGORIES = {
    'rice': ['rice_blast', 'leaf_blight', 'brown_spot', 'sheath_rot', 'bacterial_leaf_blight'],
    'wheat': ['leaf_rust', 'stem_rust', 'powdery_mildew', 'septoria_blight'],
    'maize': ['northern_corn_leaf_blight', 'gray_leaf_spot', 'corn_rust'],
    'general': ['nutrient_deficiency', 'pest_damage', 'fungal_infection', 'viral_disease']
}

# SMS templates for different alert types
SMS_TEMPLATES = {
    'weather_alert': {
        'nepali': 'मौसम चेतावनी: {message}। AgriSathi बाट।',
        'gurung': 'मौसम चेतावनी: {message}',
        'magar': 'मौसम चेतावनी: {message}'
    },
    'disease_alert': {
        'nepali': 'रोग चेतावनी: {disease} देखियो। {treatment}। AgriSathi',
        'gurung': 'रोग चेतावनी: {disease}। {treatment}',
        'magar': 'रोग चेतावनी: {disease}। {treatment}'
    },
    'planting_reminder': {
        'nepali': 'रोप्ने सम्झना: {crop} रोप्ने समय। {advice}। AgriSathi',
        'gurung': 'रोप्ने समय: {crop}। {advice}',
        'magar': 'रोप्ने सम्झना: {crop}। {advice}'
    }
}
