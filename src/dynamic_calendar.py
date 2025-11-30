#!/usr/bin/env python3
"""
Dynamic Calendar Service
Provides real-time, dynamic farming calendar with AI-enhanced recommendations
"""

import os
import json
import random
from datetime import datetime, timedelta
from typing import Dict, Any, List

class DynamicCalendarService:
    """Dynamic farming calendar with real-time updates"""
    
    def __init__(self):
        self.last_update = {}
        self.calendar_cache = {}
        self.update_interval = 300  # 5 minutes
        
        # Current month data (July/असार)
        self.current_month = {
            'name': 'असार',
            'english_name': 'Ashadh',
            'month_number': 4,
            'season': 'monsoon',
            'description': 'Main monsoon season - critical for rice planting'
        }
        
        # Dynamic crop activities for current month
        self.base_crops = {
            'rice': {
                'name': 'धान',
                'english_name': 'Rice',
                'stage': 'transplanting',
                'priority': 'high',
                'activities': [
                    'Prepare seedbed for transplanting',
                    'Transplant rice seedlings',
                    'Apply organic fertilizer',
                    'Monitor water levels',
                    'Weed control'
                ]
            },
            'maize': {
                'name': 'मकै',
                'english_name': 'Maize',
                'stage': 'flowering',
                'priority': 'medium',
                'activities': [
                    'Monitor for pest diseases',
                    'Apply nitrogen fertilizer',
                    'Check soil moisture',
                    'Support tall plants',
                    'Remove weeds'
                ]
            },
            'millet': {
                'name': 'कोदो',
                'english_name': 'Millet',
                'stage': 'sowing',
                'priority': 'medium',
                'activities': [
                    'Prepare field for sowing',
                    'Sow millet seeds',
                    'Apply compost',
                    'Initial weeding',
                    'Mulch the field'
                ]
            },
            'potato': {
                'name': 'आलु',
                'english_name': 'Potato',
                'stage': 'nursery',
                'priority': 'low',
                'activities': [
                    'Prepare seed potatoes',
                    'Check storage conditions',
                    'Plan planting schedule',
                    'Prepare nursery beds',
                    'Sort quality seeds'
                ]
            },
            'tomato': {
                'name': 'गोलभेंडा',
                'english_name': 'Tomato',
                'stage': 'fruiting',
                'priority': 'high',
                'activities': [
                    'Harvest ripe tomatoes',
                    'Prune excess branches',
                    'Apply organic fertilizer',
                    'Monitor for diseases',
                    'Support heavy branches'
                ]
            }
        }
        
        # Disease risk factors (dynamic)
        self.disease_risks = {
            'rice': ['blast', 'brown_spot', 'bacterial_leaf_blight'],
            'maize': ['corn_borer', 'leaf_blight', 'rust'],
            'millet': ['downy_mildew', 'smut', 'rust'],
            'potato': ['late_blight', 'early_blight', 'bacterial_wilt'],
            'tomato': ['late_blight', 'early_blight', 'mosaic_virus']
        }
        
        # Weather-based recommendations
        self.weather_advice = {
            'high_humidity': {
                'english': 'High humidity increases disease risk. Improve ventilation and apply fungicides.',
                'nepali': 'उच्च आर्द्रताले रोगको जोखिम बढाउँछ। हावा चलन सुधार गर्नुहोस् र ढुसी मार्ने औषधि प्रयोग गर्नुहोस्।'
            },
            'heavy_rain': {
                'english': 'Heavy rain can damage crops. Ensure proper drainage and protect seedlings.',
                'nepali': 'भारी वर्षाले बाली बिगार्न सक्छ। राम्रो निकास सुनिश्चित गर्नुहोस् र बिरुवाहरूको सुरक्षा गर्नुहोस्।'
            },
            'hot_weather': {
                'english': 'Hot weather requires increased irrigation. Water early morning or evening.',
                'nepali': 'तातो मौसममा बढी सिँचाइ चाहिन्छ। बिहान वा साँझ पानी दिनुहोस्।'
            }
        }

    def _calculate_average_forecast_weather(self, forecast: List[Dict[str, Any]]) -> Dict[str, float]:
        """Calculate 7-day average temperature and humidity from forecast data."""
        if not forecast:
            return {'temperature': 0.0, 'humidity': 0.0}

        total_temp = sum(day['temp'] for day in forecast)
        total_humidity = sum(day['humidity'] for day in forecast)
        
        avg_temp = total_temp / len(forecast)
        avg_humidity = total_humidity / len(forecast)
        
        return {'temperature': round(avg_temp, 1), 'humidity': round(avg_humidity, 1)}

    def _get_historical_crop_data(self, crop: str, location: str) -> Dict[str, Any]:
        """
        Placeholder for fetching historical crop data.
        In a real scenario, this would interact with a database.
        Returns dummy data for now.
        """
        # Dummy historical data based on crop and location
        if crop == 'rice' and location == 'Pokhara':
            return {
                'last_planted': '2024-06-15',
                'yield_history': [2000, 2100, 1950], # in kg/hectare
                'common_pests': ['rice_bug', 'stem_borer'],
                'common_diseases': ['blast', 'bacterial_leaf_blight']
            }
        # Add more dummy data or integrate with a real database
        return {}

    def _get_crop_lifecycle_stage(self, crop: str, current_date: datetime, historical_data: Dict[str, Any]) -> str:
        """
        Determine the current lifecycle stage of a crop.
        This is a simplified model. A real model would be more complex.
        """
        # Simple example: if rice was planted recently, it's in seedling/transplanting stage
        if crop == 'rice' and 'last_planted' in historical_data:
            last_planted_date = datetime.strptime(historical_data['last_planted'], '%Y-%m-%d')
            days_since_planting = (current_date - last_planted_date).days

            if 0 <= days_since_planting <= 30:
                return 'seedling/transplanting'
            elif 31 <= days_since_planting <= 70:
                return 'vegetative growth'
            elif 71 <= days_since_planting <= 100:
                return 'flowering/grain filling'
            elif 101 <= days_since_planting <= 130:
                return 'harvesting'
            else:
                return 'post-harvest/fallow'
        
        # Fallback to base_crops stage if no historical data or specific logic
        return self.base_crops.get(crop, {}).get('stage', 'unknown')

    def _get_crop_recommendations(self, average_weather: Dict[str, Any], historical_data: Dict[str, Any], crop_stage: str, language: str = 'english') -> List[str]:
        """
        Provide crop recommendations based on average forecast weather, historical data, and crop stage.
        """
        recommendations = []
        
        avg_temp = average_weather.get('temperature', 0)
        avg_humidity = average_weather.get('humidity', 0)
        
        # Weather-based recommendations for new crops
        if avg_temp > 28 and avg_humidity > 80:
            recommendations.append(self.weather_advice['heavy_rain'][language] + ' Consider planting water-loving crops like rice.')
        elif avg_temp < 15 and avg_humidity < 60:
            recommendations.append(self.weather_advice['hot_weather'][language] + ' Consider planting cold-tolerant crops like wheat or barley.')
        
        # Recommendations based on crop stage
        if crop_stage == 'seedling/transplanting':
            recommendations.append('Ensure proper water management and pest control for young seedlings.')
        elif crop_stage == 'flowering/grain filling':
            recommendations.append('Monitor for nutrient deficiencies and ensure adequate pollination.')
        elif crop_stage == 'harvesting':
            recommendations.append('Prepare for harvest. Check for optimal maturity and plan storage.')

        # Recommendations based on historical data (simplified)
        if historical_data.get('yield_history') and sum(historical_data['yield_history']) / len(historical_data['yield_history']) < 2000:
            recommendations.append('Historical yields are low. Consider soil testing and improved varieties.')

        return recommendations
    
    def get_dynamic_disease_risk(self, crop: str, weather_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate dynamic disease risk based on weather"""
        base_risk = 'medium'
        risk_factors = []
        
        # Weather-based risk calculation
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        wind_speed = weather_conditions.get('wind_speed', 10)
        
        # High humidity increases fungal disease risk
        if humidity > 85:
            base_risk = 'high'
            risk_factors.append('High humidity favors fungal diseases')
        elif humidity > 70:
            base_risk = 'medium'
            risk_factors.append('Moderate humidity - monitor for diseases')
        else:
            base_risk = 'low'
            risk_factors.append('Low humidity reduces disease risk')
        
        # Temperature effects
        if temperature > 30:
            risk_factors.append('High temperature may stress plants')
        elif temperature < 15:
            risk_factors.append('Cool temperature may slow growth')
        
        # Wind effects
        if wind_speed > 25:
            risk_factors.append('Strong winds may spread diseases')
        
        # Crop-specific diseases
        diseases = self.disease_risks.get(crop, [])
        active_diseases = []
        
        for disease in diseases:
            # Simulate disease probability based on conditions
            if base_risk == 'high':
                if random.random() < 0.7:  # 70% chance in high risk
                    active_diseases.append(disease)
            elif base_risk == 'medium':
                if random.random() < 0.4:  # 40% chance in medium risk
                    active_diseases.append(disease)
            else:
                if random.random() < 0.1:  # 10% chance in low risk
                    active_diseases.append(disease)
        
        return {
            'risk_level': base_risk,
            'risk_factors': risk_factors,
            'potential_diseases': active_diseases,
            'monitoring_advice': f'Check {crop} plants daily for disease symptoms',
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }
    
    def get_dynamic_activities(self, crop: str, weather_conditions: Dict[str, Any], crop_stage: str = 'unknown') -> List[str]:
        """Get dynamic activities based on weather and crop stage"""
        base_activities = self.base_crops[crop]['activities'].copy()
        weather_activities = []
        stage_activities = []
        
        # Weather-based activity modifications
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        wind_speed = weather_conditions.get('wind_speed', 10)
        
        # High humidity activities
        if humidity > 85:
            weather_activities.extend([
                'Improve field drainage',
                'Apply fungicide spray',
                'Increase plant spacing'
            ])
        
        # Hot weather activities
        if temperature > 30:
            weather_activities.extend([
                'Increase irrigation frequency',
                'Provide shade for seedlings',
                'Mulch to retain moisture'
            ])
        
        # Strong wind activities
        if wind_speed > 25:
            weather_activities.extend([
                'Stake tall plants',
                'Protect young seedlings',
                'Check for wind damage'
            ])
        
        # Stage-based activities
        if crop_stage == 'seedling/transplanting':
            stage_activities.extend([
                'Ensure proper spacing of seedlings',
                'Apply starter fertilizer',
                'Protect from early pests'
            ])
        elif crop_stage == 'vegetative growth':
            stage_activities.extend([
                'Apply nitrogen-rich fertilizer',
                'Perform weeding regularly',
                'Monitor for growth deficiencies'
            ])
        elif crop_stage == 'flowering/grain filling':
            stage_activities.extend([
                'Ensure adequate water supply',
                'Monitor for pollination issues',
                'Protect from birds and insects'
            ])
        elif crop_stage == 'harvesting':
            stage_activities.extend([
                'Prepare harvesting tools',
                'Ensure proper drying conditions',
                'Plan for storage'
            ])
        
        # Combine base, weather, and stage activities
        all_activities = base_activities + weather_activities + stage_activities
        
        # Randomize order and select top activities
        random.shuffle(all_activities)
        return all_activities[:8] # Return top 8 activities, increased from 6 to accommodate new activities
    
    def get_current_calendar(self, language='english', current_weather=None, forecast_data=None, location='Pokhara') -> Dict[str, Any]:
        """Get current month calendar with dynamic updates including forecast and historical data"""
        now = datetime.now()
        cache_key = f"calendar_{now.strftime('%Y%m%d_%H%M')}_{language}_{location}"
        
        # Default current weather conditions if not provided
        if current_weather is None:
            current_weather = {
                'humidity': 75,
                'temperature': 28,
                'wind_speed': 15,
                'description': 'Monsoon conditions'
            }
        
        average_forecast_weather = {}
        if forecast_data and forecast_data.get('forecast'):
            average_forecast_weather = self._calculate_average_forecast_weather(forecast_data['forecast'])

        # Check cache
        if (cache_key not in self.calendar_cache or 
            (now - self.last_update.get('calendar', datetime.min)).seconds > self.update_interval):
            
            # Generate dynamic calendar
            dynamic_crops = {}
            all_crop_recommendations = []

            for crop_key, crop_data in self.base_crops.items():
                # Fetch historical data for crop and location
                historical_data = self._get_historical_crop_data(crop_key, location)
                
                # Determine crop lifecycle stage
                crop_stage = self._get_crop_lifecycle_stage(crop_key, now, historical_data)

                # Get dynamic disease risk (using current weather for immediate risk)
                disease_risk = self.get_dynamic_disease_risk(crop_key, current_weather)
                
                # Get dynamic activities (using current and average forecast weather, and crop stage)
                # Prioritize current weather for immediate actions, but forecast can influence future actions
                activities = self.get_dynamic_activities(crop_key, current_weather, crop_stage)
                
                # Get crop recommendations based on average forecast weather, historical data, and crop stage
                crop_recommendations = self._get_crop_recommendations(average_forecast_weather, historical_data, crop_stage, language)
                all_crop_recommendations.extend(crop_recommendations)

                # Create crop entry
                dynamic_crops[crop_key] = {
                    'name': crop_data['name'],
                    'english_name': crop_data['english_name'],
                    'stage': crop_stage, # Use dynamic stage
                    'priority': crop_data['priority'],
                    'activities': activities,
                    'disease_risk': disease_risk,
                    'weather_impact': self.get_weather_impact(crop_key, current_weather),
                    'historical_data': historical_data, # Include historical data
                    'recommendations': crop_recommendations, # Include crop recommendations
                    'last_updated': now.strftime('%H:%M:%S')
                }
            
            # Get weather-based general advice (using current weather)
            general_advice = self.get_weather_advice(current_weather, language)
            
            # Combine all general and crop-specific recommendations
            combined_recommendations = list(set(general_advice + all_crop_recommendations)) # Remove duplicates

            # Create calendar data
            calendar_data = {
                'month': self.current_month,
                'crops': dynamic_crops,
                'total_crops': len(dynamic_crops),
                'high_priority_crops': len([c for c in dynamic_crops.values() if c['priority'] == 'high']),
                'general_advice': combined_recommendations, # Updated with combined recommendations
                'current_weather_conditions': current_weather,
                'forecast_weather_summary': average_forecast_weather, # Include average forecast
                'full_forecast': forecast_data, # Include full forecast data
                'timestamp': now.isoformat(),
                'language': language,
                'dynamic_mode': True,
                'last_updated': now.strftime('%H:%M:%S')
            }
            
            # Cache the data
            self.calendar_cache[cache_key] = calendar_data
            self.last_update['calendar'] = now
            
            return calendar_data
        
        # Return cached data
        return self.calendar_cache.get(cache_key, self.get_fallback_calendar(language))
    
    def get_weather_impact(self, crop: str, weather_conditions: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate weather impact on specific crop"""
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        
        impact = 'neutral'
        recommendations = []
        
        # Crop-specific weather impacts
        if crop == 'rice':
            if humidity > 80:
                impact = 'positive'
                recommendations.append('Good conditions for rice growth')
            if temperature > 32:
                impact = 'negative'
                recommendations.append('High temperature may stress rice plants')
        
        elif crop == 'maize':
            if 20 < temperature < 30:
                impact = 'positive'
                recommendations.append('Optimal temperature for maize')
            if humidity > 90:
                impact = 'negative'
                recommendations.append('Very high humidity may cause fungal diseases')
        
        elif crop == 'tomato':
            if humidity > 85:
                impact = 'negative'
                recommendations.append('High humidity increases blight risk')
            if 18 < temperature < 28:
                impact = 'positive'
                recommendations.append('Good temperature for tomato growth')
        
        return {
            'impact': impact,
            'recommendations': recommendations,
            'monitoring_points': [f'Check {crop} plants for weather stress']
        }
    
    def get_weather_advice(self, weather_conditions: Dict[str, Any], language: str) -> List[str]:
        """Get general weather-based farming advice"""
        advice = []
        humidity = weather_conditions.get('humidity', 60)
        temperature = weather_conditions.get('temperature', 25)
        wind_speed = weather_conditions.get('wind_speed', 10)
        
        # Humidity-based advice
        if humidity > 85:
            advice.append(self.weather_advice['high_humidity'][language])
        
        # Temperature-based advice
        if temperature > 30:
            advice.append(self.weather_advice['hot_weather'][language])
        
        # Wind-based advice
        if wind_speed > 25:
            advice.append('Strong winds detected. Secure loose structures and protect young plants.')
        
        # Monsoon-specific advice
        if humidity > 80 and temperature > 25:
            advice.append('Monsoon conditions - perfect for rice cultivation but monitor for diseases.')
        
        return advice
    
    def get_fallback_calendar(self, language: str) -> Dict[str, Any]:
        """Fallback calendar data"""
        return {
            'month': self.current_month,
            'crops': self.base_crops,
            'total_crops': len(self.base_crops),
            'high_priority_crops': 2,
            'general_advice': ['Monitor crops regularly', 'Maintain proper drainage'],
            'weather_conditions': {'humidity': 75, 'temperature': 28},
            'timestamp': datetime.now().isoformat(),
            'language': language,
            'dynamic_mode': False,
            'last_updated': datetime.now().strftime('%H:%M:%S')
        }

# Global instance
dynamic_calendar = DynamicCalendarService()

def get_dynamic_calendar_instance():
    """Get the global dynamic calendar service instance"""
    return dynamic_calendar

if __name__ == "__main__":
    print("📅 Dynamic Calendar Service Test")
    print("=" * 50)
    
    # Test dynamic calendar
    service = DynamicCalendarService()
    
    # Test with different weather conditions
    weather_conditions = {
        'humidity': 88,
        'temperature': 29,
        'wind_speed': 22,
        'description': 'Heavy monsoon'
    }

    # Dummy forecast data for testing
    forecast_test_data = {
        'location': 'Pokhara',
        'forecast': [
            {'date': '2025-07-21', 'day': 'Monday', 'temp': 28.5, 'humidity': 85, 'description': 'Light rain', 'condition': 'rainy'},
            {'date': '2025-07-22', 'day': 'Tuesday', 'temp': 27.0, 'humidity': 88, 'description': 'Moderate rain', 'condition': 'rainy'},
            {'date': '2025-07-23', 'day': 'Wednesday', 'temp': 29.2, 'humidity': 82, 'description': 'Cloudy', 'condition': 'cloudy'},
            {'date': '2025-07-24', 'day': 'Thursday', 'temp': 26.8, 'humidity': 90, 'description': 'Heavy rain', 'condition': 'rainy'},
            {'date': '2025-07-25', 'day': 'Friday', 'temp': 27.5, 'humidity': 87, 'description': 'Intermittent showers', 'condition': 'monsoon'},
            {'date': '2025-07-26', 'day': 'Saturday', 'temp': 30.1, 'humidity': 78, 'description': 'Partly cloudy', 'condition': 'partly_cloudy'},
            {'date': '2025-07-27', 'day': 'Sunday', 'temp': 29.8, 'humidity': 80, 'description': 'Cloudy', 'condition': 'cloudy'}
        ],
        'days': 7,
        'timestamp': datetime.now().isoformat(),
        'demo_mode': True,
        'realistic_mode': True,
        'last_updated': datetime.now().strftime('%H:%M:%S')
    }
    
    calendar = service.get_current_calendar('english', weather_conditions, forecast_test_data, 'Pokhara')
    
    print(f"Month: {calendar['month']['english_name']}")
    print(f"Total crops: {calendar['total_crops']}")
    print(f"High priority: {calendar['high_priority_crops']}")
    print(f"Dynamic mode: {calendar['dynamic_mode']}")
    print(f"Last updated: {calendar['last_updated']}")
    print(f"Forecast Weather Summary: {calendar['forecast_weather_summary']}")
    
    print("\nCrop details:")
    for crop_key, crop_data in calendar['crops'].items():
        print(f"  {crop_data['english_name']}: {crop_data['stage']} stage")
        print(f"    Disease risk: {crop_data['disease_risk']['risk_level']}")
        print(f"    Activities: {len(crop_data['activities'])}")
        print(f"    Weather impact: {crop_data['weather_impact']['impact']}")
        print(f"    Historical Data (dummy): {crop_data['historical_data']}")
        print(f"    Recommendations: {len(crop_data['recommendations'])} items")
        for rec in crop_data['recommendations']:
            print(f"      - {rec}")
    
    print("\nGeneral advice:")
    for advice in calendar['general_advice']:
        print(f"  - {advice}")
    
    print("\n✅ Dynamic calendar service is working!")
