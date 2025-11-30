# AgriSathi Core Module
"""
AgriSathi - Your Farming Companion

Core modules for AI-powered agriculture advisory system
combining modern technology with indigenous wisdom.
"""

__version__ = "1.0.0"
__author__ = "AgriSathi Team"

# Import main classes for easy access
from .ai_detection import CropDiseaseDetector
from .sms_service import SMSService
from .calendar_service import IndigenousCalendarService
from .weather_service import WeatherService
from .database import Database

__all__ = [
    'CropDiseaseDetector',
    'SMSService', 
    'IndigenousCalendarService',
    'WeatherService',
    'Database'
]
