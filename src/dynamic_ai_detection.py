#!/usr/bin/env python3
"""
Dynamic AI Detection Service
Provides realistic, time-varying AI detection results with confidence variations
"""

import os
import random
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List
from .medication_database import get_medication_database

class DynamicAIDetectionService:
    """Dynamic AI detection with realistic confidence variations"""
    
    def __init__(self):
        self.last_detection = {}
        self.detection_cache = {}
        self.confidence_base = {}
        self.medication_db = get_medication_database()
        
        # Supported crops with disease patterns
        self.crop_diseases = {
            'rice': {
                'healthy': {'confidence': 0.85, 'treatment': 'Continue current care'},
                'blast': {'confidence': 0.82, 'treatment': 'Apply fungicide, improve drainage'},
                'brown_spot': {'confidence': 0.78, 'treatment': 'Reduce nitrogen, apply potassium'},
                'bacterial_leaf_blight': {'confidence': 0.80, 'treatment': 'Use resistant varieties, balanced fertilizer'}
            },
            'maize': {
                'healthy': {'confidence': 0.87, 'treatment': 'Maintain current practices'},
                'corn_borer': {'confidence': 0.83, 'treatment': 'Use biological control, remove infected parts'},
                'leaf_blight': {'confidence': 0.79, 'treatment': 'Apply fungicide, ensure good ventilation'},
                'rust': {'confidence': 0.81, 'treatment': 'Use resistant varieties, apply fungicide'}
            },
            'tomato': {
                'healthy': {'confidence': 0.88, 'treatment': 'Continue regular care'},
                'late_blight': {'confidence': 0.85, 'treatment': 'Apply copper fungicide, improve air circulation'},
                'early_blight': {'confidence': 0.82, 'treatment': 'Remove affected leaves, apply fungicide'},
                'mosaic_virus': {'confidence': 0.79, 'treatment': 'Remove infected plants, control aphids'}
            },
            'potato': {
                'healthy': {'confidence': 0.86, 'treatment': 'Maintain current practices'},
                'late_blight': {'confidence': 0.84, 'treatment': 'Apply fungicide, ensure good drainage'},
                'early_blight': {'confidence': 0.80, 'treatment': 'Crop rotation, apply fungicide'},
                'bacterial_wilt': {'confidence': 0.77, 'treatment': 'Use disease-free seeds, soil treatment'}
            },
            'millet': {
                'healthy': {'confidence': 0.83, 'treatment': 'Continue current care'},
                'downy_mildew': {'confidence': 0.78, 'treatment': 'Improve drainage, apply fungicide'},
                'smut': {'confidence': 0.75, 'treatment': 'Seed treatment, crop rotation'},
                'rust': {'confidence': 0.80, 'treatment': 'Apply fungicide, ensure good ventilation'}
            }
        }
        
        # Weather impact on disease probability
        self.weather_disease_probability = {
            'high_humidity': {
                'fungal_diseases': 0.7,  # 70% chance
                'bacterial_diseases': 0.5,
                'viral_diseases': 0.3
            },
            'normal_humidity': {
                'fungal_diseases': 0.4,
                'bacterial_diseases': 0.3,
                'viral_diseases': 0.2
            },
            'low_humidity': {
                'fungal_diseases': 0.2,
                'bacterial_diseases': 0.2,
                'viral_diseases': 0.1
            }
        }
        
        # Disease categories
        self.disease_categories = {
            'blast': 'fungal',
            'brown_spot': 'fungal',
            'leaf_blight': 'fungal',
            'late_blight': 'fungal',
            'early_blight': 'fungal',
            'downy_mildew': 'fungal',
            'smut': 'fungal',
            'rust': 'fungal',
            'bacterial_leaf_blight': 'bacterial',
            'bacterial_wilt': 'bacterial',
            'mosaic_virus': 'viral',
            'corn_borer': 'pest'
        }
        
        # Treatment recommendations in multiple languages
        self.treatments = {
            'fungicide': {
                'english': 'Apply copper-based fungicide spray',
                'nepali': 'तामा आधारित ढुसी मार्ने औषधि छर्कनुहोस्'
            },
            'drainage': {
                'english': 'Improve field drainage system',
                'nepali': 'खेतको निकास प्रणाली सुधार गर्नुहोस्'
            },
            'resistant_varieties': {
                'english': 'Use disease-resistant crop varieties',
                'nepali': 'रोग प्रतिरोधी बाली जातहरू प्रयोग गर्नुहोस्'
            },
            'crop_rotation': {
                'english': 'Practice crop rotation next season',
                'nepali': 'अर्को सिजनमा बाली फेर्ने प्रणाली अपनाउनुहोस्'
            }
        }
    
    def get_weather_adjusted_probability(self, humidity: float, temperature: float) -> str:
        """Get weather category for disease probability"""
        if humidity > 85:
            return 'high_humidity'
        elif humidity < 50:
            return 'low_humidity'
        else:
            return 'normal_humidity'
    
    def detect_disease_dynamic(self, crop: str, weather_conditions: Dict[str, Any] = None, 
                             image_quality: str = 'good') -> Dict[str, Any]:
        """Dynamic disease detection with weather-based probability"""
        
        # Default weather conditions
        if weather_conditions is None:
            weather_conditions = {
                'humidity': 75,
                'temperature': 28,
                'wind_speed': 15
            }
        
        # Get weather category
        weather_category = self.get_weather_adjusted_probability(
            weather_conditions['humidity'], 
            weather_conditions['temperature']
        )
        
        # Get available diseases for crop
        available_diseases = self.crop_diseases.get(crop, self.crop_diseases['rice'])
        
        # Calculate disease probability based on weather
        disease_probabilities = {}
        for disease, data in available_diseases.items():
            if disease == 'healthy':
                # Healthy probability is inverse of disease probability
                disease_probabilities[disease] = 0.6  # Base healthy probability
            else:
                # Get disease category
                disease_category = self.disease_categories.get(disease, 'fungal')
                category_key = f"{disease_category}_diseases"
                
                # Get weather-based probability
                weather_prob = self.weather_disease_probability[weather_category].get(category_key, 0.3)
                
                # Add some randomness
                final_prob = weather_prob * random.uniform(0.7, 1.3)
                disease_probabilities[disease] = min(final_prob, 0.9)  # Cap at 90%
        
        # Select disease based on probability
        selected_disease = 'healthy'
        max_prob = disease_probabilities.get('healthy', 0.6)
        
        for disease, prob in disease_probabilities.items():
            if disease != 'healthy' and random.random() < prob:
                if prob > max_prob:
                    selected_disease = disease
                    max_prob = prob
        
        # Get base confidence and adjust based on image quality
        base_confidence = available_diseases[selected_disease]['confidence']
        
        # Adjust confidence based on image quality
        quality_multiplier = {
            'excellent': 1.0,
            'good': 0.95,
            'average': 0.85,
            'poor': 0.70
        }.get(image_quality, 0.85)
        
        final_confidence = base_confidence * quality_multiplier
        
        # Add slight random variation
        final_confidence += random.uniform(-0.05, 0.05)
        final_confidence = max(0.60, min(0.95, final_confidence))  # Keep between 60-95%
        
        # Get treatment recommendation
        treatment = available_diseases[selected_disease]['treatment']
        
        # Generate additional recommendations based on weather
        additional_recommendations = self.get_weather_recommendations(
            weather_conditions, selected_disease
        )
        
        # Create severity assessment
        severity = self.calculate_severity(selected_disease, weather_conditions)
        
        # Get medication recommendations
        medication_info = self.get_medication_recommendations(selected_disease, severity)
        
        return {
            'crop': crop,
            'disease': selected_disease,
            'confidence': round(final_confidence, 2),
            'severity': severity,
            'treatment': treatment,
            'medications': medication_info,
            'additional_recommendations': additional_recommendations,
            'weather_impact': self.get_weather_impact_on_disease(selected_disease, weather_conditions),
            'prevention_tips': self.get_prevention_tips(selected_disease, crop),
            'urgency': self.get_urgency_level(selected_disease, severity),
            'image_quality': image_quality,
            'weather_conditions': weather_conditions,
            'timestamp': datetime.now().isoformat(),
            'dynamic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def calculate_severity(self, disease: str, weather_conditions: Dict[str, Any]) -> str:
        """Calculate disease severity based on weather conditions"""
        if disease == 'healthy':
            return 'none'
        
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        
        # Base severity
        severity_score = 0.5  # Medium by default
        
        # Weather factors
        if humidity > 90:
            severity_score += 0.3
        elif humidity > 80:
            severity_score += 0.2
        elif humidity > 70:
            severity_score += 0.1
        
        if temperature > 30:
            severity_score += 0.2
        elif temperature < 15:
            severity_score += 0.1
        
        # Disease-specific factors
        disease_category = self.disease_categories.get(disease, 'fungal')
        if disease_category == 'fungal' and humidity > 85:
            severity_score += 0.2
        
        # Random variation
        severity_score += random.uniform(-0.1, 0.1)
        
        # Convert to severity level
        if severity_score > 0.7:
            return 'high'
        elif severity_score > 0.4:
            return 'medium'
        else:
            return 'low'
    
    def get_weather_recommendations(self, weather_conditions: Dict[str, Any], 
                                  disease: str) -> List[str]:
        """Get weather-based recommendations"""
        recommendations = []
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        
        if humidity > 85:
            recommendations.append('High humidity detected - improve air circulation')
            recommendations.append('Apply preventive fungicide spray')
        
        if temperature > 30:
            recommendations.append('High temperature - increase watering frequency')
            recommendations.append('Provide shade during peak hours')
        
        if humidity > 80 and temperature > 25:
            recommendations.append('Monsoon conditions - monitor daily for disease symptoms')
        
        return recommendations
    
    def get_weather_impact_on_disease(self, disease: str, weather_conditions: Dict[str, Any]) -> str:
        """Get weather impact on specific disease"""
        if disease == 'healthy':
            return 'Current weather supports healthy plant growth'
        
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        
        disease_category = self.disease_categories.get(disease, 'fungal')
        
        if disease_category == 'fungal':
            if humidity > 85:
                return 'High humidity significantly increases fungal disease risk'
            elif humidity > 70:
                return 'Moderate humidity supports fungal disease development'
            else:
                return 'Low humidity reduces fungal disease risk'
        
        elif disease_category == 'bacterial':
            if humidity > 80 and temperature > 25:
                return 'Warm, humid conditions favor bacterial disease spread'
            else:
                return 'Current conditions moderately support bacterial diseases'
        
        elif disease_category == 'viral':
            return 'Viral diseases less affected by weather, focus on vector control'
        
        else:  # pest
            if temperature > 28:
                return 'Warm weather increases pest activity'
            else:
                return 'Current temperature moderately supports pest activity'
    
    def get_prevention_tips(self, disease: str, crop: str) -> List[str]:
        """Get prevention tips for disease and crop"""
        tips = []
        
        if disease == 'healthy':
            tips = [
                'Maintain proper plant spacing',
                'Ensure good drainage',
                'Regular field inspection',
                'Balanced fertilization',
                'Proper watering schedule'
            ]
        else:
            disease_category = self.disease_categories.get(disease, 'fungal')
            
            if disease_category == 'fungal':
                tips = [
                    'Improve air circulation',
                    'Avoid overhead watering',
                    'Remove infected plant debris',
                    'Apply preventive fungicide',
                    'Ensure proper drainage'
                ]
            elif disease_category == 'bacterial':
                tips = [
                    'Use disease-free seeds',
                    'Avoid working in wet fields',
                    'Practice crop rotation',
                    'Disinfect tools',
                    'Remove infected plants'
                ]
            elif disease_category == 'viral':
                tips = [
                    'Control insect vectors',
                    'Remove infected plants',
                    'Use virus-free planting material',
                    'Avoid mechanical transmission',
                    'Practice field sanitation'
                ]
        
        return tips
    
    def get_urgency_level(self, disease: str, severity: str) -> str:
        """Get urgency level for treatment"""
        if disease == 'healthy':
            return 'none'
        
        if severity == 'high':
            return 'immediate'
        elif severity == 'medium':
            return 'within_week'
        else:
            return 'monitor'
    
    def get_medication_recommendations(self, disease: str, severity: str) -> Dict[str, Any]:
        """Get comprehensive medication recommendations for disease"""
        if disease == 'healthy':
            return {
                'required': False,
                'chemical_medications': [],
                'organic_alternatives': [],
                'recommendation': 'Continue current care practices. No medication needed.',
                'preventive_measures': [
                    'Maintain proper plant spacing',
                    'Ensure good drainage',
                    'Regular field monitoring',
                    'Balanced fertilization'
                ]
            }
        
        # Get chemical medications
        chemical_info = self.medication_db.get_medication_for_disease(disease, 'chemical')
        organic_info = self.medication_db.get_medication_for_disease(disease, 'organic')
        
        # Format chemical medications
        chemical_medications = []
        for med in chemical_info.get('medications', []):
            chemical_medications.append({
                'name': med['name'],
                'nepali_name': med['nepali_name'],
                'dosage': med['dosage'],
                'usage_method': med['usage_method'],
                'frequency': med['application_frequency'],
                'safety_period': med['safety_period'],
                'brand_names': med['brand_names'],
                'price_range': med['price_range'],
                'priority': med['recommendation_priority']
            })
        
        # Format organic alternatives
        organic_alternatives = []
        for med in organic_info.get('medications', []):
            organic_alternatives.append({
                'name': med['name'],
                'nepali_name': med['nepali_name'],
                'dosage': med['dosage'],
                'usage_method': med['usage_method'],
                'frequency': med['application_frequency'],
                'safety_period': med['safety_period'],
                'price_range': med['price_range'],
                'preparation': med.get('preparation', 'Mix with water')
            })
        
        # Treatment urgency based on severity
        if severity == 'high':
            urgency_message = 'तत्काल उपचार आवश्यक (Immediate treatment required)'
        elif severity == 'medium':
            urgency_message = 'एक हप्ता भित्र उपचार गर्नुहोस् (Treat within one week)'
        else:
            urgency_message = 'निरीक्षण गरिरहनुहोस् (Monitor closely)'
        
        return {
            'required': True,
            'urgency': urgency_message,
            'chemical_medications': chemical_medications,
            'organic_alternatives': organic_alternatives,
            'treatment_preference': 'Choose based on severity and availability',
            'general_instructions': [
                'Always wear protective gear when applying chemicals',
                'Follow label instructions carefully',
                'Do not exceed recommended dosage',
                'Apply during cool weather (early morning/evening)',
                'Ensure proper coverage of affected areas'
            ],
            'emergency_contact': 'Contact local agricultural extension officer for severe cases'
        }
    
    def get_crop_health_summary(self, crop: str, weather_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """Get overall crop health summary"""
        # Multiple detections for comprehensive assessment
        detections = []
        for _ in range(3):
            detection = self.detect_disease_dynamic(crop, weather_conditions)
            detections.append(detection)
        
        # Analyze results
        healthy_count = sum(1 for d in detections if d['disease'] == 'healthy')
        disease_count = len(detections) - healthy_count
        
        # Overall health assessment
        if healthy_count >= 2:
            overall_health = 'good'
        elif healthy_count == 1:
            overall_health = 'fair'
        else:
            overall_health = 'poor'
        
        # Get most common disease
        diseases = [d['disease'] for d in detections if d['disease'] != 'healthy']
        most_common_disease = max(set(diseases), key=diseases.count) if diseases else 'none'
        
        return {
            'crop': crop,
            'overall_health': overall_health,
            'healthy_percentage': (healthy_count / len(detections)) * 100,
            'most_common_disease': most_common_disease,
            'detections': detections,
            'weather_conditions': weather_conditions,
            'timestamp': datetime.now().isoformat(),
            'dynamic_mode': True,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }

# Global instance
dynamic_ai = DynamicAIDetectionService()

def get_dynamic_ai_instance():
    """Get the global dynamic AI detection service instance"""
    return dynamic_ai

if __name__ == "__main__":
    print("🤖 Dynamic AI Detection Service Test")
    print("=" * 50)
    
    # Test dynamic AI detection
    service = DynamicAIDetectionService()
    
    # Test with different weather conditions
    weather_conditions = {
        'humidity': 88,
        'temperature': 29,
        'wind_speed': 22
    }
    
    # Test rice detection
    detection = service.detect_disease_dynamic('rice', weather_conditions)
    
    print(f"Crop: {detection['crop']}")
    print(f"Disease: {detection['disease']}")
    print(f"Confidence: {detection['confidence']}")
    print(f"Severity: {detection['severity']}")
    print(f"Treatment: {detection['treatment']}")
    print(f"Urgency: {detection['urgency']}")
    print(f"Weather impact: {detection['weather_impact']}")
    print(f"Last updated: {detection['last_updated']}")
    
    print("\nAdditional recommendations:")
    for rec in detection['additional_recommendations']:
        print(f"  - {rec}")
    
    print("\nPrevention tips:")
    for tip in detection['prevention_tips']:
        print(f"  - {tip}")
    
    # Test crop health summary
    print("\n" + "=" * 50)
    print("Crop Health Summary Test")
    summary = service.get_crop_health_summary('rice', weather_conditions)
    print(f"Overall health: {summary['overall_health']}")
    print(f"Healthy percentage: {summary['healthy_percentage']:.1f}%")
    print(f"Most common disease: {summary['most_common_disease']}")
    
    print("\n✅ Dynamic AI detection service is working!")
