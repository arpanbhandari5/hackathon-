#!/usr/bin/env python3
"""
AI Model Training Script for AgriSathi
Enhanced training for potato, maize, rice, and tomato crop disease detection
"""

import os
import sys
import numpy as np
from pathlib import Path

# Add project root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    TENSORFLOW_AVAILABLE = True
    print("TensorFlow is available for training")
except ImportError:
    TENSORFLOW_AVAILABLE = False
    print("TensorFlow not available. Install with: pip install tensorflow")

# Import project modules
from scripts.setup_plantvillage_dataset import DISEASE_CLASSES, get_disease_info

class AgriSathiTrainer:
    """Enhanced AI trainer for crop disease detection"""
    
    def __init__(self):
        self.model = None
        self.class_names = list(DISEASE_CLASSES.keys())
        self.input_size = (224, 224, 3)
        self.num_classes = len(self.class_names)
        
        # Focus on major crops: rice, potato, maize, tomato
        self.target_crops = ['rice', 'potato', 'maize', 'tomato']
        
        print(f"Initializing trainer for {self.num_classes} disease classes")
        print(f"Target crops: {', '.join(self.target_crops)}")
    
    def create_enhanced_model(self):
        """Create enhanced CNN model for better crop disease detection"""
        if not TENSORFLOW_AVAILABLE:
            print("TensorFlow not available. Cannot create model.")
            return None
        
        try:
            # Create model with improved architecture
            model = keras.Sequential([
                # Input layer
                layers.Input(shape=self.input_size),
                
                # Data augmentation layers
                layers.RandomFlip("horizontal"),
                layers.RandomRotation(0.1),
                layers.RandomZoom(0.1),
                
                # First convolutional block
                layers.Conv2D(32, 3, activation='relu', padding='same'),
                layers.BatchNormalization(),
                layers.Conv2D(32, 3, activation='relu', padding='same'),
                layers.MaxPooling2D(2),
                layers.Dropout(0.25),
                
                # Second convolutional block
                layers.Conv2D(64, 3, activation='relu', padding='same'),
                layers.BatchNormalization(),
                layers.Conv2D(64, 3, activation='relu', padding='same'),
                layers.MaxPooling2D(2),
                layers.Dropout(0.25),
                
                # Third convolutional block
                layers.Conv2D(128, 3, activation='relu', padding='same'),
                layers.BatchNormalization(),
                layers.Conv2D(128, 3, activation='relu', padding='same'),
                layers.MaxPooling2D(2),
                layers.Dropout(0.25),
                
                # Fourth convolutional block
                layers.Conv2D(256, 3, activation='relu', padding='same'),
                layers.BatchNormalization(),
                layers.Conv2D(256, 3, activation='relu', padding='same'),
                layers.MaxPooling2D(2),
                layers.Dropout(0.25),
                
                # Global average pooling
                layers.GlobalAveragePooling2D(),
                
                # Dense layers
                layers.Dense(512, activation='relu'),
                layers.BatchNormalization(),
                layers.Dropout(0.5),
                layers.Dense(256, activation='relu'),
                layers.Dropout(0.3),
                layers.Dense(self.num_classes, activation='softmax')
            ])
            
            # Compile with advanced optimizer
            model.compile(
                optimizer=keras.optimizers.Adam(learning_rate=0.001),
                loss='categorical_crossentropy',
                metrics=['accuracy', 'top_3_accuracy']
            )
            
            print("Enhanced model created successfully!")
            print(f"Model parameters: {model.count_params():,}")
            return model
            
        except Exception as e:
            print(f"Error creating enhanced model: {e}")
            return None
    
    def prepare_data_generators(self, dataset_path, batch_size=32, validation_split=0.2):
        """Prepare data generators with advanced augmentation"""
        if not TENSORFLOW_AVAILABLE:
            print("TensorFlow not available. Cannot prepare data.")
            return None, None
        
        try:
            # Advanced data augmentation
            train_datagen = keras.preprocessing.image.ImageDataGenerator(
                rescale=1./255,
                rotation_range=30,
                width_shift_range=0.2,
                height_shift_range=0.2,
                shear_range=0.2,
                zoom_range=0.2,
                horizontal_flip=True,
                vertical_flip=True,
                fill_mode='nearest',
                brightness_range=[0.8, 1.2],
                validation_split=validation_split
            )
            
            # Validation data (only rescaling)
            val_datagen = keras.preprocessing.image.ImageDataGenerator(
                rescale=1./255,
                validation_split=validation_split
            )
            
            # Training generator
            train_generator = train_datagen.flow_from_directory(
                dataset_path,
                target_size=(224, 224),
                batch_size=batch_size,
                class_mode='categorical',
                subset='training',
                shuffle=True
            )
            
            # Validation generator
            val_generator = val_datagen.flow_from_directory(
                dataset_path,
                target_size=(224, 224),
                batch_size=batch_size,
                class_mode='categorical',
                subset='validation',
                shuffle=False
            )
            
            print(f"Data generators prepared:")
            print(f"  Training samples: {train_generator.samples}")
            print(f"  Validation samples: {val_generator.samples}")
            print(f"  Classes found: {len(train_generator.class_indices)}")
            
            return train_generator, val_generator
            
        except Exception as e:
            print(f"Error preparing data generators: {e}")
            return None, None
    
    def train_model(self, dataset_path, epochs=50, batch_size=32):
        """Train the enhanced model"""
        if not TENSORFLOW_AVAILABLE:
            print("TensorFlow not available. Cannot train model.")
            return False
        
        try:
            # Create model
            print("Creating enhanced model...")
            model = self.create_enhanced_model()
            if model is None:
                return False
            
            # Prepare data
            print("Preparing training data...")
            train_gen, val_gen = self.prepare_data_generators(dataset_path, batch_size)
            if train_gen is None or val_gen is None:
                return False
            
            # Create callbacks
            callbacks = [
                keras.callbacks.EarlyStopping(
                    monitor='val_accuracy',
                    patience=10,
                    restore_best_weights=True,
                    verbose=1
                ),
                keras.callbacks.ReduceLROnPlateau(
                    monitor='val_loss',
                    factor=0.2,
                    patience=5,
                    min_lr=0.00001,
                    verbose=1
                ),
                keras.callbacks.ModelCheckpoint(
                    'models/agrisathi_enhanced_model.h5',
                    monitor='val_accuracy',
                    save_best_only=True,
                    verbose=1
                )
            ]
            
            # Train model
            print(f"Starting training for {epochs} epochs...")
            history = model.fit(
                train_gen,
                validation_data=val_gen,
                epochs=epochs,
                callbacks=callbacks,
                verbose=1
            )
            
            # Save final model
            os.makedirs('models', exist_ok=True)
            model.save('models/agrisathi_final_model.h5')
            
            # Save training history
            import json
            with open('models/training_history.json', 'w') as f:
                json.dump(history.history, f, indent=2)
            
            print("Model training completed successfully!")
            print("Model saved to: models/agrisathi_final_model.h5")
            
            # Store model
            self.model = model
            
            return True
            
        except Exception as e:
            print(f"Error during training: {e}")
            return False
    
    def evaluate_model(self, test_data_path):
        """Evaluate the trained model"""
        if not TENSORFLOW_AVAILABLE or self.model is None:
            print("Model not available for evaluation.")
            return None
        
        try:
            # Prepare test data
            test_datagen = keras.preprocessing.image.ImageDataGenerator(rescale=1./255)
            test_generator = test_datagen.flow_from_directory(
                test_data_path,
                target_size=(224, 224),
                batch_size=32,
                class_mode='categorical',
                shuffle=False
            )
            
            # Evaluate
            print("Evaluating model...")
            results = self.model.evaluate(test_generator, verbose=1)
            
            print(f"Test Loss: {results[0]:.4f}")
            print(f"Test Accuracy: {results[1]:.4f}")
            if len(results) > 2:
                print(f"Test Top-3 Accuracy: {results[2]:.4f}")
            
            return results
            
        except Exception as e:
            print(f"Error during evaluation: {e}")
            return None
    
    def get_improvement_suggestions(self):
        """Get suggestions for improving AI detection"""
        return {
            "data_collection": [
                "Collect more images of diseased crops specific to Nepal",
                "Ensure balanced dataset with equal samples per class",
                "Include images from different seasons and regions",
                "Add images with varying lighting conditions",
                "Include images at different disease severity levels"
            ],
            "training_improvements": [
                "Use transfer learning with pre-trained models (ResNet, EfficientNet)",
                "Implement cross-validation for robust evaluation",
                "Use ensemble methods with multiple models",
                "Apply advanced data augmentation techniques",
                "Implement class weighting for imbalanced datasets"
            ],
            "deployment_tips": [
                "Create separate models for each crop type",
                "Implement confidence thresholding",
                "Use model quantization for mobile deployment",
                "Add real-time feedback system for continuous learning",
                "Implement A/B testing for model comparisons"
            ]
        }

def main():
    """Main training function"""
    print("=== AgriSathi AI Model Training ===")
    print("Enhanced training for crop disease detection")
    print()
    
    # Initialize trainer
    trainer = AgriSathiTrainer()
    
    # Check if PlantVillage dataset exists
    dataset_path = "PlantVillage-Dataset"
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}")
        print("Please ensure PlantVillage dataset is downloaded and extracted.")
        return
    
    # Display improvement suggestions
    suggestions = trainer.get_improvement_suggestions()
    print("=== IMPROVEMENT SUGGESTIONS ===")
    for category, items in suggestions.items():
        print(f"\n{category.upper().replace('_', ' ')}:")
        for item in items:
            print(f"  • {item}")
    
    print("\n=== TRAINING RECOMMENDATIONS ===")
    print("1. Current system uses demo detection - not trained AI")
    print("2. To improve accuracy, you need to:")
    print("   a) Train the model using this script")
    print("   b) Collect more Nepal-specific crop disease images")
    print("   c) Use the trained model in production")
    print("3. For immediate improvements:")
    print("   a) Enhanced symptom analysis (already implemented)")
    print("   b) Better image preprocessing (already implemented)")
    print("   c) Crop-specific detection patterns (already implemented)")
    
    # Ask if user wants to start training
    if TENSORFLOW_AVAILABLE:
        print("\n=== TRAINING OPTION ===")
        print("TensorFlow is available. You can start training now.")
        response = input("Do you want to start training? (y/n): ").lower()
        if response == 'y':
            success = trainer.train_model(dataset_path, epochs=20)
            if success:
                print("Training completed successfully!")
            else:
                print("Training failed. Check error messages above.")
    else:
        print("\n=== INSTALL TENSORFLOW ===")
        print("To enable training, install TensorFlow:")
        print("pip install tensorflow")

if __name__ == "__main__":
    main()
