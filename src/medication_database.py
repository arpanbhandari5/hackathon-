#!/usr/bin/env python3
"""
Medication Database for Agricultural Diseases
Provides specific medication names, dosages, and usage instructions
"""

from typing import Dict, List, Any

class MedicationDatabase:
    """Database of agricultural medications with detailed usage instructions"""
    
    def __init__(self):
        # Comprehensive medication database
        self.medications = {
            # Fungicides
            'mancozeb': {
                'name': 'Mancozeb',
                'nepali_name': 'म्यानकोजेब',
                'type': 'fungicide',
                'active_ingredient': 'Mancozeb 75% WP',
                'dosage': '2-3 grams per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 7-10 days',
                'safety_period': '15 days before harvest',
                'diseases': ['blast', 'brown_spot', 'leaf_blight', 'late_blight'],
                'crops': ['rice', 'tomato', 'potato', 'maize'],
                'brand_names': ['Dithane M-45', 'Saaf', 'Mancozeb 75%'],
                'price_range': 'NPR 80-120 per 100g',
                'availability': 'Available in most agricultural stores'
            },
            'copper_oxychloride': {
                'name': 'Copper Oxychloride',
                'nepali_name': 'कपर अक्सिक्लोराइड',
                'type': 'fungicide',
                'active_ingredient': 'Copper Oxychloride 50% WP',
                'dosage': '2.5-3 grams per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 7-14 days',
                'safety_period': '7 days before harvest',
                'diseases': ['bacterial_leaf_blight', 'blast', 'early_blight'],
                'crops': ['rice', 'tomato', 'potato'],
                'brand_names': ['Blitox', 'Fytolan', 'Copper Oxychloride 50%'],
                'price_range': 'NPR 60-90 per 100g',
                'availability': 'Widely available'
            },
            'propiconazole': {
                'name': 'Propiconazole',
                'nepali_name': 'प्रोपिकोनाजोल',
                'type': 'fungicide',
                'active_ingredient': 'Propiconazole 25% EC',
                'dosage': '1-2 ml per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 15-20 days',
                'safety_period': '30 days before harvest',
                'diseases': ['blast', 'rust', 'powdery_mildew'],
                'crops': ['rice', 'wheat', 'maize'],
                'brand_names': ['Tilt', 'Bumper', 'Propiconazole 25%'],
                'price_range': 'NPR 150-200 per 100ml',
                'availability': 'Available in agricultural stores'
            },
            'tricyclazole': {
                'name': 'Tricyclazole',
                'nepali_name': 'ट्राइसाइक्लाजोल',
                'type': 'fungicide',
                'active_ingredient': 'Tricyclazole 75% WP',
                'dosage': '0.6-1 gram per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 10-15 days',
                'safety_period': '21 days before harvest',
                'diseases': ['blast'],
                'crops': ['rice'],
                'brand_names': ['Beam', 'Tricyclazole 75%'],
                'price_range': 'NPR 200-300 per 100g',
                'availability': 'Available in rice-growing areas'
            },
            'streptomycin': {
                'name': 'Streptomycin',
                'nepali_name': 'स्ट्रेप्टोमाइसिन',
                'type': 'bactericide',
                'active_ingredient': 'Streptomycin Sulphate 90% + Tetracycline 10%',
                'dosage': '0.5-1 gram per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 7-10 days',
                'safety_period': '14 days before harvest',
                'diseases': ['bacterial_leaf_blight', 'bacterial_wilt'],
                'crops': ['rice', 'tomato', 'potato'],
                'brand_names': ['Streptocycline', 'Agrimycin'],
                'price_range': 'NPR 40-60 per 10g',
                'availability': 'Available in most stores'
            },
            'carbendazim': {
                'name': 'Carbendazim',
                'nepali_name': 'कार्बेन्डाजिम',
                'type': 'fungicide',
                'active_ingredient': 'Carbendazim 50% WP',
                'dosage': '1-2 grams per liter',
                'usage_method': 'Foliar spray or soil treatment',
                'application_frequency': 'Every 10-15 days',
                'safety_period': '14 days before harvest',
                'diseases': ['brown_spot', 'leaf_blight', 'smut'],
                'crops': ['rice', 'maize', 'millet'],
                'brand_names': ['Bavistin', 'Carbendazim 50%'],
                'price_range': 'NPR 100-150 per 100g',
                'availability': 'Widely available'
            }
        }
        
        # Organic alternatives
        self.organic_treatments = {
            'neem_oil': {
                'name': 'Neem Oil',
                'nepali_name': 'नीम तेल',
                'type': 'organic_fungicide',
                'active_ingredient': 'Azadirachtin',
                'dosage': '5-10 ml per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 5-7 days',
                'safety_period': '3 days before harvest',
                'diseases': ['fungal_diseases', 'bacterial_diseases'],
                'crops': ['all_crops'],
                'preparation': 'Mix with water and add few drops of soap',
                'price_range': 'NPR 200-300 per liter',
                'availability': 'Available everywhere'
            },
            'garlic_extract': {
                'name': 'Garlic Extract',
                'nepali_name': 'लसुन एक्सट्रयाक्ट',
                'type': 'organic_fungicide',
                'active_ingredient': 'Allicin',
                'dosage': '50-100 ml per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 3-5 days',
                'safety_period': '1 day before harvest',
                'diseases': ['fungal_diseases'],
                'crops': ['all_crops'],
                'preparation': 'Crush 100g garlic in 1L water, strain after 24 hours',
                'price_range': 'NPR 20-30 per treatment',
                'availability': 'Can be prepared at home'
            },
            'baking_soda': {
                'name': 'Baking Soda Solution',
                'nepali_name': 'बेकिंग सोडा घोल',
                'type': 'organic_fungicide',
                'active_ingredient': 'Sodium Bicarbonate',
                'dosage': '5-10 grams per liter',
                'usage_method': 'Foliar spray',
                'application_frequency': 'Every 7-10 days',
                'safety_period': '1 day before harvest',
                'diseases': ['powdery_mildew', 'fungal_diseases'],
                'crops': ['all_crops'],
                'preparation': 'Mix with water and add few drops of oil',
                'price_range': 'NPR 50-80 per kg',
                'availability': 'Available in general stores'
            }
        }
        
        # Disease-specific medication mapping
        self.disease_medications = {
            'blast': {
                'primary': ['tricyclazole', 'propiconazole'],
                'secondary': ['mancozeb', 'copper_oxychloride'],
                'organic': ['neem_oil', 'garlic_extract']
            },
            'brown_spot': {
                'primary': ['mancozeb', 'carbendazim'],
                'secondary': ['copper_oxychloride'],
                'organic': ['neem_oil', 'baking_soda']
            },
            'bacterial_leaf_blight': {
                'primary': ['streptomycin', 'copper_oxychloride'],
                'secondary': ['mancozeb'],
                'organic': ['neem_oil', 'garlic_extract']
            },
            'leaf_blight': {
                'primary': ['mancozeb', 'carbendazim'],
                'secondary': ['copper_oxychloride'],
                'organic': ['neem_oil', 'baking_soda']
            },
            'late_blight': {
                'primary': ['mancozeb', 'copper_oxychloride'],
                'secondary': ['propiconazole'],
                'organic': ['neem_oil', 'garlic_extract']
            },
            'early_blight': {
                'primary': ['mancozeb', 'copper_oxychloride'],
                'secondary': ['carbendazim'],
                'organic': ['neem_oil', 'baking_soda']
            },
            'rust': {
                'primary': ['propiconazole', 'mancozeb'],
                'secondary': ['copper_oxychloride'],
                'organic': ['neem_oil', 'garlic_extract']
            },
            'bacterial_wilt': {
                'primary': ['streptomycin'],
                'secondary': ['copper_oxychloride'],
                'organic': ['neem_oil', 'garlic_extract']
            },
            'smut': {
                'primary': ['carbendazim'],
                'secondary': ['mancozeb'],
                'organic': ['neem_oil', 'baking_soda']
            },
            'downy_mildew': {
                'primary': ['mancozeb', 'copper_oxychloride'],
                'secondary': ['propiconazole'],
                'organic': ['neem_oil', 'baking_soda']
            }
        }
    
    def get_medication_for_disease(self, disease: str, preference: str = 'chemical') -> Dict[str, Any]:
        """Get medication recommendations for a specific disease"""
        if disease == 'healthy':
            return {
                'medications': [],
                'treatment_type': 'preventive',
                'recommendation': 'Continue current care practices'
            }
        
        if disease not in self.disease_medications:
            return {
                'medications': [],
                'treatment_type': 'unknown',
                'recommendation': 'Consult local agricultural extension officer'
            }
        
        disease_meds = self.disease_medications[disease]
        
        # Select medications based on preference
        if preference == 'organic':
            selected_meds = disease_meds.get('organic', [])
            med_db = self.organic_treatments
        else:
            selected_meds = disease_meds.get('primary', []) + disease_meds.get('secondary', [])
            med_db = self.medications
        
        # Get detailed medication info
        detailed_meds = []
        for med_name in selected_meds[:3]:  # Limit to top 3 recommendations
            if med_name in med_db:
                med_info = med_db[med_name].copy()
                med_info['recommendation_priority'] = 'primary' if med_name in disease_meds.get('primary', []) else 'secondary'
                detailed_meds.append(med_info)
        
        return {
            'medications': detailed_meds,
            'treatment_type': preference,
            'disease': disease,
            'total_options': len(detailed_meds)
        }
    
    def get_usage_instructions(self, medication_name: str) -> Dict[str, Any]:
        """Get detailed usage instructions for a specific medication"""
        med_db = {**self.medications, **self.organic_treatments}
        
        if medication_name not in med_db:
            return {
                'error': 'Medication not found',
                'suggestion': 'Please consult local agricultural extension officer'
            }
        
        med_info = med_db[medication_name]
        
        return {
            'name': med_info['name'],
            'nepali_name': med_info['nepali_name'],
            'preparation_steps': self._get_preparation_steps(medication_name),
            'application_method': self._get_application_method(medication_name),
            'safety_instructions': self._get_safety_instructions(medication_name),
            'storage_instructions': self._get_storage_instructions(medication_name),
            'dosage': med_info['dosage'],
            'frequency': med_info['application_frequency'],
            'safety_period': med_info['safety_period']
        }
    
    def _get_preparation_steps(self, medication_name: str) -> List[str]:
        """Get step-by-step preparation instructions"""
        med_db = {**self.medications, **self.organic_treatments}
        med_info = med_db[medication_name]
        
        if med_info['type'] == 'organic_fungicide':
            if medication_name == 'neem_oil':
                return [
                    'Take clean water in spray tank',
                    'Add required amount of neem oil',
                    'Add 2-3 drops of liquid soap per liter',
                    'Mix thoroughly for 2-3 minutes',
                    'Strain if necessary',
                    'Use immediately after preparation'
                ]
            elif medication_name == 'garlic_extract':
                return [
                    'Crush 100g fresh garlic cloves',
                    'Add to 1 liter water',
                    'Let it soak for 24 hours',
                    'Strain the liquid',
                    'Add to spray tank',
                    'Use within 48 hours'
                ]
            elif medication_name == 'baking_soda':
                return [
                    'Take clean water in spray tank',
                    'Add required amount of baking soda',
                    'Add 1-2 drops of vegetable oil per liter',
                    'Mix thoroughly until dissolved',
                    'Test pH if possible (should be 7-8)',
                    'Use immediately'
                ]
        
        # Chemical medications
        return [
            'Wear protective gear (gloves, mask)',
            'Take clean water in spray tank',
            f'Measure exact amount: {med_info["dosage"]}',
            'Add chemical slowly while stirring',
            'Mix thoroughly for 3-5 minutes',
            'Check for complete dissolution',
            'Use immediately after preparation'
        ]
    
    def _get_application_method(self, medication_name: str) -> List[str]:
        """Get application method instructions"""
        return [
            'Apply during early morning (6-8 AM) or evening (4-6 PM)',
            'Avoid application during strong wind or rain',
            'Ensure complete coverage of leaves (both sides)',
            'Start spraying from bottom leaves upward',
            'Apply fine mist, avoid dripping',
            'Do not spray during flowering time for sensitive crops',
            'Clean spray equipment after use'
        ]
    
    def _get_safety_instructions(self, medication_name: str) -> List[str]:
        """Get safety instructions"""
        med_db = {**self.medications, **self.organic_treatments}
        med_info = med_db[medication_name]
        
        if med_info['type'] == 'organic_fungicide':
            return [
                'Generally safe for humans and animals',
                'Avoid contact with eyes',
                'Wash hands after application',
                'Do not inhale spray mist',
                'Store away from children',
                'Test on small area first'
            ]
        
        # Chemical medications
        return [
            'Wear protective clothing, gloves, and mask',
            'Avoid skin contact and inhalation',
            'Do not eat, drink, or smoke during application',
            'Wash hands and face thoroughly after use',
            'Change clothes after application',
            f'Wait {med_info["safety_period"]} before harvest',
            'Seek medical help if accidentally ingested',
            'Keep away from children and pets'
        ]
    
    def _get_storage_instructions(self, medication_name: str) -> List[str]:
        """Get storage instructions"""
        med_db = {**self.medications, **self.organic_treatments}
        med_info = med_db[medication_name]
        
        if med_info['type'] == 'organic_fungicide':
            return [
                'Store in cool, dry place',
                'Keep away from direct sunlight',
                'Use within recommended time',
                'Store in original container',
                'Label clearly with date of preparation'
            ]
        
        # Chemical medications
        return [
            'Store in original container only',
            'Keep in cool, dry, well-ventilated area',
            'Protect from direct sunlight and heat',
            'Keep away from food, feed, and water',
            'Lock away from children and animals',
            'Check expiry date regularly',
            'Do not store in damaged containers'
        ]

# Global instance
medication_db = MedicationDatabase()

def get_medication_database():
    """Get the global medication database instance"""
    return medication_db
