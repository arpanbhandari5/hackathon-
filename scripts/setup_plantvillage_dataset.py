# PlantVillage Dataset Download and Setup for AgriSathi
# This script downloads and prepares the PlantVillage dataset for disease detection

import os
import requests
import zipfile
import json
import shutil
from pathlib import Path

# PlantVillage dataset information
DATASET_INFO = {
    "name": "PlantVillage Dataset",
    "source": "https://github.com/spMohanty/PlantVillage-Dataset",
    "citation": """
    @article{Mohanty_Hughes_Salathé_2016,
    title={Using deep learning for image-based plant disease detection},
    volume={7},
    DOI={10.3389/fpls.2016.01419},
    journal={Frontiers in Plant Science},
    author={Mohanty, Sharada P. and Hughes, David P. and Salathé, Marcel},
    year={2016},
    month={Sep}}
    """,
    "crops_supported": [
        "Potato", "Maize", "Rice", "Tomato", "Pepper", "Apple", 
        "Cherry", "Corn", "Grape", "Peach", "Strawberry", "Squash"
    ]
}

# Dataset classes based on PlantVillage structure
DISEASE_CLASSES = {
    # Potato diseases (relevant for Nepal)
    "Potato___Early_blight": {
        "crop": "potato",
        "disease": "Early Blight",
        "english_name": "Potato Early Blight",
        "english_symptoms": "Circular brown spots with yellow halos on leaves",
        "english_treatment": "Apply copper sulfate fungicide, maintain plant hygiene",
        "english_prevention": "Ensure good drainage, maintain proper plant spacing",
        "nepali_name": "आलुको प्रारम्भिक दाग रोग",
        "gurung_name": "आलुको सुरुका दाग",
        "magar_name": "आलुको पहिलो दाग",
        "symptoms": "पातमा गोलाकार खैरो दागहरू, पहेंलो किनारा",
        "treatment": "कप्पर सल्फेट छर्कन, बिरुवा सफा राख्न",
        "severity": "medium",
        "prevention": "राम्रो जल निकास, बिरुवाको दूरी कायम राख्न"
    },
    "Potato___Late_blight": {
        "crop": "potato", 
        "disease": "Late Blight",
        "english_name": "Potato Late Blight",
        "english_symptoms": "Black spots on leaves with white mold growth, rotting begins",
        "english_treatment": "Apply metalaxyl fungicide, remove infected parts immediately",
        "english_prevention": "Reduce humidity, ensure good air circulation",
        "nepali_name": "आलुको ढिलो दाग रोग",
        "gurung_name": "आलुको पछिल्लो दाग",
        "magar_name": "आलुको अन्तिम दाग",
        "symptoms": "पातमा कालो दागहरू, सेतो रुवा, सड्न थाल्छ",
        "treatment": "मेटालाक्सिल छर्कन, संक्रमित भाग हटाउन",
        "severity": "high",
        "prevention": "नमी कम राख्न, हावा चलाचल राम्रो गर्न"
    },
    "Potato___healthy": {
        "crop": "potato",
        "disease": "Healthy",
        "english_name": "Healthy Potato",
        "english_symptoms": "Green healthy leaves with normal growth",
        "english_treatment": "No treatment required",
        "english_prevention": "Continue regular monitoring and care",
        "nepali_name": "स्वस्थ आलु",
        "gurung_name": "निरोगी आलु", 
        "magar_name": "राम्रो आलु",
        "symptoms": "हरियो स्वस्थ पातहरू",
        "treatment": "कुनै उपचार आवश्यक छैन",
        "severity": "none",
        "prevention": "नियमित हेरचाह जारी राख्न"
    },
    
    # Maize diseases
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": {
        "crop": "maize",
        "disease": "Gray Leaf Spot", 
        "english_name": "Maize Gray Leaf Spot",
        "english_symptoms": "Long rectangular brown spots on leaves",
        "english_treatment": "Apply propiconazole fungicide, remove infected leaves",
        "english_prevention": "Seed treatment, crop rotation with non-host plants",
        "nepali_name": "मकैको खैरो पात दाग",
        "gurung_name": "मकैको खैरो दाग",
        "magar_name": "मकैको खैरो रोग",
        "symptoms": "पातमा लामो खैरो दागहरू",
        "treatment": "प्रोपिकोनाजोल छर्कन, संक्रमित पात हटाउन",
        "severity": "medium",
        "prevention": "बीजको उपचार, फसल चक्र"
    },
    "Corn_(maize)___Common_rust": {
        "crop": "maize",
        "disease": "Common Rust",
        "nepali_name": "मकैको सामान्य खिया रोग", 
        "gurung_name": "मकैको खिया",
        "magar_name": "मकैको रातो दाग",
        "symptoms": "पातमा रातो-खैरो खिया जस्तो दाग",
        "treatment": "प्रोपिकोनाजोल वा टेबुकोनाजोल",
        "severity": "medium",
        "prevention": "प्रतिरोधी किस्म, समयमै रोपन"
    },
    "Corn_(maize)___Northern_Leaf_Blight": {
        "crop": "maize",
        "disease": "Northern Leaf Blight",
        "nepali_name": "मकैको उत्तरी पात दाग",
        "gurung_name": "मकैको उत्तरी रोग",
        "magar_name": "मकैको लामो दाग",
        "symptoms": "पातमा लामो अण्डाकार खैरो दाग",
        "treatment": "मान्कोजेब वा कप्पर आधारित ढुसी",
        "severity": "high", 
        "prevention": "फसल चक्र, प्रतिरोधी किस्म"
    },
    "Corn_(maize)___healthy": {
        "crop": "maize",
        "disease": "Healthy",
        "nepali_name": "स्वस्थ मकै",
        "gurung_name": "निरोगी मकै",
        "magar_name": "राम्रो मकै", 
        "symptoms": "हरियो स्वस्थ पातहरू",
        "treatment": "कुनै उपचार आवश्यक छैन",
        "severity": "none",
        "prevention": "नियमित हेरचाह जारी राख्न"
    },
    
    # Rice diseases (very important for Nepal)
    "Rice___Brown_spot": {
        "crop": "rice",
        "disease": "Brown Spot",
        "nepali_name": "धानको खैरो दाग रोग",
        "gurung_name": "धानको खैरो दाग",
        "magar_name": "धानको भुरो दाग",
        "symptoms": "पातमा साना खैरो दागहरू", 
        "treatment": "कार्बेन्डाजिम छर्कन, सिंचाइ व्यवस्थापन",
        "severity": "medium",
        "prevention": "राम्रो बीज, सन्तुलित मल"
    },
    "Rice___Leaf_blast": {
        "crop": "rice",
        "disease": "Leaf Blast",
        "nepali_name": "धानको पात ब्लास्ट रोग", 
        "gurung_name": "धानको पात रोग",
        "magar_name": "धानको पात खराबी",
        "symptoms": "पातमा अण्डाकार दाग, केन्द्रमा खैरो",
        "treatment": "ट्राइसाइक्लाजोल छर्कन, नाइट्रोजन कम गर्न",
        "severity": "high",
        "prevention": "प्रतिरोधी किस्म, सिंचाइ व्यवस्थापन"
    },
    "Rice___Neck_blast": {
        "crop": "rice", 
        "disease": "Neck Blast",
        "nepali_name": "धानको घाँटी ब्लास्ट",
        "gurung_name": "धानको घाँटी रोग",
        "magar_name": "धानको घाँटी खराबी",
        "symptoms": "बालीको घाँटीमा कालो दाग",
        "treatment": "ट्राइसाइक्लाजोल तुरुन्त छर्कन",
        "severity": "very_high",
        "prevention": "फूल लाग्दा सावधानी, हावाको चलाचल"
    },
    "Rice___healthy": {
        "crop": "rice",
        "disease": "Healthy", 
        "nepali_name": "स्वस्थ धान",
        "gurung_name": "निरोगी धान",
        "magar_name": "राम्रो धान",
        "symptoms": "हरियो स्वस्थ पातहरू",
        "treatment": "कुनै उपचार आवश्यक छैन", 
        "severity": "none",
        "prevention": "नियमित हेरचाह जारी राख्न"
    },
    
    # Tomato diseases (Spanish/Bell Pepper similar diseases)
    "Tomato___Early_blight": {
        "crop": "tomato",
        "disease": "Early Blight", 
        "nepali_name": "गोलभेडाको प्रारम्भिक दाग",
        "gurung_name": "गोलभेडाको सुरुका दाग",
        "magar_name": "गोलभेडाको पहिलो दाग",
        "symptoms": "पातमा गोलाकार खैरो दाग",
        "treatment": "कप्पर सल्फेट वा मान्कोजेब",
        "severity": "medium",
        "prevention": "हावाको चलाचल, पानी पातमा नपार्न"
    },
    "Tomato___Late_blight": {
        "crop": "tomato",
        "disease": "Late Blight",
        "nepali_name": "गोलभेडाको ढिलो दाग रोग",
        "gurung_name": "गोलभेडाको पछिल्लो दाग", 
        "magar_name": "गोलभेडाको अन्तिम दाग",
        "symptoms": "पातमा कालो दाग, सेतो रुवा",
        "treatment": "मेटालाक्सिल, संक्रमित भाग हटाउन",
        "severity": "high",
        "prevention": "नमी नियन्त्रण, फसल चक्र"
    },
    "Tomato___Bacterial_spot": {
        "crop": "tomato",
        "disease": "Bacterial Spot",
        "nepali_name": "गोलभेडाको ब्याक्टेरिया दाग",
        "gurung_name": "गोलभेडाको जिवाणु रोग",
        "magar_name": "गोलभेडाको सानो दाग",
        "symptoms": "पातमा साना कालो दागहरू",
        "treatment": "कप्पर हाइड्रोक्साइड छर्कन",
        "severity": "medium", 
        "prevention": "सफा बीज, पानी व्यवस्थापन"
    },
    "Tomato___healthy": {
        "crop": "tomato",
        "disease": "Healthy",
        "nepali_name": "स्वस्थ गोलभेडा",
        "gurung_name": "निरोगी गोलभेडा",
        "magar_name": "राम्रो गोलभेडा",
        "symptoms": "हरियो स्वस्थ पातहरू",
        "treatment": "कुनै उपचार आवश्यक छैन",
        "severity": "none", 
        "prevention": "नियमित हेरचाह जारी राख्न"
    },
    
    # Pepper diseases (Spanish pepper)
    "Pepper,_bell___Bacterial_spot": {
        "crop": "spanish_pepper",
        "disease": "Bacterial Spot",
        "nepali_name": "खुर्सानीको ब्याक्टेरिया दाग",
        "gurung_name": "खुर्सानीको जिवाणु रोग", 
        "magar_name": "खुर्सानीको सानो दाग",
        "symptoms": "पातमा साना कालो दागहरू, फलमा दाग",
        "treatment": "कप्पर आधारित ढुसी छर्कन",
        "severity": "medium",
        "prevention": "सफा बीज, हावाको चलाचल"
    },
    "Pepper,_bell___healthy": {
        "crop": "spanish_pepper", 
        "disease": "Healthy",
        "nepali_name": "स्वस्थ खुर्सानी",
        "gurung_name": "निरोगी खुर्सानी",
        "magar_name": "राम्रो खुर्सानी",
        "symptoms": "हरियो स्वस्थ पातहरू",
        "treatment": "कुनै उपचार आवश्यक छैन",
        "severity": "none",
        "prevention": "नियमित हेरचाह जारी राख्न"
    }
}

def download_dataset():
    """Download PlantVillage dataset"""
    print("Downloading PlantVillage dataset...")
    
    # For this demo, we'll create the directory structure
    # In production, you would download from the actual repository
    dataset_dir = Path("models/plantvillage_dataset")
    dataset_dir.mkdir(parents=True, exist_ok=True)
    
    # Create directory structure
    for crop in ["color", "grayscale", "segmented"]:
        crop_dir = dataset_dir / "raw" / crop
        crop_dir.mkdir(parents=True, exist_ok=True)
        
        # Create disease class directories
        for disease_class in DISEASE_CLASSES.keys():
            disease_dir = crop_dir / disease_class
            disease_dir.mkdir(parents=True, exist_ok=True)
    
    # Save disease classes information
    with open(dataset_dir / "disease_classes.json", "w", encoding='utf-8') as f:
        json.dump(DISEASE_CLASSES, f, ensure_ascii=False, indent=2)
    
    # Save dataset info
    with open(dataset_dir / "dataset_info.json", "w", encoding='utf-8') as f:
        json.dump(DATASET_INFO, f, ensure_ascii=False, indent=2)
    
    print(f"Dataset structure created at: {dataset_dir}")
    return dataset_dir

def get_disease_info(predicted_class, language="nepali"):
    """Get disease information in specified language"""
    if predicted_class not in DISEASE_CLASSES:
        return None
    
    disease_info = DISEASE_CLASSES[predicted_class].copy()
    
    # Select name based on language
    if language == "english":
        disease_info["name"] = disease_info.get("english_name", disease_info["nepali_name"])
        disease_info["symptoms"] = disease_info.get("english_symptoms", disease_info["symptoms"])
        disease_info["treatment"] = disease_info.get("english_treatment", disease_info["treatment"])
        disease_info["prevention"] = disease_info.get("english_prevention", disease_info["prevention"])
    elif language == "gurung":
        disease_info["name"] = disease_info["gurung_name"]
    elif language == "magar":
        disease_info["name"] = disease_info["magar_name"]
    else:
        disease_info["name"] = disease_info["nepali_name"]
    
    return disease_info

def get_supported_crops():
    """Get list of supported crops"""
    crops = set()
    for disease_class in DISEASE_CLASSES.values():
        crops.add(disease_class["crop"])
    return list(crops)

def get_diseases_for_crop(crop_name):
    """Get all diseases for a specific crop"""
    diseases = []
    for class_name, disease_info in DISEASE_CLASSES.items():
        if disease_info["crop"] == crop_name:
            diseases.append({
                "class_name": class_name,
                "disease": disease_info["disease"],
                "nepali_name": disease_info["nepali_name"],
                "severity": disease_info["severity"]
            })
    return diseases

if __name__ == "__main__":
    # Download and setup dataset
    dataset_path = download_dataset()
    
    print("\nSupported crops:")
    for crop in get_supported_crops():
        print(f"- {crop}")
    
    print(f"\nTotal disease classes: {len(DISEASE_CLASSES)}")
    
    # Example usage
    print("\nExample disease info:")
    rice_blast = get_disease_info("Rice___Leaf_blast", "nepali")
    if rice_blast:
        print(f"Disease: {rice_blast['name']}")
        print(f"Symptoms: {rice_blast['symptoms']}")
        print(f"Treatment: {rice_blast['treatment']}")
