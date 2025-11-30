#!/usr/bin/env python3
"""
Dynamic SMS Service
Provides real-time SMS notifications with contextual farming advice
"""

import os
import random
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List

class DynamicSMSService:
    """Dynamic SMS service with contextual farming advice"""
    
    def __init__(self):
        self.message_history = []
        self.farmer_profiles = {}
        self.alert_templates = {}
        
        # SMS templates with dynamic content
        self.sms_templates = {
            'weather_alert': {
                'english': 'Weather Alert: {condition} detected in {location}. {advice}',
                'nepali': 'मौसम चेतावनी: {location} मा {condition} भेटियो। {advice}'
            },
            'crop_advice': {
                'english': 'Crop Advice: {crop} - {activity}. Weather: {weather}. Priority: {priority}',
                'nepali': 'बाली सल्लाह: {crop} - {activity}। मौसम: {weather}। प्राथमिकता: {priority}'
            },
            'disease_alert': {
                'english': 'Disease Alert: {disease} detected in {crop}. Confidence: {confidence}%. Action: {treatment}',
                'nepali': 'रोग चेतावनी: {crop} मा {disease} भेटियो। विश्वास: {confidence}%। उपाय: {treatment}'
            },
            'irrigation_reminder': {
                'english': 'Irrigation Reminder: {crop} needs watering. Weather: {weather}. Soil moisture: {moisture}%',
                'nepali': 'सिँचाइ सम्झना: {crop} लाई पानी चाहिन्छ। मौसम: {weather}। माटो नमी: {moisture}%'
            },
            'harvest_alert': {
                'english': 'Harvest Alert: {crop} ready for harvest. Weather forecast: {forecast}. Estimated yield: {yield}',
                'nepali': 'फसल चेतावनी: {crop} काट्न तयार। मौसम पूर्वानुमान: {forecast}। अनुमानित उत्पादन: {yield}'
            }
        }
        
        # Dynamic advice based on conditions
        self.dynamic_advice = {
            'high_humidity': {
                'english': 'High humidity detected. Apply fungicide and improve ventilation.',
                'nepali': 'उच्च आर्द्रता भेटियो। ढुसी मार्ने औषधि र हावा चलन सुधार गर्नुहोस्।'
            },
            'low_humidity': {
                'english': 'Low humidity detected. Increase irrigation and mulch soil.',
                'nepali': 'कम आर्द्रता भेटियो। सिँचाइ बढाउनुहोस् र माटो ढाक्नुहोस्।'
            },
            'high_temperature': {
                'english': 'High temperature alert. Provide shade and increase watering.',
                'nepali': 'उच्च तापक्रम चेतावनी। छाया दिनुहोस् र पानी बढाउनुहोस्।'
            },
            'strong_wind': {
                'english': 'Strong wind warning. Secure plants and check for damage.',
                'nepali': 'तेज हावा चेतावनी। बिरुवाहरू सुरक्षित गर्नुहोस्।'
            },
            'rain_forecast': {
                'english': 'Rain expected. Prepare drainage and protect crops.',
                'nepali': 'पानी पर्ने अनुमान। निकास तयार गर्नुहोस्।'
            }
        }
        
        # Farmer categories with different needs
        self.farmer_categories = {
            'small_scale': {
                'crops': ['rice', 'maize', 'millet'],
                'priorities': ['basic_care', 'cost_effective'],
                'message_frequency': 'daily'
            },
            'commercial': {
                'crops': ['tomato', 'potato', 'vegetables'],
                'priorities': ['yield_optimization', 'quality_control'],
                'message_frequency': 'frequent'
            },
            'organic': {
                'crops': ['rice', 'vegetables', 'fruits'],
                'priorities': ['organic_methods', 'sustainable'],
                'message_frequency': 'weekly'
            }
        }
    
    def generate_dynamic_message(self, message_type: str, context: Dict[str, Any], 
                                language: str = 'english') -> str:
        """Generate dynamic SMS message based on context"""
        
        template = self.sms_templates.get(message_type, {}).get(language, '')
        if not template:
            return "Message template not found"
        
        # Fill template with dynamic context
        try:
            message = template.format(**context)
        except KeyError as e:
            message = f"Template error: Missing {e}"
        
        # Add timestamp
        timestamp = datetime.now().strftime('%H:%M')
        message += f" [{timestamp}]"
        
        return message
    
    def send_weather_alert(self, farmer_id: str, location: str, 
                          weather_conditions: Dict[str, Any], 
                          language: str = 'english') -> Dict[str, Any]:
        """Send dynamic weather alert SMS"""
        
        # Determine weather condition
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        wind_speed = weather_conditions.get('wind_speed', 10)
        
        # Generate condition and advice
        condition = self.get_weather_condition(humidity, temperature, wind_speed)
        advice = self.get_weather_advice(condition, language)
        
        # Create message context
        context = {
            'condition': condition,
            'location': location,
            'advice': advice,
            'temperature': f"{temperature}°C",
            'humidity': f"{humidity}%"
        }
        
        # Generate message
        message = self.generate_dynamic_message('weather_alert', context, language)
        
        # Simulate sending
        sms_result = self.simulate_sms_send(farmer_id, message)
        
        # Log message
        self.log_message(farmer_id, 'weather_alert', message, sms_result)
        
        return {
            'type': 'weather_alert',
            'farmer_id': farmer_id,
            'message': message,
            'condition': condition,
            'advice': advice,
            'result': sms_result,
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'dynamic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def send_crop_advice(self, farmer_id: str, crop: str, 
                        weather_conditions: Dict[str, Any],
                        crop_activities: List[str],
                        language: str = 'english') -> Dict[str, Any]:
        """Send dynamic crop advice SMS"""
        
        # Select most relevant activity
        primary_activity = crop_activities[0] if crop_activities else 'Monitor crop regularly'
        
        # Get weather description
        weather_desc = self.get_weather_description(weather_conditions)
        
        # Determine priority based on weather
        priority = self.get_activity_priority(weather_conditions, crop)
        
        # Create message context
        context = {
            'crop': crop,
            'activity': primary_activity,
            'weather': weather_desc,
            'priority': priority,
            'temperature': f"{weather_conditions.get('temperature', 25)}°C"
        }
        
        # Generate message
        message = self.generate_dynamic_message('crop_advice', context, language)
        
        # Simulate sending
        sms_result = self.simulate_sms_send(farmer_id, message)
        
        # Log message
        self.log_message(farmer_id, 'crop_advice', message, sms_result)
        
        return {
            'type': 'crop_advice',
            'farmer_id': farmer_id,
            'crop': crop,
            'message': message,
            'activity': primary_activity,
            'priority': priority,
            'result': sms_result,
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'dynamic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def send_disease_alert(self, farmer_id: str, crop: str, 
                          disease_detection: Dict[str, Any],
                          language: str = 'english') -> Dict[str, Any]:
        """Send dynamic disease alert SMS"""
        
        disease = disease_detection.get('disease', 'unknown')
        confidence = disease_detection.get('confidence', 0.5)
        treatment = disease_detection.get('treatment', 'Consult agricultural expert')
        
        # Create message context
        context = {
            'crop': crop,
            'disease': disease.replace('_', ' ').title(),
            'confidence': int(confidence * 100),
            'treatment': treatment[:50] + '...' if len(treatment) > 50 else treatment
        }
        
        # Generate message
        message = self.generate_dynamic_message('disease_alert', context, language)
        
        # Simulate sending
        sms_result = self.simulate_sms_send(farmer_id, message)
        
        # Log message
        self.log_message(farmer_id, 'disease_alert', message, sms_result)
        
        return {
            'type': 'disease_alert',
            'farmer_id': farmer_id,
            'crop': crop,
            'disease': disease,
            'confidence': confidence,
            'message': message,
            'result': sms_result,
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'dynamic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def get_weather_condition(self, humidity: float, temperature: float, 
                             wind_speed: float) -> str:
        """Determine weather condition from parameters"""
        conditions = []
        
        if humidity > 85:
            conditions.append('High Humidity')
        elif humidity < 40:
            conditions.append('Low Humidity')
        
        if temperature > 35:
            conditions.append('Extreme Heat')
        elif temperature < 5:
            conditions.append('Cold')
        
        if wind_speed > 25:
            conditions.append('Strong Wind')
        
        if not conditions:
            conditions.append('Normal Weather')
        
        return ', '.join(conditions)
    
    def get_weather_advice(self, condition: str, language: str) -> str:
        """Get weather advice based on condition"""
        condition_lower = condition.lower()
        
        if 'humidity' in condition_lower:
            if 'high' in condition_lower:
                return self.dynamic_advice['high_humidity'][language]
            else:
                return self.dynamic_advice['low_humidity'][language]
        elif 'heat' in condition_lower:
            return self.dynamic_advice['high_temperature'][language]
        elif 'wind' in condition_lower:
            return self.dynamic_advice['strong_wind'][language]
        else:
            return 'Monitor crops regularly and maintain proper care.'
    
    def get_weather_description(self, weather_conditions: Dict[str, Any]) -> str:
        """Get brief weather description"""
        temp = weather_conditions.get('temperature', 25)
        humidity = weather_conditions.get('humidity', 60)
        
        if humidity > 85:
            return f"Very humid ({humidity}%)"
        elif temp > 30:
            return f"Hot ({temp}°C)"
        elif temp < 20:
            return f"Cool ({temp}°C)"
        else:
            return f"Moderate ({temp}°C)"
    
    def get_activity_priority(self, weather_conditions: Dict[str, Any], 
                             crop: str) -> str:
        """Determine activity priority based on weather"""
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        
        if humidity > 85 or temperature > 35:
            return 'High'
        elif humidity > 70 or temperature > 30:
            return 'Medium'
        else:
            return 'Low'
    
    def simulate_sms_send(self, farmer_id: str, message: str) -> Dict[str, Any]:
        """Simulate SMS sending with realistic results"""
        # Simulate network conditions
        network_success_rate = 0.95
        delivery_time = random.uniform(1, 5)  # 1-5 seconds
        
        success = random.random() < network_success_rate
        
        if success:
            return {
                'status': 'sent',
                'delivery_time': round(delivery_time, 2),
                'message_id': f"SMS_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{random.randint(1000, 9999)}",
                'cost': 0.02  # 2 cents per SMS
            }
        else:
            return {
                'status': 'failed',
                'error': 'Network timeout',
                'retry_scheduled': True
            }
    
    def log_message(self, farmer_id: str, message_type: str, 
                   message: str, result: Dict[str, Any]):
        """Log sent message"""
        log_entry = {
            'farmer_id': farmer_id,
            'type': message_type,
            'message': message,
            'result': result,
            'timestamp': datetime.now().isoformat()
        }
        
        self.message_history.append(log_entry)
        
        # Keep only last 1000 messages
        if len(self.message_history) > 1000:
            self.message_history = self.message_history[-1000:]
    
    def get_farmer_message_history(self, farmer_id: str, 
                                  limit: int = 10) -> List[Dict[str, Any]]:
        """Get message history for a farmer"""
        farmer_messages = [
            msg for msg in self.message_history 
            if msg['farmer_id'] == farmer_id
        ]
        
        return farmer_messages[-limit:]
    
    def send_daily_summary(self, farmer_id: str, 
                          weather_conditions: Dict[str, Any],
                          crop_activities: List[str],
                          language: str = 'english') -> Dict[str, Any]:
        """Send daily farming summary SMS"""
        
        # Get weather summary
        weather_desc = self.get_weather_description(weather_conditions)
        
        # Get top 2 activities
        top_activities = crop_activities[:2] if len(crop_activities) >= 2 else crop_activities
        
        # Create summary message
        if language == 'english':
            message = f"Daily Summary: Weather {weather_desc}. "
            message += f"Key activities: {', '.join(top_activities)}. "
            message += f"Stay safe and productive!"
        else:
            message = f"दैनिक सारांश: मौसम {weather_desc}। "
            message += f"मुख्य गतिविधिहरू: {', '.join(top_activities)}। "
            message += f"सुरक्षित र उत्पादक रहनुहोस्!"
        
        # Add timestamp
        timestamp = datetime.now().strftime('%H:%M')
        message += f" [{timestamp}]"
        
        # Simulate sending
        sms_result = self.simulate_sms_send(farmer_id, message)
        
        # Log message
        self.log_message(farmer_id, 'daily_summary', message, sms_result)
        
        return {
            'type': 'daily_summary',
            'farmer_id': farmer_id,
            'message': message,
            'weather': weather_desc,
            'activities': top_activities,
            'result': sms_result,
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'dynamic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }

# Global instance
dynamic_sms = DynamicSMSService()

def get_dynamic_sms_instance():
    """Get the global dynamic SMS service instance"""
    return dynamic_sms

if __name__ == "__main__":
    print("📱 Dynamic SMS Service Test")
    print("=" * 50)
    
    # Test dynamic SMS service
    service = DynamicSMSService()
    
    # Test weather alert
    weather_conditions = {
        'humidity': 88,
        'temperature': 32,
        'wind_speed': 28
    }
    
    alert = service.send_weather_alert('farmer123', 'Pokhara', weather_conditions)
    print(f"Weather Alert: {alert['message']}")
    print(f"Status: {alert['result']['status']}")
    print(f"Condition: {alert['condition']}")
    
    # Test crop advice
    crop_activities = ['Apply fungicide spray', 'Improve drainage', 'Monitor for diseases']
    advice = service.send_crop_advice('farmer123', 'rice', weather_conditions, crop_activities)
    print(f"\nCrop Advice: {advice['message']}")
    print(f"Priority: {advice['priority']}")
    
    # Test disease alert
    disease_detection = {
        'disease': 'blast',
        'confidence': 0.85,
        'treatment': 'Apply copper fungicide and improve drainage'
    }
    disease_alert = service.send_disease_alert('farmer123', 'rice', disease_detection)
    print(f"\nDisease Alert: {disease_alert['message']}")
    print(f"Confidence: {disease_alert['confidence']}")
    
    # Test daily summary
    summary = service.send_daily_summary('farmer123', weather_conditions, crop_activities)
    print(f"\nDaily Summary: {summary['message']}")
    
    # Test message history
    history = service.get_farmer_message_history('farmer123')
    print(f"\nMessage History: {len(history)} messages")
    for msg in history:
        print(f"  - {msg['type']}: {msg['message'][:50]}...")
    
    print("\n✅ Dynamic SMS service is working!")
