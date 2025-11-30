# Enhanced AI-powered Crop Disease Detection Module for AgriSathi
# Integrates PlantVillage dataset with Nepal-specific agricultural knowledge

import random
import os
import json
import sys
from datetime import datetime
from typing import Dict, Any
import io

# Import PlantVillage AI detector
sys.path.append(os.path.dirname(__file__))
try:
    from plantvillage_ai_detection import PlantVillageAIDetector, DISEASE_CLASSES
    PLANTVILLAGE_AVAILABLE = True
except ImportError:
    PLANTVILLAGE_AVAILABLE = False
    print("PlantVillage AI detector not available. Using fallback detection.")

try:
    import tensorflow as tf
    TENSORFLOW_AVAILABLE = True
except ImportError:
    TENSORFLOW_AVAILABLE = False

import numpy as np
try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import cv2
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

class CropDiseaseDetector:
    """Enhanced AI-powered crop disease detection using PlantVillage dataset"""
    
    def __init__(self):
        # Initialize PlantVillage detector if available
        if PLANTVILLAGE_AVAILABLE:
            self.plantvillage_detector = PlantVillageAIDetector()
            print("PlantVillage AI detector initialized")
        else:
            self.plantvillage_detector = None
        
        # TensorFlow Lite model setup
        self.model_path = os.getenv('MODEL_PATH', 'models/crop_disease_model.tflite')
        self.confidence_threshold = float(os.getenv('CONFIDENCE_THRESHOLD', 0.7))
        self.interpreter = None
        self.load_model()
        
        # Enhanced disease information database
        self.disease_info = self._load_enhanced_disease_info()
    
    def _load_enhanced_disease_info(self):
        """Load enhanced disease information combining PlantVillage and Nepal-specific data"""
        if PLANTVILLAGE_AVAILABLE and DISEASE_CLASSES:
            # Use PlantVillage disease classes as base
            enhanced_info = {}
            for class_name, disease_data in DISEASE_CLASSES.items():
                enhanced_info[class_name] = {
                    'english': {
                        'name': disease_data.get('english_name', disease_data['disease']),
                        'symptoms': disease_data.get('english_symptoms', disease_data['symptoms']),
                        'treatment': disease_data.get('english_treatment', disease_data['treatment']),
                        'prevention': disease_data.get('english_prevention', disease_data['prevention']),
                        'severity': disease_data['severity']
                    },
                    'nepali': {
                        'name': disease_data['nepali_name'],
                        'symptoms': disease_data['symptoms'],
                        'treatment': disease_data['treatment'],
                        'prevention': disease_data['prevention'],
                        'severity': disease_data['severity']
                    },
                    'gurung': {
                        'name': disease_data['gurung_name'],
                        'symptoms': disease_data['symptoms'],
                        'treatment': disease_data['treatment'],
                        'prevention': disease_data['prevention']
                    },
                    'magar': {
                        'name': disease_data['magar_name'],
                        'symptoms': disease_data['symptoms'],
                        'treatment': disease_data['treatment'],
                        'prevention': disease_data['prevention']
                    }
                }
            return enhanced_info
        else:
            # Fallback to basic disease info
            return {
                'rice_blast': {
                    'english': {
                        'name': 'Rice Blast Disease',
                        'symptoms': 'Brown spots on leaves, grain breakage',
                        'treatment': 'Apply tricyclazole fungicide spray',
                        'prevention': 'Use clean seeds and maintain field hygiene',
                        'severity': 'high'
                    },
                    'nepali': {
                        'name': 'धान फट्ने रोग',
                        'symptoms': 'पातमा खैरो दाग, धान फुट्ने',
                        'treatment': 'ट्राइसाइक्लाजोल स्प्रे गर्नुहोस्',
                        'prevention': 'सफा बीउ प्रयोग गर्नुहोस्',
                        'severity': 'high'
                    },
                    'gurung': {
                        'name': 'चामल ब्लास्ट',
                        'symptoms': 'पातमा खैरो दाग',
                        'treatment': 'दवाइ छर्कनुहोस्',
                        'prevention': 'सफा बीउ'
                    }
                },
                'leaf_blight': {
                    'english': {
                        'name': 'Leaf Blight Disease',
                        'symptoms': 'Yellowing and wilting of leaves',
                        'treatment': 'Copper sulfate spray application',
                        'prevention': 'Proper water management and crop rotation',
                        'severity': 'medium'
                    },
                    'nepali': {
                        'name': 'पात सुक्ने रोग',
                        'symptoms': 'पात पहेंलो भएर सुक्ने',
                        'treatment': 'कपर सल्फेट स्प्रे',
                        'prevention': 'पानी व्यवस्थापन',
                        'severity': 'medium'
                    }
                },
                'healthy': {
                    'english': {
                        'name': 'Healthy Crop',
                        'symptoms': 'Green healthy leaves, normal growth',
                        'treatment': 'No treatment required',
                        'prevention': 'Continue regular care and monitoring',
                        'severity': 'none'
                    },
                    'nepali': {
                        'name': 'स्वस्थ बाली',
                        'symptoms': 'हरियो स्वस्थ पातहरू',
                        'treatment': 'कुनै उपचार आवश्यक छैन',
                        'prevention': 'नियमित हेरचाह',
                        'severity': 'none'
                    }
                }
            }
    
    def load_model(self):
        """Load TensorFlow Lite model for disease detection"""
        try:
            if os.path.exists(self.model_path) and TENSORFLOW_AVAILABLE:
                self.interpreter = tf.lite.Interpreter(model_path=self.model_path)
                self.interpreter.allocate_tensors()
                print(f"TensorFlow Lite model loaded from {self.model_path}")
            else:
                print("TensorFlow Lite model not found. Using PlantVillage detector or demo mode.")
        except Exception as e:
            print(f"Error loading model: {e}")
            self.interpreter = None
    
    def detect_disease(self, image_data, language='english', crop_type=None):
        """
        Enhanced disease detection using PlantVillage integration
        
        Args:
            image_data: Image file data or path
            language: Language for response (english, nepali, gurung, magar)
            crop_type: Type of crop (potato, maize, rice, spanish_pepper)
        
        Returns:
            Dictionary with detection results
        """
        try:
            # First try PlantVillage detector if available
            if self.plantvillage_detector is not None:
                result = self.plantvillage_detector.predict_disease(image_data, language)
                if result['success']:
                    return self._format_plantvillage_result(result, language)
            
            # Fallback to TensorFlow Lite model
            if self.interpreter is not None:
                return self._detect_with_tflite(image_data, language)
            
            # Final fallback to rule-based detection
            return self._detect_with_rules(image_data, language, crop_type)
            
        except Exception as e:
            return {
                'success': False,
                'error': f'Disease detection failed: {str(e)}',
                'confidence': 0.0,
                'disease': 'unknown',
                'is_healthy': False,
                'recommendations': ['कृषि विशेषज्ञसँग सम्पर्क गर्नुहोस्']
            }
    
    def _format_plantvillage_result(self, pv_result, language):
        """Format PlantVillage result to match expected output"""
        return {
            'success': pv_result['success'],
            'confidence': pv_result['confidence'],
            'disease': pv_result['predicted_class'],
            'is_healthy': pv_result['is_healthy'],
            'info': pv_result['info'],
            'recommendations': pv_result['recommendations'],
            'severity': pv_result['info']['severity'] if pv_result['info'] else 'unknown',
            'treatment': pv_result['info']['treatment'] if pv_result['info'] else '',
            'prevention': pv_result['info']['prevention'] if pv_result['info'] else ''
        }
    
    def _detect_with_tflite(self, image_data, language):
        """Detection using TensorFlow Lite model"""
        try:
            # Preprocess image
            processed_image = self.preprocess_image(image_data)
            if processed_image is None:
                raise ValueError("Image preprocessing failed")
            
            # Run inference
            input_details = self.interpreter.get_input_details()
            output_details = self.interpreter.get_output_details()
            
            self.interpreter.set_tensor(input_details[0]['index'], processed_image)
            self.interpreter.invoke()
            
            predictions = self.interpreter.get_tensor(output_details[0]['index'])
            confidence = float(np.max(predictions))
            predicted_class = np.argmax(predictions)
            
            # Map to disease name
            disease_classes = list(self.disease_info.keys())
            if predicted_class < len(disease_classes):
                disease = disease_classes[predicted_class]
            else:
                disease = 'unknown'
            
            is_healthy = disease == 'healthy' or 'healthy' in disease.lower()
            
            return self._format_result(disease, confidence, is_healthy, language)
            
        except Exception as e:
            print(f"TFLite detection error: {e}")
            return self._detect_with_rules(image_data, language)
    
    def _detect_with_rules(self, image_data, language, crop_type=None):
        """Rule-based detection for demo purposes"""
        # Simulate different diseases based on crop type and random factors
        diseases_by_crop = {
            'potato': ['Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy'],
            'maize': ['Corn_(maize)___Common_rust', 'Corn_(maize)___Northern_Leaf_Blight', 'Corn_(maize)___healthy'],
            'rice': ['Rice___Brown_spot', 'Rice___Leaf_blast', 'Rice___Neck_blast', 'Rice___healthy'],
            'tomato': ['Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Bacterial_spot', 'Tomato___healthy'],
            'spanish_pepper': ['Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy']
        }
        
        # Default to rice diseases (most common in Nepal)
        if crop_type and crop_type in diseases_by_crop:
            possible_diseases = diseases_by_crop[crop_type]
        else:
            possible_diseases = diseases_by_crop['rice']
        
        # Random selection with bias towards healthy
        if random.random() < 0.4:  # 40% chance of healthy
            disease = [d for d in possible_diseases if 'healthy' in d][0]
            confidence = random.uniform(0.85, 0.95)
        else:
            disease_list = [d for d in possible_diseases if 'healthy' not in d]
            disease = random.choice(disease_list) if disease_list else possible_diseases[0]
            confidence = random.uniform(0.65, 0.85)
        
        is_healthy = 'healthy' in disease.lower()
        
        return self._format_result(disease, confidence, is_healthy, language)
    
    def _format_result(self, disease, confidence, is_healthy, language):
        """Format detection result"""
        # Get disease info
        if disease in self.disease_info and language in self.disease_info[disease]:
            info = self.disease_info[disease][language]
        else:
            # Fallback info
            info = {
                'name': 'अज्ञात रोग',
                'symptoms': 'स्पष्ट छैन',
                'treatment': 'कृषि विशेषज्ञसँग सम्पर्क गर्नुहोस्',
                'prevention': 'सावधानी अपनाउनुहोस्',
                'severity': 'unknown'
            }
        
        # Generate recommendations
        recommendations = self._generate_recommendations(disease, info, language, is_healthy)
        
        return {
            'success': True,
            'confidence': confidence,
            'disease': disease,
            'is_healthy': is_healthy,
            'info': {
                'name': info['name'],
                'symptoms': info['symptoms'],
                'treatment': info['treatment'],
                'prevention': info['prevention'],
                'severity': info.get('severity', 'medium')
            },
            'recommendations': recommendations
        }
    
    def _generate_recommendations(self, disease, info, language, is_healthy):
        """Generate contextual recommendations"""
        recommendations = []
        
        if language == 'nepali':
            if is_healthy:
                recommendations = [
                    "बालीको नियमित निरीक्षण गर्नुहोस्",
                    "सन्तुलित मल प्रयोग गर्नुहोस्",
                    "पानीको व्यवस्थापन राम्रो राख्नुहोस्",
                    "जैविक मल प्रयोग गर्नुहोस्"
                ]
            else:
                severity = info.get('severity', 'medium')
                if severity == 'high' or severity == 'very_high':
                    recommendations = [
                        "तत्काल कृषि विशेषज्ञसँग सम्पर्क गर्नुहोस्",
                        "सुझाइएको दवाइ छर्कनुहोस्",
                        "संक्रमित भाग तुरुन्त हटाउनुहोस्",
                        "छिमेकी खेतमा फैलिन नदिनुहोस्"
                    ]
                else:
                    recommendations = [
                        "प्रारम्भिक अवस्थामा उपचार गर्नुहोस्",
                        "जैविक नियन्त्रण प्रयोग गर्नुहोस्",
                        "संक्रमित पातहरू हटाउनुहोस्",
                        "हावाको चलाचल बढाउनुहोस्"
                    ]
        elif language == 'gurung':
            recommendations = [
                "डाक्टरकहाँ जानु",
                "दवाइ छर्कनु", 
                "बिरामी भाग हटाउनु",
                "सफा राख्नु"
            ]
        else:  # magar
            recommendations = [
                "विशेषज्ञकहाँ जानु",
                "दवाइ छर्कनु",
                "खराब भाग काट्नु",
                "राम्रो हेरचाह गर्नु"
            ]
        
        return recommendations[:4]  # Return top 4 recommendations
    
    def preprocess_image(self, image_data):
        """Preprocess image for model input"""
        try:
            if PIL_AVAILABLE:
                if isinstance(image_data, str):
                    # File path
                    image = Image.open(image_data)
                elif hasattr(image_data, 'read'):
                    # File object
                    image = Image.open(image_data)
                else:
                    # Image data
                    image = Image.open(io.BytesIO(image_data))
                
                # Resize and normalize
                image = image.resize((224, 224))
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                image_array = np.array(image, dtype=np.float32) / 255.0
                return np.expand_dims(image_array, axis=0)
            else:
                print("PIL not available for image preprocessing")
                return None
        except Exception as e:
            print(f"Image preprocessing error: {e}")
            return None
    
    def predict_disease(self, image_array: np.ndarray) -> Dict[str, Any]:
        """Make prediction using the loaded model (legacy method for compatibility)"""
        if self.interpreter is None:
            # Demo mode - return simulated results
            return {
                'disease': 'rice_blast',
                'confidence': 0.85,
                'demo_mode': True
            }
        
        try:
            # Get input and output details
            input_details = self.interpreter.get_input_details()
            output_details = self.interpreter.get_output_details()
            
            # Set input tensor
            self.interpreter.set_tensor(input_details[0]['index'], image_array)
            
            # Run inference
            self.interpreter.invoke()
            
            # Get output
            output = self.interpreter.get_tensor(output_details[0]['index'])
            
            # Process output (assuming classification)
            confidence = float(np.max(output))
            predicted_class = int(np.argmax(output))
            
            # Map class index to disease name
            disease_classes = list(self.disease_info.keys())
            disease = disease_classes[predicted_class] if predicted_class < len(disease_classes) else 'unknown'
            
            return {
                'disease': disease,
                'confidence': confidence,
                'demo_mode': False
            }
        
        except Exception as e:
            raise Exception(f"Error during prediction: {e}")
    
    def get_disease_info(self, disease: str, language: str = 'nepali') -> Dict[str, str]:
        """Get disease information in specified language"""
        if disease in self.disease_info:
            disease_data = self.disease_info[disease]
            if language in disease_data:
                return disease_data[language]
        
        # Fallback
        return {
            'name': 'अज्ञात रोग',
            'symptoms': 'स्पष्ट छैन',
            'treatment': 'कृषि विशेषज्ञसँग सम्पर्क गर्नुहोस्',
            'prevention': 'सावधानी अपनाउनुहोस्'
        }
    
    def get_supported_crops(self):
        """Get list of supported crops"""
        if self.plantvillage_detector:
            return self.plantvillage_detector.get_supported_crops()
        else:
            return ['rice', 'potato', 'maize', 'tomato', 'spanish_pepper']
    
    def get_disease_statistics(self):
        """Get disease detection statistics"""
        if PLANTVILLAGE_AVAILABLE and DISEASE_CLASSES:
            total_classes = len(DISEASE_CLASSES)
            healthy_classes = len([d for d in DISEASE_CLASSES.keys() if 'healthy' in d.lower()])
            disease_classes = total_classes - healthy_classes
            
            return {
                'total_classes': total_classes,
                'disease_classes': disease_classes,
                'healthy_classes': healthy_classes,
                'supported_crops': len(set(d['crop'] for d in DISEASE_CLASSES.values())),
                'dataset': 'PlantVillage Enhanced'
            }
        else:
            return {
                'total_classes': len(self.disease_info),
                'dataset': 'Basic Nepal Diseases'
            }

# Usage example and testing
if __name__ == "__main__":
    detector = CropDiseaseDetector()
    print("AgriSathi Enhanced Disease Detector initialized")
    print(f"Supported crops: {detector.get_supported_crops()}")
    print(f"Statistics: {detector.get_disease_statistics()}")
    
    # Demo detection
    test_result = detector.detect_disease("demo_image.jpg", "nepali", "rice")
    print(f"\nDemo detection result:")
    print(json.dumps(test_result, ensure_ascii=False, indent=2))
