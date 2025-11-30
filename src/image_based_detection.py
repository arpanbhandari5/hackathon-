#!/usr/bin/env python3
"""
Image-based AI Detection Service
Provides more realistic image analysis for disease detection
"""

import io
import base64
import random
from PIL import Image
import hashlib
from datetime import datetime
from typing import Dict, Any, List, Optional
from medication_database import get_medication_database

class ImageAnalysisService:
    """Service for analyzing uploaded images for disease detection"""
    
    def __init__(self):
        self.medication_db = get_medication_database()
        # Comprehensive image analysis based on visual characteristics for all crops
        self.image_disease_patterns = {
            'rice': {
                'brown_spot': {
                    'indicators': ['brown_patches', 'circular_spots', 'darker_areas'],
                    'confidence_base': 0.78,
                    'treatment': 'Reduce nitrogen, apply potassium',
                    'severity_multiplier': 1.2,
                    'color_signature': ['brown', 'dark_brown', 'reddish_brown'],
                    'shape_pattern': 'circular_spots'
                },
                'blast': {
                    'indicators': ['leaf_burn', 'white_centers', 'brown_borders', 'diamond_shape'],
                    'confidence_base': 0.82,
                    'treatment': 'Apply fungicide, improve drainage',
                    'severity_multiplier': 1.5,
                    'color_signature': ['white', 'gray', 'brown_border'],
                    'shape_pattern': 'diamond_lesions'
                },
                'bacterial_leaf_blight': {
                    'indicators': ['yellow_stripes', 'water_soaked', 'wilting', 'leaf_margin'],
                    'confidence_base': 0.80,
                    'treatment': 'Use resistant varieties, balanced fertilizer',
                    'severity_multiplier': 1.3,
                    'color_signature': ['yellow', 'brown', 'water_soaked'],
                    'shape_pattern': 'stripe_lesions'
                },
                'sheath_blight': {
                    'indicators': ['oval_lesions', 'grayish_white', 'brown_margin'],
                    'confidence_base': 0.75,
                    'treatment': 'Apply fungicide, improve air circulation',
                    'severity_multiplier': 1.1,
                    'color_signature': ['gray', 'white', 'brown_margin'],
                    'shape_pattern': 'oval_lesions'
                },
                'leaf_scald': {
                    'indicators': ['scalded_appearance', 'reddish_brown', 'irregular_spots'],
                    'confidence_base': 0.73,
                    'treatment': 'Apply copper-based fungicide',
                    'severity_multiplier': 1.0,
                    'color_signature': ['red', 'brown', 'scalded'],
                    'shape_pattern': 'irregular_patches'
                },
                'healthy': {
                    'indicators': ['green_color', 'uniform_texture', 'no_spots'],
                    'confidence_base': 0.85,
                    'treatment': 'Continue current care',
                    'severity_multiplier': 0.0,
                    'color_signature': ['green', 'fresh_green'],
                    'shape_pattern': 'uniform'
                }
            },
            'potato': {
                'late_blight': {
                    'indicators': ['water_soaked', 'brown_lesions', 'white_mold', 'rapid_spread'],
                    'confidence_base': 0.84,
                    'treatment': 'Apply fungicide, ensure good drainage',
                    'severity_multiplier': 1.6,
                    'color_signature': ['brown', 'black', 'water_soaked'],
                    'shape_pattern': 'irregular_lesions'
                },
                'early_blight': {
                    'indicators': ['concentric_rings', 'target_spots', 'brown_lesions'],
                    'confidence_base': 0.80,
                    'treatment': 'Crop rotation, apply fungicide',
                    'severity_multiplier': 1.2,
                    'color_signature': ['brown', 'dark_brown', 'concentric'],
                    'shape_pattern': 'target_spots'
                },
                'bacterial_wilt': {
                    'indicators': ['wilting', 'yellowing', 'brown_stem', 'vascular_browning'],
                    'confidence_base': 0.77,
                    'treatment': 'Use disease-free seeds, soil treatment',
                    'severity_multiplier': 1.4,
                    'color_signature': ['brown', 'yellow', 'wilted'],
                    'shape_pattern': 'wilting_pattern'
                },
                'blackleg': {
                    'indicators': ['black_stem', 'soft_rot', 'foul_smell'],
                    'confidence_base': 0.75,
                    'treatment': 'Remove infected plants, improve drainage',
                    'severity_multiplier': 1.3,
                    'color_signature': ['black', 'brown', 'rotted'],
                    'shape_pattern': 'stem_rot'
                },
                'healthy': {
                    'indicators': ['green_color', 'uniform_texture', 'no_spots'],
                    'confidence_base': 0.86,
                    'treatment': 'Maintain current practices',
                    'severity_multiplier': 0.0,
                    'color_signature': ['green', 'fresh_green'],
                    'shape_pattern': 'uniform'
                }
            },
            'tomato': {
                'late_blight': {
                    'indicators': ['water_soaked', 'brown_lesions', 'white_mold', 'fruit_rot'],
                    'confidence_base': 0.85,
                    'treatment': 'Apply copper fungicide, improve air circulation',
                    'severity_multiplier': 1.7,
                    'color_signature': ['brown', 'black', 'water_soaked'],
                    'shape_pattern': 'irregular_lesions'
                },
                'early_blight': {
                    'indicators': ['concentric_rings', 'target_spots', 'yellowing'],
                    'confidence_base': 0.82,
                    'treatment': 'Remove affected leaves, apply fungicide',
                    'severity_multiplier': 1.3,
                    'color_signature': ['brown', 'yellow', 'concentric'],
                    'shape_pattern': 'target_spots'
                },
                'bacterial_spot': {
                    'indicators': ['small_dark_spots', 'raised_lesions', 'yellow_halo'],
                    'confidence_base': 0.79,
                    'treatment': 'Apply copper spray, improve ventilation',
                    'severity_multiplier': 1.2,
                    'color_signature': ['dark_brown', 'black', 'yellow_halo'],
                    'shape_pattern': 'small_spots'
                },
                'mosaic_virus': {
                    'indicators': ['mosaic_pattern', 'yellowing', 'stunted_growth'],
                    'confidence_base': 0.77,
                    'treatment': 'Remove infected plants, control aphids',
                    'severity_multiplier': 1.4,
                    'color_signature': ['yellow', 'green', 'mosaic'],
                    'shape_pattern': 'mosaic_pattern'
                },
                'septoria_leaf_spot': {
                    'indicators': ['small_circular_spots', 'dark_center', 'gray_border'],
                    'confidence_base': 0.74,
                    'treatment': 'Apply fungicide, improve air circulation',
                    'severity_multiplier': 1.1,
                    'color_signature': ['gray', 'dark_brown', 'circular'],
                    'shape_pattern': 'small_circular'
                },
                'healthy': {
                    'indicators': ['green_color', 'uniform_texture', 'no_spots'],
                    'confidence_base': 0.88,
                    'treatment': 'Continue regular care',
                    'severity_multiplier': 0.0,
                    'color_signature': ['green', 'fresh_green'],
                    'shape_pattern': 'uniform'
                }
            },
            'maize': {
                'northern_leaf_blight': {
                    'indicators': ['elongated_lesions', 'grayish_green', 'boat_shaped'],
                    'confidence_base': 0.81,
                    'treatment': 'Apply fungicide, ensure good ventilation',
                    'severity_multiplier': 1.3,
                    'color_signature': ['gray', 'green', 'elongated'],
                    'shape_pattern': 'boat_shaped'
                },
                'southern_leaf_blight': {
                    'indicators': ['tan_lesions', 'rectangular_spots', 'brown_borders'],
                    'confidence_base': 0.79,
                    'treatment': 'Use resistant varieties, apply fungicide',
                    'severity_multiplier': 1.2,
                    'color_signature': ['tan', 'brown', 'rectangular'],
                    'shape_pattern': 'rectangular_lesions'
                },
                'common_rust': {
                    'indicators': ['rust_colored', 'small_pustules', 'orange_spots'],
                    'confidence_base': 0.83,
                    'treatment': 'Use resistant varieties, apply fungicide',
                    'severity_multiplier': 1.1,
                    'color_signature': ['orange', 'rust', 'reddish_brown'],
                    'shape_pattern': 'pustules'
                },
                'gray_leaf_spot': {
                    'indicators': ['gray_lesions', 'rectangular_spots', 'parallel_veins'],
                    'confidence_base': 0.78,
                    'treatment': 'Crop rotation, apply fungicide',
                    'severity_multiplier': 1.2,
                    'color_signature': ['gray', 'brown', 'rectangular'],
                    'shape_pattern': 'rectangular_gray'
                },
                'corn_smut': {
                    'indicators': ['large_galls', 'black_spores', 'distorted_growth'],
                    'confidence_base': 0.85,
                    'treatment': 'Remove infected plants, crop rotation',
                    'severity_multiplier': 1.5,
                    'color_signature': ['black', 'gray', 'swollen'],
                    'shape_pattern': 'galls'
                },
                'healthy': {
                    'indicators': ['green_color', 'uniform_texture', 'no_spots'],
                    'confidence_base': 0.87,
                    'treatment': 'Maintain current practices',
                    'severity_multiplier': 0.0,
                    'color_signature': ['green', 'fresh_green'],
                    'shape_pattern': 'uniform'
                }
            }
        }
        
        # Image quality indicators
        self.quality_indicators = {
            'excellent': {'sharpness': 0.9, 'lighting': 0.9, 'clarity': 0.9},
            'good': {'sharpness': 0.8, 'lighting': 0.8, 'clarity': 0.8},
            'average': {'sharpness': 0.6, 'lighting': 0.7, 'clarity': 0.6},
            'poor': {'sharpness': 0.4, 'lighting': 0.5, 'clarity': 0.4}
        }
    
    def analyze_image_content(self, image_data: bytes) -> Dict[str, Any]:
        """Analyze image content to detect visual indicators of disease"""
        try:
            # Open image
            image = Image.open(io.BytesIO(image_data))
            
            # Basic image analysis
            analysis = {
                'has_brown_patches': False,
                'has_spots': False,
                'has_yellowing': False,
                'has_dark_areas': False,
                'overall_health': 'unknown',
                'dominant_colors': [],
                'texture_uniformity': 0.5,
                'image_quality': 'average'
            }
            
            # Simulate image analysis based on image properties
            width, height = image.size
            
            # Image quality assessment
            if width > 800 and height > 600:
                analysis['image_quality'] = 'good'
            elif width > 1200 and height > 900:
                analysis['image_quality'] = 'excellent'
            elif width < 400 or height < 300:
                analysis['image_quality'] = 'poor'
            
            # Simple color analysis simulation
            # In a real implementation, this would use actual image processing
            image_hash = hashlib.md5(image_data).hexdigest()
            hash_value = int(image_hash[:8], 16)
            
            # Analyze actual color composition with enhanced detection
            colors = image.getcolors(maxcolors=256*256*256)
            green_percentage = 0.0
            brown_percentage = 0.0
            yellow_percentage = 0.0
            white_percentage = 0.0
            black_percentage = 0.0
            
            if colors:
                total_pixels = sum(count for count, color in colors)
                green_pixels = 0
                brown_pixels = 0
                yellow_pixels = 0
                white_pixels = 0
                black_pixels = 0
                
                for count, color in colors:
                    # Check if color is green-ish (healthy)
                    if isinstance(color, tuple) and len(color) >= 3:
                        r, g, b = color[:3]
                        
                        # Green detection (healthy plants)
                        if g > r and g > b and g > 100:
                            green_pixels += count
                        
                        # Brown detection (fungal diseases, spots)
                        elif r > 100 and 50 < g < 150 and b < 100:
                            brown_pixels += count
                        
                        # Yellow detection (bacterial diseases, nutrient deficiency)
                        elif r > 200 and g > 200 and b < 100:
                            yellow_pixels += count
                        
                        # White detection (blast, powdery mildew)
                        elif r > 200 and g > 200 and b > 200:
                            white_pixels += count
                        
                        # Black detection (severe diseases, rot)
                        elif r < 50 and g < 50 and b < 50:
                            black_pixels += count
                
                green_percentage = green_pixels / total_pixels
                brown_percentage = brown_pixels / total_pixels
                yellow_percentage = yellow_pixels / total_pixels
                white_percentage = white_pixels / total_pixels
                black_percentage = black_pixels / total_pixels
            
            # Enhanced health assessment based on comprehensive color analysis
            analysis.update({
                'green_percentage': green_percentage,
                'brown_percentage': brown_percentage,
                'yellow_percentage': yellow_percentage,
                'white_percentage': white_percentage,
                'black_percentage': black_percentage
            })
            
            # Determine overall health with more sophisticated logic
            if green_percentage > 0.7 and brown_percentage < 0.05 and yellow_percentage < 0.05:
                analysis['overall_health'] = 'healthy'
            elif black_percentage > 0.1 or brown_percentage > 0.3:
                analysis['overall_health'] = 'severely_diseased'
                analysis['has_brown_patches'] = True
                analysis['has_spots'] = True
            elif brown_percentage > 0.15 or yellow_percentage > 0.15:
                analysis['overall_health'] = 'diseased'
                analysis['has_brown_patches'] = brown_percentage > 0.15
                analysis['has_yellowing'] = yellow_percentage > 0.15
                analysis['has_spots'] = True
            elif white_percentage > 0.1:
                analysis['overall_health'] = 'blast_like'
                analysis['has_white_centers'] = True
                analysis['has_spots'] = True
            elif yellow_percentage > 0.1 or brown_percentage > 0.05:
                analysis['overall_health'] = 'mild_symptoms'
                analysis['has_yellowing'] = yellow_percentage > 0.1
                analysis['has_brown_patches'] = brown_percentage > 0.05
            else:
                analysis['overall_health'] = 'healthy'
            
            # Texture analysis simulation
            analysis['texture_uniformity'] = 0.3 + (hash_value % 100) / 100 * 0.7
            
            return analysis
            
        except Exception as e:
            # Return default analysis if image processing fails
            return {
                'has_brown_patches': False,
                'has_spots': False,
                'has_yellowing': False,
                'has_dark_areas': False,
                'overall_health': 'unknown',
                'dominant_colors': [],
                'texture_uniformity': 0.5,
                'image_quality': 'average',
                'error': str(e)
            }
    
    def detect_disease_from_image(self, image_data: bytes, crop: str, 
                                 weather_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """Detect disease based on actual image analysis"""
        
        # Analyze image content
        image_analysis = self.analyze_image_content(image_data)
        
        # Get available diseases for crop
        crop_diseases = self.image_disease_patterns.get(crop, self.image_disease_patterns['rice'])
        
        # Enhanced disease detection based on comprehensive image analysis
        disease_scores = {}
        
        for disease, disease_info in crop_diseases.items():
            score = 0.0
            
            if disease == 'healthy':
                # Healthy score based on green dominance and lack of disease indicators
                if image_analysis['overall_health'] == 'healthy':
                    score = 0.9
                elif image_analysis['overall_health'] == 'mild_symptoms':
                    score = 0.2
                else:
                    score = 0.05
            else:
                # Disease-specific scoring based on color signatures and patterns
                color_signature = disease_info.get('color_signature', [])
                shape_pattern = disease_info.get('shape_pattern', '')
                
                # Base score from health assessment
                if image_analysis['overall_health'] == 'severely_diseased':
                    score = 0.8
                elif image_analysis['overall_health'] == 'diseased':
                    score = 0.7
                elif image_analysis['overall_health'] == 'blast_like':
                    score = 0.6 if 'blast' in disease else 0.3
                elif image_analysis['overall_health'] == 'mild_symptoms':
                    score = 0.4
                else:
                    score = 0.1
                
                # Enhanced scoring based on specific disease characteristics
                
                # Brown spot diseases (rice, potato, tomato)
                if 'brown_spot' in disease or 'brown' in disease:
                    if image_analysis.get('brown_percentage', 0) > 0.15:
                        score += 0.3
                    if image_analysis.get('has_brown_patches', False):
                        score += 0.2
                
                # Blast diseases (rice, tomato)
                if 'blast' in disease:
                    if image_analysis.get('white_percentage', 0) > 0.1:
                        score += 0.3
                    if image_analysis.get('has_white_centers', False):
                        score += 0.2
                    if image_analysis.get('brown_percentage', 0) > 0.1:
                        score += 0.15
                
                # Bacterial diseases (yellow patterns)
                if 'bacterial' in disease:
                    if image_analysis.get('yellow_percentage', 0) > 0.15:
                        score += 0.3
                    if image_analysis.get('has_yellowing', False):
                        score += 0.2
                
                # Blight diseases (water-soaked, brown lesions)
                if 'blight' in disease:
                    if image_analysis.get('brown_percentage', 0) > 0.2:
                        score += 0.3
                    if image_analysis.get('black_percentage', 0) > 0.05:
                        score += 0.2
                
                # Rust diseases (orange, rust-colored)
                if 'rust' in disease:
                    if image_analysis.get('brown_percentage', 0) > 0.1:
                        score += 0.25
                    # Check for rust-like colors (orange-brown)
                    if 0.05 < image_analysis.get('brown_percentage', 0) < 0.3:
                        score += 0.2
                
                # Spot diseases (various circular patterns)
                if 'spot' in disease:
                    if image_analysis.get('has_spots', False):
                        score += 0.2
                    if image_analysis.get('brown_percentage', 0) > 0.1:
                        score += 0.15
                
                # Wilt diseases (yellowing, browning)
                if 'wilt' in disease:
                    if image_analysis.get('yellow_percentage', 0) > 0.2:
                        score += 0.3
                    if image_analysis.get('brown_percentage', 0) > 0.1:
                        score += 0.2
                
                # Smut diseases (black, dark)
                if 'smut' in disease:
                    if image_analysis.get('black_percentage', 0) > 0.1:
                        score += 0.4
                    if image_analysis.get('brown_percentage', 0) > 0.2:
                        score += 0.2
                
                # Virus diseases (mosaic, yellowing)
                if 'virus' in disease or 'mosaic' in disease:
                    if image_analysis.get('yellow_percentage', 0) > 0.1:
                        score += 0.3
                    if image_analysis.get('green_percentage', 0) < 0.5:
                        score += 0.2
            
            # Weather adjustment (conservative)
            humidity = weather_conditions.get('humidity', 60)
            if disease != 'healthy':
                if humidity > 85:
                    score *= 1.15  # Slight increase for disease in high humidity
                elif humidity > 75:
                    score *= 1.05
            else:
                if humidity < 70:
                    score *= 1.05  # Slight boost for health in lower humidity
            
            # Image quality adjustment
            quality_factor = self.quality_indicators[image_analysis['image_quality']]
            score *= quality_factor['clarity']
            
            # Crop-specific adjustments
            if crop == 'rice':
                if disease in ['blast', 'brown_spot', 'bacterial_leaf_blight']:
                    score *= 1.1  # More common in rice
            elif crop == 'potato':
                if disease in ['late_blight', 'early_blight']:
                    score *= 1.1  # More common in potato
            elif crop == 'tomato':
                if disease in ['late_blight', 'early_blight', 'bacterial_spot']:
                    score *= 1.1  # More common in tomato
            elif crop == 'maize':
                if disease in ['northern_leaf_blight', 'common_rust']:
                    score *= 1.1  # More common in maize
            
            disease_scores[disease] = min(score, 0.95)
        
        # Select disease with highest score
        selected_disease = max(disease_scores.items(), key=lambda x: x[1])
        disease_name = selected_disease[0]
        base_confidence = selected_disease[1]
        
        # Get disease info
        disease_info = crop_diseases[disease_name]
        
        # Calculate final confidence
        final_confidence = base_confidence * disease_info['confidence_base']
        final_confidence += random.uniform(-0.05, 0.05)  # Small random variation
        final_confidence = max(0.60, min(0.95, final_confidence))
        
        # Calculate severity based on image analysis and weather
        severity = self.calculate_image_based_severity(
            disease_name, image_analysis, weather_conditions
        )
        
        # Get medication recommendations
        medication_info = self.get_medication_recommendations(disease_name, severity)
        
        return {
            'crop': crop,
            'disease': disease_name,
            'confidence': round(final_confidence, 2),
            'severity': severity,
            'treatment': disease_info['treatment'],
            'medications': medication_info,
            'image_analysis': image_analysis,
            'weather_conditions': weather_conditions,
            'detection_method': 'image_analysis',
            'timestamp': datetime.now().isoformat(),
            'image_based': True
        }
    
    def calculate_image_based_severity(self, disease: str, image_analysis: Dict[str, Any], 
                                     weather_conditions: Dict[str, Any]) -> str:
        """Calculate severity based on image analysis"""
        if disease == 'healthy':
            return 'none'
        
        severity_score = 0.3  # Base severity
        
        # Image-based severity factors
        if image_analysis['overall_health'] == 'diseased':
            severity_score += 0.4
        elif image_analysis['overall_health'] == 'mild_symptoms':
            severity_score += 0.2
        
        # Visual indicators
        if image_analysis.get('has_brown_patches'):
            severity_score += 0.2
        if image_analysis.get('has_spots'):
            severity_score += 0.15
        if image_analysis.get('has_yellowing'):
            severity_score += 0.1
        
        # Weather factors
        humidity = weather_conditions.get('humidity', 60)
        if humidity > 85:
            severity_score += 0.2
        elif humidity > 75:
            severity_score += 0.1
        
        # Convert to severity level
        if severity_score > 0.7:
            return 'high'
        elif severity_score > 0.4:
            return 'medium'
        else:
            return 'low'
    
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

# Global instance
image_analyzer = ImageAnalysisService()

def get_image_analyzer():
    """Get the global image analyzer instance"""
    return image_analyzer
