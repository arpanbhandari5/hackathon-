#!/usr/bin/env python3
"""
AgriSathi Production Deployment Configuration
Production-ready WSGI server setup with Gunicorn
"""

import os
import sys
import logging
from datetime import datetime

# Production configuration
class ProductionConfig:
    """Production configuration class"""
    
    # Server settings
    HOST = '0.0.0.0'
    PORT = int(os.environ.get('PORT', 5000))
    DEBUG = False
    
    # Security settings
    SECRET_KEY = os.environ.get('SECRET_KEY', 'prod-secret-key-change-me')
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', 'prod-jwt-secret-change-me')
    
    # Database settings
    DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///agrisathi_prod.db')
    
    # AI API settings
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', 'your-openai-api-key')
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'your-gemini-api-key')
    USE_AI_ENHANCEMENT = os.environ.get('USE_AI_ENHANCEMENT', 'true').lower() == 'true'
    
    # Rate limiting settings
    RATE_LIMIT_STORAGE_URL = os.environ.get('REDIS_URL', 'memory://')
    RATE_LIMIT_PER_DAY = int(os.environ.get('RATE_LIMIT_PER_DAY', 1000))
    RATE_LIMIT_PER_HOUR = int(os.environ.get('RATE_LIMIT_PER_HOUR', 200))
    
    # SMS settings
    SMS_GATEWAY_URL = os.environ.get('SMS_GATEWAY_URL', 'https://api.sparrowsms.com/v2/sms/')
    SMS_GATEWAY_TOKEN = os.environ.get('SMS_GATEWAY_TOKEN', 'your-sms-token')
    
    # Weather API settings
    WEATHER_API_KEY = os.environ.get('WEATHER_API_KEY', 'your-weather-api-key')
    
    # Logging settings
    LOG_LEVEL = os.environ.get('LOG_LEVEL', 'INFO')
    LOG_FILE = os.environ.get('LOG_FILE', 'logs/agrisathi_prod.log')
    
    # File upload settings
    UPLOAD_FOLDER = os.environ.get('UPLOAD_FOLDER', 'uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

def setup_logging():
    """Setup production logging"""
    
    # Create logs directory
    os.makedirs('logs', exist_ok=True)
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, ProductionConfig.LOG_LEVEL),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(ProductionConfig.LOG_FILE),
            logging.StreamHandler()
        ]
    )
    
    # Create logger
    logger = logging.getLogger('agrisathi')
    logger.info(f"Production logging setup complete - Level: {ProductionConfig.LOG_LEVEL}")
    
    return logger

def create_wsgi_app():
    """Create WSGI application for production"""
    
    # Setup logging
    logger = setup_logging()
    
    try:
        # Import the Flask app
        from app_restful_api import app
        
        # Apply production configuration
        app.config.update({
            'DEBUG': ProductionConfig.DEBUG,
            'SECRET_KEY': ProductionConfig.SECRET_KEY,
            'JWT_SECRET_KEY': ProductionConfig.JWT_SECRET_KEY,
            'UPLOAD_FOLDER': ProductionConfig.UPLOAD_FOLDER,
            'MAX_CONTENT_LENGTH': ProductionConfig.MAX_CONTENT_LENGTH
        })
        
        # Create upload directory
        os.makedirs(ProductionConfig.UPLOAD_FOLDER, exist_ok=True)
        
        logger.info("WSGI application created successfully")
        logger.info(f"Production mode: {not ProductionConfig.DEBUG}")
        logger.info(f"Upload folder: {ProductionConfig.UPLOAD_FOLDER}")
        
        return app
        
    except Exception as e:
        logger.error(f"Failed to create WSGI application: {e}")
        raise

# Create WSGI application
application = create_wsgi_app()

if __name__ == '__main__':
    # For development testing
    application.run(
        host=ProductionConfig.HOST,
        port=ProductionConfig.PORT,
        debug=ProductionConfig.DEBUG
    )
