#!/usr/bin/env python3
"""
Climate Change Adaptation Service for AgriSathi
Specialized for Gandaki Province with altitude-based adjustments and traditional calendar updates
"""

import os
import sys
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass
import numpy as np
import requests
from pathlib import Path

# Add project path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

try:
    from src.weather_service import WeatherService
    from src.calendar_service import NepaliCalendarService
    AGRISATHI_SERVICES_AVAILABLE = True
except ImportError:
    AGRISATHI_SERVICES_AVAILABLE = False

@dataclass
class ClimatePattern:
    """Long-term climate pattern data"""
    location: Dict[str, Any]
    year: int
    temperature_data: Dict[str, float]  # Monthly averages
    precipitation_data: Dict[str, float]  # Monthly totals (mm)
    humidity_data: Dict[str, float]  # Monthly averages
    extreme_events: List[Dict[str, Any]]
    monsoon_timing: Dict[str, datetime]
    drought_periods: List[Tuple[datetime, datetime]]

@dataclass
class AdaptationStrategy:
    """Climate adaptation strategy for specific crop and location"""
    crop_type: str
    location: Dict[str, Any]
    altitude_zone: str
    strategy_name: str
    description: Dict[str, str]  # Multilingual
    implementation_steps: List[Dict[str, str]]
    expected_benefits: Dict[str, Any]
    cost_estimate: float
    timeline: str
    success_indicators: List[str]

class GandakiClimateAdaptationService:
    """Comprehensive climate adaptation service for Gandaki Province farming"""
    
    def __init__(self, data_dir: str = "data/climate/"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        # Gandaki Province geography and climate zones
        self.gandaki_districts = {
            'Gorkha': {
                'headquarters': {'lat': 28.0000, 'lon': 84.6167, 'elevation': 1000},
                'climate_zone': 'subtropical_temperate',
                'major_crops': ['rice', 'maize', 'wheat', 'millet', 'potato'],
                'traditional_varieties': {
                    'rice': ['Anadi', 'Pokhreli Jhinuwa', 'Machhapuchhre-3'],
                    'maize': ['Local Yellow', 'Arun-6', 'Manakamana-3']
                }
            },
            'Lamjung': {
                'headquarters': {'lat': 28.2333, 'lon': 84.3833, 'elevation': 850},
                'climate_zone': 'subtropical',
                'major_crops': ['rice', 'maize', 'wheat', 'potato', 'vegetable'],
                'traditional_varieties': {
                    'rice': ['Pokhreli Jhinuwa', 'Machhapuchhre-3'],
                    'maize': ['Lamjung Local', 'Arun-6']
                }
            },
            'Tanahun': {
                'headquarters': {'lat': 27.9167, 'lon': 84.2500, 'elevation': 450},
                'climate_zone': 'subtropical',
                'major_crops': ['rice', 'maize', 'wheat', 'sugarcane', 'citrus'],
                'traditional_varieties': {
                    'rice': ['Tarahara-1', 'Pokhreli Jhinuwa'],
                    'maize': ['Tanahun Local', 'Arun-2']
                }
            },
            'Syangja': {
                'headquarters': {'lat': 28.0833, 'lon': 83.8667, 'elevation': 900},
                'climate_zone': 'subtropical_temperate',
                'major_crops': ['rice', 'maize', 'wheat', 'potato', 'orange'],
                'traditional_varieties': {
                    'rice': ['Syangja Local', 'Pokhreli Jhinuwa'],
                    'maize': ['Hill Maize', 'Manakamana-1']
                }
            },
            'Kaski': {
                'headquarters': {'lat': 28.2167, 'lon': 83.9833, 'elevation': 827},
                'climate_zone': 'subtropical',
                'major_crops': ['rice', 'maize', 'wheat', 'vegetable', 'citrus'],
                'traditional_varieties': {
                    'rice': ['Pokhreli Jhinuwa', 'Machhapuchhre-3', 'Hardinath-3'],
                    'maize': ['Pokhara Local', 'Arun-6']
                }
            },
            'Parbat': {
                'headquarters': {'lat': 28.2167, 'lon': 83.6833, 'elevation': 1200},
                'climate_zone': 'temperate',
                'major_crops': ['maize', 'wheat', 'potato', 'barley', 'buckwheat'],
                'traditional_varieties': {
                    'maize': ['Hill Maize', 'Manakamana-1'],
                    'potato': ['Local Red', 'Khumal White']
                }
            },
            'Baglung': {
                'headquarters': {'lat': 28.2667, 'lon': 83.5833, 'elevation': 980},
                'climate_zone': 'subtropical_temperate',
                'major_crops': ['maize', 'wheat', 'potato', 'buckwheat', 'barley'],
                'traditional_varieties': {
                    'maize': ['Baglung Local', 'Hill Maize'],
                    'potato': ['Local varieties', 'Khumal Red']
                }
            },
            'Myagdi': {
                'headquarters': {'lat': 28.6000, 'lon': 83.5500, 'elevation': 1200},
                'climate_zone': 'temperate',
                'major_crops': ['potato', 'buckwheat', 'barley', 'apple', 'vegetables'],
                'traditional_varieties': {
                    'potato': ['Local varieties', 'Hill potato'],
                    'buckwheat': ['Local Black', 'Local White']
                }
            },
            'Mustang': {
                'headquarters': {'lat': 28.7833, 'lon': 83.7833, 'elevation': 2800},
                'climate_zone': 'cold_arid',
                'major_crops': ['barley', 'buckwheat', 'potato', 'apple', 'apricot'],
                'traditional_varieties': {
                    'barley': ['Mustang Black', 'Local Six-row'],
                    'buckwheat': ['Tartary buckwheat', 'Local varieties']
                }
            },
            'Manang': {
                'headquarters': {'lat': 28.6667, 'lon': 84.0167, 'elevation': 3500},
                'climate_zone': 'alpine',
                'major_crops': ['barley', 'buckwheat', 'potato', 'vegetables'],
                'traditional_varieties': {
                    'barley': ['High altitude barley', 'Six-row local'],
                    'potato': ['Cold-resistant varieties']
                }
            }
        }
        
        # Climate change projections for Gandaki Province (2024-2030)
        self.climate_projections = {
            'temperature': {
                'annual_increase_celsius': 0.04,  # Per year
                'seasonal_shifts': {
                    'winter': {'temperature_increase': 0.06, 'duration_decrease_days': 10},
                    'spring': {'onset_advance_days': 12, 'temperature_increase': 0.05},
                    'summer': {'temperature_increase': 0.08, 'duration_increase_days': 8},
                    'monsoon': {'onset_delay_days': 8, 'intensity_change': 0.15},
                    'autumn': {'duration_increase_days': 5, 'temperature_increase': 0.03}
                }
            },
            'precipitation': {
                'annual_change_percentage': -2.5,  # Decreasing
                'monsoon_changes': {
                    'intensity_increase_percentage': 12,
                    'duration_decrease_days': 15,
                    'unpredictability_increase': 25
                },
                'dry_season_extension_days': 20,
                'extreme_rainfall_frequency_increase': 40
            },
            'extreme_events': {
                'heatwave_frequency_multiplier': 2.5,
                'drought_frequency_multiplier': 1.8,
                'flood_frequency_multiplier': 1.6,
                'hailstorm_frequency_multiplier': 1.4
            }
        }
        
        # Traditional calendar updates based on climate change
        self.updated_traditional_calendar = {
            'rice': {
                'valley': {
                    'nursery_preparation': 'Falgun 15-30 (Feb-Mar) → Falgun 1-15 (earlier)',
                    'transplanting': 'Ashar 15-30 (Jun-Jul) → Ashar 1-15 (earlier)',
                    'harvesting': 'Kartik 15-30 (Oct-Nov) → Kartik 1-15 (earlier)'
                },
                'mid_hills': {
                    'nursery_preparation': 'Chaitra 1-15 (Mar-Apr) → Falgun 15-30 (earlier)',
                    'transplanting': 'Bhadra 1-15 (Aug-Sep) → Shrawan 15-30 (earlier)',
                    'harvesting': 'Mangsir 1-15 (Nov-Dec) → Kartik 15-30 (earlier)'
                }
            },
            'maize': {
                'valley': {
                    'sowing': 'Chaitra 15-30 (Mar-Apr) → Chaitra 1-15 (earlier)',
                    'harvesting': 'Shrawan 15-30 (Jul-Aug) → Shrawan 1-15 (earlier)'
                },
                'mid_hills': {
                    'sowing': 'Baishakh 1-15 (Apr-May) → Chaitra 15-30 (earlier)',
                    'harvesting': 'Bhadra 1-15 (Aug-Sep) → Shrawan 15-30 (earlier)'
                }
            },
            'wheat': {
                'valley': {
                    'sowing': 'Kartik 15-30 (Oct-Nov) → Kartik 1-15 (earlier)',
                    'harvesting': 'Chaitra 15-30 (Mar-Apr) → Chaitra 1-15 (earlier)'
                },
                'hills': {
                    'sowing': 'Kartik 1-15 (Oct-Nov) → Asoj 15-30 (earlier)',
                    'harvesting': 'Baishakh 1-15 (Apr-May) → Chaitra 15-30 (earlier)'
                }
            }
        }
        
        # Initialize services
        if AGRISATHI_SERVICES_AVAILABLE:
            self.weather_service = WeatherService()
            self.calendar_service = NepaliCalendarService()
        
        # Load historical climate data
        self._load_historical_climate_data()
        
        print("🌡️ Gandaki Climate Adaptation Service initialized")
        
    def analyze_long_term_climate_trends(self, location: Dict[str, Any], years: int = 3) -> Dict[str, Any]:
        """Analyze 2-3 year climate pattern changes for location"""
        
        district = location.get('district', 'Kaski')
        elevation = location.get('elevation', 827)
        
        # Get historical climate data
        historical_data = self._get_historical_climate_data(district, years)
        
        # Analyze temperature trends
        temperature_analysis = self._analyze_temperature_trends(historical_data, years)
        
        # Analyze precipitation patterns
        precipitation_analysis = self._analyze_precipitation_trends(historical_data, years)
        
        # Analyze extreme events
        extreme_events_analysis = self._analyze_extreme_events(historical_data, years)
        
        # Calculate trend indicators
        trend_indicators = {
            'warming_rate_celsius_per_year': temperature_analysis['annual_increase_rate'],
            'precipitation_change_percentage_per_year': precipitation_analysis['annual_change_rate'],
            'extreme_events_frequency_change': extreme_events_analysis['frequency_multiplier'],
            'monsoon_timing_shift_days': precipitation_analysis['monsoon_shift_days'],
            'dry_season_extension_days': precipitation_analysis['dry_season_extension']
        }
        
        # Risk assessment
        risk_level = self._calculate_climate_risk_level(trend_indicators, elevation)
        
        return {
            'location': location,
            'analysis_period_years': years,
            'temperature_trends': temperature_analysis,
            'precipitation_trends': precipitation_analysis,
            'extreme_events_trends': extreme_events_analysis,
            'trend_indicators': trend_indicators,
            'risk_assessment': risk_level,
            'confidence_level': self._calculate_analysis_confidence(historical_data, years),
            'last_updated': datetime.now().isoformat()
        }
    
    def get_climate_adapted_varieties(self, crop_type: str, location: Dict[str, Any], 
                                    future_projection_years: int = 5) -> List[Dict[str, Any]]:
        """Get climate-adapted crop varieties with future climate projections"""
        
        district = location.get('district', 'Kaski')
        elevation = location.get('elevation', 827)
        
        # Get current climate trends
        climate_trends = self.analyze_long_term_climate_trends(location, years=3)
        
        # Project future climate conditions
        future_climate = self._project_future_climate(climate_trends, future_projection_years)
        
        # Get variety database for district and crop
        district_varieties = self.gandaki_districts[district]['traditional_varieties'].get(crop_type, [])
        
        # Enhanced variety recommendations with climate adaptations
        adapted_varieties = []
        
        # Temperature-adapted varieties
        if future_climate['temperature_increase'] > 1.5:  # Significant warming
            adapted_varieties.extend(self._get_heat_tolerant_varieties(crop_type, elevation))
        
        # Drought-adapted varieties
        if future_climate['precipitation_decrease'] > 10:  # Significant drying
            adapted_varieties.extend(self._get_drought_tolerant_varieties(crop_type, elevation))
        
        # Flood/excess moisture adapted varieties
        if future_climate['extreme_precipitation_increase'] > 15:
            adapted_varieties.extend(self._get_flood_tolerant_varieties(crop_type, elevation))
        
        # Short-duration varieties for unpredictable weather
        if future_climate['weather_unpredictability'] > 20:
            adapted_varieties.extend(self._get_short_duration_varieties(crop_type, elevation))
        
        # Add traditional varieties that are naturally adapted
        for variety_name in district_varieties:
            traditional_variety = self._get_traditional_variety_info(variety_name, crop_type, district)
            if traditional_variety:
                adapted_varieties.append(traditional_variety)
        
        # Remove duplicates and rank by suitability
        unique_varieties = self._deduplicate_and_rank_varieties(adapted_varieties, future_climate)
        
        return unique_varieties[:10]  # Top 10 recommendations
    
    def get_updated_planting_schedules(self, crop_type: str, location: Dict[str, Any]) -> Dict[str, Any]:
        """Get updated planting schedules adjusted for climate change"""
        
        district = location.get('district', 'Kaski')
        elevation = location.get('elevation', 827)
        
        # Determine altitude zone
        altitude_zone = self._get_altitude_zone(elevation)
        
        # Get climate trends
        climate_trends = self.analyze_long_term_climate_trends(location)
        
        # Get traditional schedule
        traditional_schedule = self.updated_traditional_calendar.get(crop_type, {}).get(altitude_zone, {})
        
        # Calculate climate adjustments
        temperature_adjustment = climate_trends['trend_indicators']['warming_rate_celsius_per_year'] * 5  # 5-year projection
        monsoon_shift = climate_trends['trend_indicators']['monsoon_timing_shift_days']
        
        # Adjust schedules based on climate change
        adjusted_schedule = {}
        
        for activity, timing in traditional_schedule.items():
            # Parse traditional timing and apply adjustments
            if temperature_adjustment > 1.0:  # Significant warming
                # Advance schedules by 10-15 days
                adjustment_note = f"Advanced by 10-15 days due to warming trend (+{temperature_adjustment:.1f}°C)"
            elif temperature_adjustment > 0.5:  # Moderate warming
                # Advance by 5-10 days
                adjustment_note = f"Advanced by 5-10 days due to moderate warming (+{temperature_adjustment:.1f}°C)"
            else:
                adjustment_note = "Minimal adjustment needed"
            
            adjusted_schedule[activity] = {
                'traditional_timing': timing,
                'climate_adjusted_timing': self._apply_timing_adjustment(timing, temperature_adjustment, monsoon_shift),
                'adjustment_note': adjustment_note,
                'confidence': 'high' if temperature_adjustment > 0.5 else 'medium'
            }
        
        # Add new climate-specific recommendations
        climate_specific_activities = self._get_climate_specific_activities(crop_type, climate_trends)
        
        return {
            'crop_type': crop_type,
            'location': location,
            'altitude_zone': altitude_zone,
            'traditional_schedule': traditional_schedule,
            'climate_adjusted_schedule': adjusted_schedule,
            'climate_specific_activities': climate_specific_activities,
            'seasonal_shift_summary': {
                'temperature_change_5yr': temperature_adjustment,
                'monsoon_delay_days': monsoon_shift,
                'general_recommendation': self._get_general_timing_recommendation(temperature_adjustment, monsoon_shift)
            },
            'risk_mitigation': self._get_schedule_risk_mitigation(crop_type, climate_trends),
            'last_updated': datetime.now().isoformat()
        }
    
    def get_seasonal_shift_alerts(self, location: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate alerts for changing monsoon and seasonal patterns"""
        
        # Analyze recent seasonal patterns
        climate_trends = self.analyze_long_term_climate_trends(location)
        
        alerts = []
        
        # Monsoon timing alerts
        monsoon_shift = climate_trends['trend_indicators']['monsoon_timing_shift_days']
        if abs(monsoon_shift) > 7:  # Significant shift
            alerts.append({
                'type': 'monsoon_timing',
                'priority': 'high' if abs(monsoon_shift) > 14 else 'medium',
                'title': {
                    'nepali': 'मनसुन समय परिवर्तन चेतावनी',
                    'english': 'Monsoon Timing Change Alert'
                },
                'message': {
                    'nepali': f"मनसुन {abs(monsoon_shift)} दिन {'ढिलो' if monsoon_shift > 0 else 'छिटो'} आउँदैछ। बिउ रोप्ने समय मिलाउनुहोस्।",
                    'english': f"Monsoon is arriving {abs(monsoon_shift)} days {'later' if monsoon_shift > 0 else 'earlier'}. Adjust sowing schedules accordingly."
                },
                'recommended_actions': [
                    {
                        'nepali': 'पानी संचय गर्ने व्यवस्था मिलाउनुहोस्',
                        'english': 'Prepare water storage systems'
                    },
                    {
                        'nepali': 'छिटो पाक्ने किसिम छान्नुहोस्',
                        'english': 'Choose early maturing varieties'
                    }
                ],
                'affects_crops': ['rice', 'maize', 'potato'],
                'districts_affected': self._get_affected_districts(monsoon_shift)
            })
        
        # Temperature shift alerts
        warming_rate = climate_trends['trend_indicators']['warming_rate_celsius_per_year']
        if warming_rate > 0.05:  # Significant warming
            alerts.append({
                'type': 'temperature_increase',
                'priority': 'high' if warming_rate > 0.1 else 'medium',
                'title': {
                    'nepali': 'तापक्रम वृद्धि चेतावनी',
                    'english': 'Temperature Increase Alert'
                },
                'message': {
                    'nepali': f"तापक्रम वार्षिक {warming_rate:.2f}°C बढ्दै छ। तातो सहने किसिम चाहिन्छ।",
                    'english': f"Temperature increasing by {warming_rate:.2f}°C annually. Heat-tolerant varieties needed."
                },
                'recommended_actions': [
                    {
                        'nepali': 'तातो सहने किसिम छान्नुहोस्',
                        'english': 'Select heat-tolerant varieties'
                    },
                    {
                        'nepali': 'छायाँको व्यवस्था गर्नुहोस्',
                        'english': 'Provide shade protection'
                    },
                    {
                        'nepali': 'सिंचाइ बढाउनुहोस्',
                        'english': 'Increase irrigation frequency'
                    }
                ],
                'affects_crops': ['rice', 'wheat', 'potato', 'vegetables'],
                'altitude_zones_affected': ['valley', 'mid_hills']
            })
        
        # Precipitation pattern alerts
        precip_change = climate_trends['trend_indicators']['precipitation_change_percentage_per_year']
        if abs(precip_change) > 3:  # Significant change
            alerts.append({
                'type': 'precipitation_pattern',
                'priority': 'medium',
                'title': {
                    'nepali': 'वर्षा ढाँचा परिवर्तन',
                    'english': 'Precipitation Pattern Change'
                },
                'message': {
                    'nepali': f"वार्षिक वर्षा {abs(precip_change):.1f}% {'घट्दै' if precip_change < 0 else 'बढ्दै'} छ।",
                    'english': f"Annual precipitation {'decreasing' if precip_change < 0 else 'increasing'} by {abs(precip_change):.1f}%."
                },
                'recommended_actions': [
                    {
                        'nepali': 'पानी संरक्षण गर्नुहोस्' if precip_change < 0 else 'बाढी नियन्त्रण गर्नुहोस्',
                        'english': 'Implement water conservation' if precip_change < 0 else 'Implement flood control'
                    },
                    {
                        'nepali': 'सुख्खा सहने किसिम छान्नुहोस्' if precip_change < 0 else 'ड्रेनेजको व्यवस्था गर्नुहोस्',
                        'english': 'Choose drought-tolerant varieties' if precip_change < 0 else 'Improve drainage systems'
                    }
                ],
                'affects_crops': ['all'],
                'seasonal_impact': 'monsoon' if precip_change < 0 else 'all_seasons'
            })
        
        # Extreme events alerts
        extreme_events_increase = climate_trends['trend_indicators']['extreme_events_frequency_change']
        if extreme_events_increase > 1.3:  # 30% increase
            alerts.append({
                'type': 'extreme_events',
                'priority': 'high',
                'title': {
                    'nepali': 'चरम मौसमी घटना बृद्धि',
                    'english': 'Increased Extreme Weather Events'
                },
                'message': {
                    'nepali': f"चरम मौसमी घटनाहरू {(extreme_events_increase-1)*100:.0f}% बढेको छ।",
                    'english': f"Extreme weather events have increased by {(extreme_events_increase-1)*100:.0f}%."
                },
                'recommended_actions': [
                    {
                        'nepali': 'बीमा गर्नुहोस्',
                        'english': 'Get crop insurance'
                    },
                    {
                        'nepali': 'विविधता ल्याउनुहोस्',
                        'english': 'Diversify crops'
                    },
                    {
                        'nepali': 'पूर्व तयारी गर्नुहोस्',
                        'english': 'Prepare emergency measures'
                    }
                ],
                'event_types': ['hailstorm', 'drought', 'flood', 'heatwave'],
                'preparedness_level': 'high'
            })
        
        # Sort alerts by priority
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        alerts.sort(key=lambda x: priority_order.get(x['priority'], 2))
        
        return alerts
    
    def get_altitude_based_recommendations(self, crop_type: str, elevation: float, 
                                         district: str) -> Dict[str, Any]:
        """Get farming recommendations based on altitude for Gandaki Province"""
        
        altitude_zone = self._get_altitude_zone(elevation)
        
        # Get district-specific information
        district_info = self.gandaki_districts.get(district, self.gandaki_districts['Kaski'])
        
        # Altitude-specific adjustments
        altitude_adjustments = {
            'valley': {  # 200-800m
                'temperature_adjustment': 0,
                'growing_season_days': 0,
                'water_requirement_multiplier': 1.0,
                'frost_risk': 'low',
                'suitable_crops': ['rice', 'maize', 'wheat', 'sugarcane', 'citrus'],
                'special_considerations': [
                    'Good market access',
                    'Irrigation facilities available',
                    'Multiple cropping possible'
                ]
            },
            'mid_hills': {  # 800-2000m
                'temperature_adjustment': -5,  # 5°C cooler
                'growing_season_days': -15,
                'water_requirement_multiplier': 0.8,
                'frost_risk': 'medium',
                'suitable_crops': ['maize', 'wheat', 'potato', 'millet', 'barley'],
                'special_considerations': [
                    'Terraced farming suitable',
                    'Natural rainfall adequate',
                    'Temperature variations significant'
                ]
            },
            'high_hills': {  # 2000-3500m
                'temperature_adjustment': -12,  # 12°C cooler
                'growing_season_days': -30,
                'water_requirement_multiplier': 0.6,
                'frost_risk': 'high',
                'suitable_crops': ['potato', 'barley', 'buckwheat', 'vegetables'],
                'special_considerations': [
                    'Short growing season',
                    'Cold-resistant varieties needed',
                    'Frost protection required'
                ]
            },
            'alpine': {  # 3500m+
                'temperature_adjustment': -20,  # 20°C cooler
                'growing_season_days': -50,
                'water_requirement_multiplier': 0.4,
                'frost_risk': 'very_high',
                'suitable_crops': ['barley', 'buckwheat', 'high-altitude potato'],
                'special_considerations': [
                    'Very short growing season',
                    'Extreme cold adaptation needed',
                    'Limited crop options'
                ]
            }
        }
        
        zone_config = altitude_adjustments.get(altitude_zone, altitude_adjustments['mid_hills'])
        
        # Climate-adjusted recommendations
        climate_trends = self.analyze_long_term_climate_trends({'district': district, 'elevation': elevation})
        
        # Adjust recommendations based on climate change
        adjusted_config = self._adjust_for_climate_change(zone_config, climate_trends, elevation)
        
        return {
            'district': district,
            'elevation': elevation,
            'altitude_zone': altitude_zone,
            'climate_zone': district_info['climate_zone'],
            'base_recommendations': zone_config,
            'climate_adjusted_recommendations': adjusted_config,
            'recommended_varieties': self.get_climate_adapted_varieties(
                crop_type, {'district': district, 'elevation': elevation}
            ),
            'planting_schedule': self.get_updated_planting_schedules(
                crop_type, {'district': district, 'elevation': elevation}
            ),
            'risk_factors': self._get_altitude_specific_risks(altitude_zone, climate_trends),
            'mitigation_strategies': self._get_altitude_mitigation_strategies(altitude_zone, crop_type),
            'traditional_knowledge': self._get_traditional_altitude_practices(district, altitude_zone)
        }
    
    # Helper methods
    def _get_altitude_zone(self, elevation: float) -> str:
        """Determine altitude zone"""
        if elevation < 800:
            return 'valley'
        elif elevation < 2000:
            return 'mid_hills'
        elif elevation < 3500:
            return 'high_hills'
        else:
            return 'alpine'
    
    def _load_historical_climate_data(self):
        """Load historical climate data for analysis"""
        data_file = self.data_dir / 'historical_climate_gandaki.json'
        
        if data_file.exists():
            with open(data_file, 'r') as f:
                self.historical_climate_data = json.load(f)
        else:
            # Create simulated historical data based on Nepal climate patterns
            self.historical_climate_data = self._create_simulated_climate_data()
            
            # Save simulated data
            with open(data_file, 'w') as f:
                json.dump(self.historical_climate_data, f, indent=2)
    
    def _create_simulated_climate_data(self) -> Dict[str, Any]:
        """Create realistic simulated climate data for Gandaki Province"""
        
        # Base climate patterns for Gandaki Province
        base_patterns = {
            'temperature': {
                'valley': {'jan': 12, 'feb': 15, 'mar': 20, 'apr': 25, 'may': 28, 'jun': 30,
                          'jul': 29, 'aug': 29, 'sep': 27, 'oct': 23, 'nov': 18, 'dec': 14},
                'mid_hills': {'jan': 8, 'feb': 11, 'mar': 16, 'apr': 20, 'may': 23, 'jun': 25,
                             'jul': 24, 'aug': 24, 'sep': 22, 'oct': 18, 'nov': 13, 'dec': 10},
                'high_hills': {'jan': 2, 'feb': 5, 'mar': 10, 'apr': 15, 'may': 18, 'jun': 20,
                              'jul': 19, 'aug': 19, 'sep': 17, 'oct': 12, 'nov': 7, 'dec': 4}
            },
            'precipitation': {
                'valley': {'jan': 15, 'feb': 20, 'mar': 30, 'apr': 50, 'may': 120, 'jun': 250,
                          'jul': 400, 'aug': 350, 'sep': 200, 'oct': 50, 'nov': 10, 'dec': 5},
                'mid_hills': {'jan': 20, 'feb': 25, 'mar': 40, 'apr': 70, 'may': 150, 'jun': 300,
                             'jul': 500, 'aug': 450, 'sep': 250, 'oct': 70, 'nov': 15, 'dec': 10},
                'high_hills': {'jan': 30, 'feb': 35, 'mar': 50, 'apr': 80, 'may': 180, 'jun': 350,
                              'jul': 600, 'aug': 550, 'sep': 300, 'oct': 90, 'nov': 25, 'dec': 20}
            }
        }
        
        # Generate 3 years of data with climate change trends
        simulated_data = {}
        
        for year in [2022, 2023, 2024]:
            year_data = {}
            for district in self.gandaki_districts.keys():
                district_data = self._generate_district_year_data(district, year, base_patterns)
                year_data[district] = district_data
            simulated_data[str(year)] = year_data
        
        return simulated_data
    
    def _generate_district_year_data(self, district: str, year: int, base_patterns: Dict[str, Any]) -> Dict[str, Any]:
        """Generate climate data for a specific district and year"""
        
        district_info = self.gandaki_districts[district]
        elevation = district_info['headquarters']['elevation']
        altitude_zone = self._get_altitude_zone(elevation)
        
        # Apply climate change trend (warming + precipitation changes)
        years_from_2020 = year - 2020
        temperature_increase = years_from_2020 * self.climate_projections['temperature']['annual_increase_celsius']
        precipitation_multiplier = 1 + (years_from_2020 * (self.climate_projections['precipitation']['annual_change_percentage'] / 100))
        
        # Get base patterns for altitude zone
        temp_base = base_patterns['temperature'][altitude_zone]
        precip_base = base_patterns['precipitation'][altitude_zone]
        
        # Apply trends and add natural variation
        temperature_data = {}
        precipitation_data = {}
        
        for month in temp_base.keys():
            # Temperature with trend and random variation
            temp_variation = np.random.normal(0, 1.5)  # Natural variation
            temperature_data[month] = temp_base[month] + temperature_increase + temp_variation
            
            # Precipitation with trend and random variation
            precip_variation = np.random.normal(1, 0.2)  # Natural variation
            precipitation_data[month] = precip_base[month] * precipitation_multiplier * precip_variation
        
        # Generate extreme events
        extreme_events = self._generate_extreme_events(year, district, altitude_zone)
        
        return {
            'temperature': temperature_data,
            'precipitation': precipitation_data,
            'extreme_events': extreme_events,
            'altitude_zone': altitude_zone,
            'climate_zone': district_info['climate_zone']
        }
    
    def _generate_extreme_events(self, year: int, district: str, altitude_zone: str) -> List[Dict[str, Any]]:
        """Generate realistic extreme weather events"""
        
        events = []
        
        # Base frequency of extreme events (per year)
        base_frequencies = {
            'valley': {'drought': 0.3, 'flood': 0.4, 'heatwave': 0.5, 'hailstorm': 0.6},
            'mid_hills': {'drought': 0.4, 'flood': 0.3, 'heatwave': 0.3, 'hailstorm': 0.8},
            'high_hills': {'drought': 0.2, 'flood': 0.2, 'heatwave': 0.1, 'hailstorm': 0.9},
            'alpine': {'drought': 0.1, 'flood': 0.1, 'heatwave': 0.05, 'hailstorm': 0.7}
        }
        
        frequencies = base_frequencies.get(altitude_zone, base_frequencies['mid_hills'])
        
        # Apply climate change multipliers
        years_from_2020 = year - 2020
        multiplier = 1 + (years_from_2020 * 0.05)  # 5% increase per year
        
        for event_type, base_freq in frequencies.items():
            adjusted_freq = base_freq * multiplier
            
            # Generate events based on probability
            if np.random.random() < adjusted_freq:
                event = {
                    'type': event_type,
                    'date': f"{year}-{np.random.randint(1, 13):02d}-{np.random.randint(1, 29):02d}",
                    'severity': np.random.choice(['low', 'medium', 'high'], p=[0.5, 0.3, 0.2]),
                    'duration_days': np.random.randint(1, 10),
                    'affected_area_percentage': np.random.uniform(10, 80)
                }
                events.append(event)
        
        return events
    
    def _get_heat_tolerant_varieties(self, crop_type: str, elevation: float) -> List[Dict[str, Any]]:
        """Get heat-tolerant varieties for crop type"""
        
        heat_tolerant_db = {
            'rice': [
                {
                    'name': 'Hardinath-3',
                    'nepali_name': 'हर्दिनाथ-३',
                    'heat_tolerance': 'high',
                    'optimum_temp_range': '28-35°C',
                    'yield_potential': 'high',
                    'maturity_days': 135,
                    'water_requirement': 'medium',
                    'disease_resistance': ['brown_spot', 'blast'],
                    'suitability_score': 0.9
                },
                {
                    'name': 'Sukha-4',
                    'nepali_name': 'सुखा-४',
                    'heat_tolerance': 'very_high',
                    'optimum_temp_range': '30-38°C',
                    'yield_potential': 'medium_high',
                    'maturity_days': 125,
                    'water_requirement': 'low',
                    'disease_resistance': ['drought_stress'],
                    'suitability_score': 0.95
                }
            ],
            'maize': [
                {
                    'name': 'Arun-6',
                    'nepali_name': 'अरुण-६',
                    'heat_tolerance': 'high',
                    'optimum_temp_range': '25-32°C',
                    'yield_potential': 'high',
                    'maturity_days': 95,
                    'water_requirement': 'medium',
                    'disease_resistance': ['blight', 'rust'],
                    'suitability_score': 0.88
                }
            ],
            'wheat': [
                {
                    'name': 'WK-1204',
                    'nepali_name': 'डब्लुके-१२०४',
                    'heat_tolerance': 'medium_high',
                    'optimum_temp_range': '20-28°C',
                    'yield_potential': 'high',
                    'maturity_days': 110,
                    'water_requirement': 'medium',
                    'disease_resistance': ['rust', 'blight'],
                    'suitability_score': 0.85
                }
            ]
        }
        
        return heat_tolerant_db.get(crop_type, [])
    
    def _get_drought_tolerant_varieties(self, crop_type: str, elevation: float) -> List[Dict[str, Any]]:
        """Get drought-tolerant varieties"""
        
        drought_tolerant_db = {
            'rice': [
                {
                    'name': 'Sukha-4',
                    'nepali_name': 'सुखा-४',
                    'drought_tolerance': 'very_high',
                    'water_requirement': 'low',
                    'yield_potential': 'medium_high',
                    'maturity_days': 125,
                    'special_features': ['deep_root_system', 'water_stress_tolerance'],
                    'suitability_score': 0.95
                },
                {
                    'name': 'Chaite-5',
                    'nepali_name': 'चैते-५',
                    'drought_tolerance': 'high',
                    'water_requirement': 'medium_low',
                    'yield_potential': 'medium',
                    'maturity_days': 115,
                    'special_features': ['aerobic_adaptation'],
                    'suitability_score': 0.90
                }
            ],
            'maize': [
                {
                    'name': 'Drought Master',
                    'nepali_name': 'ड्राउट मास्टर',
                    'drought_tolerance': 'very_high',
                    'water_requirement': 'low',
                    'yield_potential': 'high',
                    'maturity_days': 90,
                    'special_features': ['stay_green_trait'],
                    'suitability_score': 0.92
                }
            ]
        }
        
        return drought_tolerant_db.get(crop_type, [])
    
    def _get_flood_tolerant_varieties(self, crop_type: str, elevation: float) -> List[Dict[str, Any]]:
        """Get flood/waterlogging tolerant varieties"""
        
        flood_tolerant_db = {
            'rice': [
                {
                    'name': 'Swarna Sub-1',
                    'nepali_name': 'स्वर्णा सब-१',
                    'flood_tolerance': 'very_high',
                    'submergence_tolerance_days': 14,
                    'yield_potential': 'high',
                    'maturity_days': 145,
                    'special_features': ['submergence_tolerance_gene'],
                    'suitability_score': 0.93
                }
            ]
        }
        
        return flood_tolerant_db.get(crop_type, [])
    
    def _get_short_duration_varieties(self, crop_type: str, elevation: float) -> List[Dict[str, Any]]:
        """Get short duration varieties for unpredictable weather"""
        
        short_duration_db = {
            'rice': [
                {
                    'name': 'Chaite-4',
                    'nepali_name': 'चैते-४',
                    'maturity_days': 100,
                    'duration_category': 'very_short',
                    'yield_potential': 'medium',
                    'special_features': ['quick_maturity', 'multiple_cropping'],
                    'suitability_score': 0.85
                }
            ],
            'maize': [
                {
                    'name': 'Quick-90',
                    'nepali_name': 'क्विक-९०',
                    'maturity_days': 85,
                    'duration_category': 'very_short',
                    'yield_potential': 'medium_high',
                    'special_features': ['rapid_grain_filling'],
                    'suitability_score': 0.88
                }
            ]
        }
        
        return short_duration_db.get(crop_type, [])

# Global instance
gandaki_climate_service = GandakiClimateAdaptationService()

# Export for use in other modules  
__all__ = [
    'GandakiClimateAdaptationService',
    'ClimatePattern', 
    'AdaptationStrategy',
    'gandaki_climate_service'
]

if __name__ == "__main__":
    print("🌡️ Gandaki Province Climate Adaptation Service")
    print("📍 Specialized for 10 districts with altitude-based farming")
    print("🌾 Climate-adapted varieties and updated traditional calendars")
    print("⚠️ Seasonal shift alerts and monsoon pattern tracking")
