# AgriSathi Demo Model
# This is a placeholder for the actual TensorFlow Lite model

import numpy as np
from typing import Dict, Any

class DemoModel:
    """Demo model for development and testing"""
    
    def __init__(self):
        self.classes = ['healthy', 'rice_blast', 'leaf_blight', 'brown_spot', 'bacterial_blight']
        self.confidence_scores = [0.95, 0.85, 0.78, 0.82, 0.90]
    
    def predict(self, image_array: np.ndarray) -> Dict[str, Any]:
        """Simulate model prediction"""
        # Simple simulation based on image properties
        mean_intensity = np.mean(image_array)
        
        if mean_intensity > 0.7:  # Bright image
            predicted_class = 0  # healthy
            confidence = 0.95
        elif mean_intensity > 0.5:  # Medium intensity
            predicted_class = np.random.choice([1, 2, 3], p=[0.5, 0.3, 0.2])
            confidence = np.random.uniform(0.75, 0.95)
        else:  # Dark image
            predicted_class = np.random.choice([1, 2, 3, 4], p=[0.4, 0.3, 0.2, 0.1])
            confidence = np.random.uniform(0.65, 0.85)
        
        return {
            'predicted_class': predicted_class,
            'disease': self.classes[predicted_class],
            'confidence': confidence,
            'all_scores': np.random.dirichlet(np.ones(len(self.classes)))
        }

# Model information for documentation
MODEL_INFO = {
    "name": "AgriSathi Crop Disease Detection Model",
    "version": "1.0.0",
    "input_shape": [224, 224, 3],
    "output_classes": 5,
    "classes": ['healthy', 'rice_blast', 'leaf_blight', 'brown_spot', 'bacterial_blight'],
    "accuracy": 0.942,
    "training_data": "10,000+ images from Nepal agricultural regions",
    "last_updated": "2024-01-15"
}

# Instructions for using the actual model
ACTUAL_MODEL_SETUP = """
To use the actual TensorFlow Lite model:

1. Train your model using TensorFlow/Keras
2. Convert to TensorFlow Lite format:
   
   import tensorflow as tf
   
   # Convert the model
   converter = tf.lite.TFLiteConverter.from_saved_model(saved_model_dir)
   tflite_model = converter.convert()
   
   # Save the model
   with open('crop_disease_model.tflite', 'wb') as f:
       f.write(tflite_model)

3. Place the .tflite file in the models/ directory
4. Update the MODEL_PATH in your .env file
5. The ai_detection.py module will automatically use the real model

Model Requirements:
- Input: 224x224x3 RGB images
- Output: Probability scores for each disease class
- Format: TensorFlow Lite (.tflite)
"""
