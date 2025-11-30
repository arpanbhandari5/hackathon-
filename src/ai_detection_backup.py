# AI-powered Crop Disease Detection Module for AgriSathi
# Enhanced with PlantVillage dataset integration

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
    print("OpenCV not available. Using basic image analysis.")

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
                    'nepali': {
                        'name': 'पात सुक्ने रोग',
                        'symptoms': 'पात पहेंलो भएर सुक्ने',
                        'treatment': 'कपर सल्फेट स्प्रे',
                        'prevention': 'पानी व्यवस्थापन',
                        'severity': 'medium'
                    }
                },
                'healthy': {
                    'nepali': {
                        'name': 'स्वस्थ बाली',
                        'symptoms': 'हरियो स्वस्थ पातहरू',
                        'treatment': 'कुनै उपचार आवश्यक छैन',
                        'prevention': 'नियमित हेरचाह',
                        'severity': 'none'
                    }
                }
            }
        }
    
    def load_model(self):
        """Load the TensorFlow Lite model"""
        try:
            if TENSORFLOW_AVAILABLE and os.path.exists(self.model_path):
                self.interpreter = tf.lite.Interpreter(model_path=self.model_path)
                self.interpreter.allocate_tensors()
            else:
                print(f"Warning: Model file not found at {self.model_path} or TensorFlow not available")
                print("Using demo mode with simulated predictions")
        except Exception as e:
            print(f"Error loading model: {e}")
            print("Using demo mode")
    
    def preprocess_image(self, image_file) -> np.ndarray:
        """Preprocess uploaded image for model prediction"""
        try:
            if not PIL_AVAILABLE:
                # Simple fallback - create dummy array
                return np.random.rand(1, 224, 224, 3).astype(np.float32)
            
            # Open and convert image
            image = Image.open(io.BytesIO(image_file.read()))
            
            # Resize to model input size (assuming 224x224)
            image = image.resize((224, 224))
            
            # Convert to RGB if needed
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Convert to numpy array and normalize
            image_array = np.array(image) / 255.0
            
            # Add batch dimension
            image_array = np.expand_dims(image_array, axis=0).astype(np.float32)
            
            return image_array
        
        except Exception as e:
            raise Exception(f"Error preprocessing image: {e}")
    
    def predict_disease(self, image_array: np.ndarray) -> Dict[str, Any]:
        """Make prediction using the loaded model"""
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
            
            # Map class index to disease name (this would be configured based on your model)
            disease_classes = ['healthy', 'rice_blast', 'leaf_blight', 'brown_spot']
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
            elif 'nepali' in disease_data:
                return disease_data['nepali']
        
        # Default response
        return {
            'name': 'अज्ञात रोग',
            'symptoms': 'थप जाँच आवश्यक',
            'treatment': 'कृषि विशेषज्ञसँग सम्पर्क गर्नुहोस्',
            'prevention': 'नियमित निरीक्षण गर्नुहोस्'
        }
    
    def detect_disease(self, image_file, language: str = 'nepali') -> Dict[str, Any]:
        """Main method to detect disease from uploaded image"""
        try:
            # Preprocess image
            image_array = self.preprocess_image(image_file)
            
            # Make prediction
            prediction = self.predict_disease(image_array)
            
            # Get disease information
            disease_info = self.get_disease_info(prediction['disease'], language)
            
            # Prepare response
            result = {
                'success': True,
                'disease_detected': prediction['disease'],
                'confidence': prediction['confidence'],
                'is_healthy': prediction['disease'] == 'healthy',
                'info': disease_info,
                'demo_mode': prediction.get('demo_mode', False),
                'recommendations': self.get_recommendations(prediction['disease'], language)
            }
            
            return result
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'message': 'रोग पहिचान गर्न सकिएन। कृपया फेरि प्रयास गर्नुहोस्।'
            }
    
    def get_recommendations(self, disease: str, language: str = 'nepali') -> list:
        """Get actionable recommendations for the detected disease"""
        recommendations = {
            'rice_blast': {
                'nepali': [
                    'तुरुन्त ट्राइसाइक्लाजोल स्प्रे गर्नुहोस्',
                    'संक्रमित पातहरू काटेर नष्ट गर्नुहोस्',
                    'खेतमा पानीको मात्रा कम गर्नुहोस्',
                    'नाइट्रोजन मलको प्रयोग घटाउनुहोस्'
                ]
            },
            'leaf_blight': {
                'nepali': [
                    'कपर सल्फेट स्प्रे गर्नुहोस्',
                    'खेतको पानी निकास सुधार गर्नुहोस्',
                    'संक्रमित पातहरू हटाउनुहोस्'
                ]
            },
            'healthy': {
                'nepali': [
                    'बालीको अवस्था राम्रो छ',
                    'नियमित निरीक्षण जारी राख्नुहोस्',
                    'सन्तुलित मल प्रयोग गर्नुहोस्'
                ]
            }
        }
        
        if disease in recommendations and language in recommendations[disease]:
            return recommendations[disease][language]
        
        return ['कृषि विशेषज्ञसँग सम्पर्क गर्नुहोस्']
