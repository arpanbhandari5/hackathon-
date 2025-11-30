#!/usr/bin/env python3
"""
Enhanced Crop Lifecycle System with Advanced ML Integration
Complete farm management with AI disease detection, climate adaptation, and WhatsApp alerts
"""

from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import json
import uuid
import sys
import os
from dataclasses import dataclass, asdict
from enum import Enum

# Add project path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

# Import enhanced modules
try:
    from src.enhanced_ml_ai_detection import enhanced_ml_detector
    ML_DETECTION_AVAILABLE = True
except ImportError:
    ML_DETECTION_AVAILABLE = False
    print("❌ Enhanced ML Detection not available - install tensorflow")

try:
    from src.gandaki_climate_adaptation import gandaki_climate_service
    CLIMATE_SERVICE_AVAILABLE = True
except ImportError:
    CLIMATE_SERVICE_AVAILABLE = False
    print("❌ Climate Adaptation Service not available")

try:
    from src.enhanced_whatsapp_service import enhanced_whatsapp_service
    WHATSAPP_SERVICE_AVAILABLE = True
except ImportError:
    WHATSAPP_SERVICE_AVAILABLE = False
    print("❌ WhatsApp Service not available")

class CropStage(Enum):
    """Enhanced crop lifecycle stages with ML integration"""
    PLANNING = "planning"
    CLIMATE_ANALYSIS = "climate_analysis"  # New: Climate adaptation assessment
    SEED_PREPARATION = "seed_preparation" 
    VARIETY_SELECTION = "variety_selection"  # New: Climate-adapted variety selection
    SOWING = "sowing"
    GERMINATION = "germination"
    SEEDLING = "seedling"
    VEGETATIVE = "vegetative"
    HEALTH_MONITORING = "health_monitoring"  # New: Continuous AI health monitoring
    FLOWERING = "flowering"
    FRUIT_DEVELOPMENT = "fruit_development"
    MATURATION = "maturation"
    HARVEST_READY = "harvest_ready"
    HARVESTING = "harvesting"
    POST_HARVEST = "post_harvest"
    QUALITY_ASSESSMENT = "quality_assessment"  # New: AI-powered quality assessment
    STORAGE = "storage"
    MARKET_ANALYSIS = "market_analysis"  # New: Cost-benefit market analysis
    MARKETING = "marketing"
    SOLD = "sold"
    COMPLETED = "completed"

class ActivityType(Enum):
    """Enhanced farm activity types with smart notifications"""
    LAND_PREPARATION = "land_preparation"
    CLIMATE_ASSESSMENT = "climate_assessment"  # New: Climate analysis activity
    SEED_TREATMENT = "seed_treatment"
    VARIETY_OPTIMIZATION = "variety_optimization"  # New: Climate-adapted variety selection
    SOWING = "sowing"
    IRRIGATION = "irrigation"
    SMART_IRRIGATION = "smart_irrigation"  # New: Climate-based irrigation
    FERTILIZATION = "fertilization"
    PRECISION_FERTILIZATION = "precision_fertilization"  # New: AI-optimized fertilization
    PEST_CONTROL = "pest_control"
    AI_DISEASE_DETECTION = "ai_disease_detection"  # New: ML-powered disease detection
    DISEASE_TREATMENT = "disease_treatment"
    TREATMENT_MONITORING = "treatment_monitoring"  # New: Disease progression tracking
    WEEDING = "weeding"
    HARVESTING = "harvesting"
    YIELD_ESTIMATION = "yield_estimation"  # New: AI yield prediction
    POST_HARVEST_PROCESSING = "post_harvest_processing"
    QUALITY_GRADING = "quality_grading"  # New: AI quality assessment
    STORAGE = "storage"
    MARKET_PRICE_MONITORING = "market_price_monitoring"  # New: Real-time price tracking
    COST_BENEFIT_ANALYSIS = "cost_benefit_analysis"  # New: ROI analysis
    MARKETING = "marketing"
    SALES = "sales"

@dataclass
class EnhancedCropBatch:
    """Enhanced crop batch with AI and climate integration"""
    # Basic Information
    batch_id: str
    farmer_id: str
    farmer_phone: str  # For WhatsApp notifications
    crop_type: str
    variety: str
    climate_adapted_variety: Optional[str]  # Climate-optimized variety recommendation
    field_name: str
    area_hectares: float
    sowing_date: datetime
    expected_harvest_date: datetime
    climate_adjusted_harvest_date: Optional[datetime]  # Climate-adjusted timing
    current_stage: CropStage
    location: Dict[str, Any]  # Including district, elevation, GPS
    created_at: datetime
    updated_at: datetime
    
    # Enhanced Stage Tracking
    stages_completed: List[str]
    current_activities: List[Dict[str, Any]]
    upcoming_activities: List[Dict[str, Any]]
    ai_generated_activities: List[Dict[str, Any]]  # AI-suggested activities
    
    # AI & ML Integration
    ai_health_monitoring: Dict[str, Any]  # Continuous health assessment
    disease_detection_history: List[Dict[str, Any]]  # ML detection results
    disease_progression_tracking: List[str]  # Progression IDs from ML system
    ai_yield_predictions: List[Dict[str, Any]]  # ML-based yield forecasts
    quality_assessments: List[Dict[str, Any]]  # AI quality evaluations
    
    # Climate Adaptation
    climate_analysis: Dict[str, Any]  # Climate trends and recommendations
    altitude_zone: str  # valley, mid-hills, high-hills, alpine
    seasonal_adjustments: Dict[str, Any]  # Climate-based timing adjustments
    weather_impact_tracking: List[Dict[str, Any]]  # Weather event impacts
    climate_risk_assessment: Dict[str, Any]  # Risk analysis and mitigation
    
    # Enhanced Financial Tracking
    investment_total: float
    expenses_by_category: Dict[str, float]
    ai_cost_optimization: Dict[str, Any]  # AI cost-saving recommendations
    market_price_tracking: List[Dict[str, Any]]  # Real-time price data
    cost_benefit_analysis: Dict[str, Any]  # ROI analysis with market data
    yield_target: float
    ai_yield_prediction: Optional[float]  # ML-predicted yield
    actual_yield: Optional[float]
    revenue: Optional[float]
    profit_loss: Optional[float]
    roi_analysis: Dict[str, Any]  # Detailed ROI breakdown
    
    # Communication & Alerts
    whatsapp_notifications: List[Dict[str, Any]]  # WhatsApp message history
    voice_messages_received: List[Dict[str, Any]]  # Voice message processing
    farmer_group_id: Optional[str]  # Farmer community group membership
    alert_preferences: Dict[str, Any]  # Notification preferences
    language_preference: str  # nepali, english
    
    # Performance Metrics
    health_score: float
    ai_confidence_score: float  # AI prediction confidence
    climate_adaptation_score: float  # How well adapted to climate
    sustainability_score: float  # Environmental impact score
    technology_adoption_score: float  # AI/tech utilization score

class EnhancedCropLifecycleTracker:
    """Advanced crop lifecycle management with AI, climate adaptation, and WhatsApp integration"""
    
    def __init__(self):
        self.batches = {}  # batch_id -> EnhancedCropBatch
        self.farmer_preferences = {}  # farmer_id -> preferences
        
        # Enhanced crop lifecycle definitions with AI integration points
        self.enhanced_crop_lifecycles = {
            'rice': {
                'total_duration_days': 120,
                'climate_adaptation_critical_stages': ['sowing', 'vegetative', 'flowering'],
                'ai_monitoring_stages': ['vegetative', 'flowering', 'fruit_development'],
                'stages': {
                    'planning': {
                        'duration': 7,
                        'activities': ['field_selection', 'soil_testing', 'seed_procurement', 'climate_assessment'],
                        'ai_activities': ['climate_trend_analysis', 'variety_recommendation'],
                        'whatsapp_alerts': ['climate_advisory', 'variety_selection_guidance']
                    },
                    'climate_analysis': {
                        'duration': 2,
                        'activities': ['altitude_zone_assessment', 'seasonal_shift_analysis', 'climate_risk_evaluation'],
                        'ai_activities': ['gandaki_climate_adaptation', 'traditional_calendar_update'],
                        'whatsapp_alerts': ['climate_adaptation_plan', 'seasonal_timing_updates']
                    },
                    'variety_selection': {
                        'duration': 1,
                        'activities': ['climate_adapted_variety_selection', 'seed_procurement_optimization'],
                        'ai_activities': ['variety_climate_matching', 'yield_potential_analysis'],
                        'whatsapp_alerts': ['variety_recommendation', 'seed_supplier_contacts']
                    },
                    'seed_preparation': {
                        'duration': 3,
                        'activities': ['seed_treatment', 'nursery_preparation', 'ai_quality_check'],
                        'ai_activities': ['seed_quality_assessment', 'treatment_optimization'],
                        'whatsapp_alerts': ['seed_treatment_reminder', 'quality_guidelines']
                    },
                    'sowing': {
                        'duration': 1,
                        'activities': ['sowing', 'initial_irrigation', 'climate_timing_optimization'],
                        'ai_activities': ['optimal_timing_prediction', 'weather_based_scheduling'],
                        'whatsapp_alerts': ['sowing_timing_alert', 'weather_forecast']
                    },
                    'germination': {
                        'duration': 7,
                        'activities': ['monitoring', 'water_management', 'ai_health_assessment'],
                        'ai_activities': ['germination_rate_monitoring', 'early_problem_detection'],
                        'whatsapp_alerts': ['germination_status', 'care_instructions']
                    },
                    'seedling': {
                        'duration': 21,
                        'activities': ['nursery_care', 'fertilization', 'ai_growth_monitoring'],
                        'ai_activities': ['growth_rate_analysis', 'nutrient_optimization'],
                        'whatsapp_alerts': ['growth_updates', 'care_reminders']
                    },
                    'vegetative': {
                        'duration': 35,
                        'activities': ['transplanting', 'weeding', 'fertilization', 'continuous_ai_monitoring'],
                        'ai_activities': ['disease_detection_scanning', 'growth_optimization', 'pest_prediction'],
                        'whatsapp_alerts': ['health_status', 'treatment_recommendations', 'care_schedule']
                    },
                    'health_monitoring': {
                        'duration': 0,  # Continuous throughout vegetative and flowering
                        'activities': ['ai_disease_scanning', 'pest_monitoring', 'nutrient_assessment'],
                        'ai_activities': ['ensemble_ml_detection', 'progression_tracking', 'treatment_effectiveness'],
                        'whatsapp_alerts': ['disease_alerts', 'treatment_updates', 'health_reports']
                    },
                    'flowering': {
                        'duration': 20,
                        'activities': ['pest_monitoring', 'disease_prevention', 'ai_yield_prediction'],
                        'ai_activities': ['yield_forecasting', 'quality_prediction', 'market_timing_analysis'],
                        'whatsapp_alerts': ['flowering_status', 'yield_forecast', 'market_timing']
                    },
                    'fruit_development': {
                        'duration': 15,
                        'activities': ['water_management', 'nutrient_monitoring', 'ai_quality_assessment'],
                        'ai_activities': ['quality_development_tracking', 'harvest_timing_optimization'],
                        'whatsapp_alerts': ['development_progress', 'harvest_preparation']
                    },
                    'maturation': {
                        'duration': 10,
                        'activities': ['harvest_preparation', 'drying', 'ai_maturity_assessment'],
                        'ai_activities': ['maturity_detection', 'optimal_harvest_timing'],
                        'whatsapp_alerts': ['harvest_readiness', 'timing_recommendations']
                    },
                    'harvest_ready': {
                        'duration': 1,
                        'activities': ['quality_assessment', 'ai_harvest_optimization'],
                        'ai_activities': ['final_quality_check', 'harvest_scheduling'],
                        'whatsapp_alerts': ['harvest_now_alert', 'quality_report']
                    },
                    'harvesting': {
                        'duration': 3,
                        'activities': ['cutting', 'threshing', 'cleaning', 'ai_yield_measurement'],
                        'ai_activities': ['actual_yield_analysis', 'quality_grading'],
                        'whatsapp_alerts': ['harvest_progress', 'yield_results']
                    },
                    'quality_assessment': {
                        'duration': 1,
                        'activities': ['ai_quality_grading', 'market_grade_determination'],
                        'ai_activities': ['quality_classification', 'price_optimization'],
                        'whatsapp_alerts': ['quality_report', 'market_grade']
                    },
                    'post_harvest': {
                        'duration': 7,
                        'activities': ['drying', 'processing', 'quality_grading', 'storage_preparation'],
                        'ai_activities': ['storage_optimization', 'quality_preservation'],
                        'whatsapp_alerts': ['processing_guidance', 'storage_tips']
                    },
                    'storage': {
                        'duration': 30,
                        'activities': ['storage_management', 'quality_monitoring', 'market_price_tracking'],
                        'ai_activities': ['storage_condition_monitoring', 'sale_timing_optimization'],
                        'whatsapp_alerts': ['storage_alerts', 'price_updates']
                    },
                    'market_analysis': {
                        'duration': 0,  # Continuous during storage and marketing
                        'activities': ['real_time_price_monitoring', 'cost_benefit_analysis', 'roi_calculation'],
                        'ai_activities': ['market_trend_analysis', 'optimal_sale_timing', 'profit_maximization'],
                        'whatsapp_alerts': ['price_alerts', 'sale_recommendations', 'market_opportunities']
                    },
                    'marketing': {
                        'duration': 15,
                        'activities': ['price_monitoring', 'buyer_contact', 'negotiation'],
                        'ai_activities': ['buyer_matching', 'price_negotiation_support'],
                        'whatsapp_alerts': ['buyer_contacts', 'price_negotiations', 'sale_opportunities']
                    },
                    'sold': {
                        'duration': 1,
                        'activities': ['sale_completion', 'payment_collection', 'final_roi_analysis'],
                        'ai_activities': ['transaction_analysis', 'performance_evaluation'],
                        'whatsapp_alerts': ['sale_confirmation', 'payment_status', 'profit_report']
                    }
                }
            }
        }
        
        # Initialize services if available
        print("🚀 Initializing Enhanced Crop Lifecycle Tracker...")
        print(f"📊 ML Detection: {'✅' if ML_DETECTION_AVAILABLE else '❌'}")
        print(f"🌡️ Climate Service: {'✅' if CLIMATE_SERVICE_AVAILABLE else '❌'}")
        print(f"📱 WhatsApp Service: {'✅' if WHATSAPP_SERVICE_AVAILABLE else '❌'}")

    def create_enhanced_batch(self, farmer_data: Dict[str, Any]) -> str:
        """Create new enhanced crop batch with AI and climate integration"""
        
        batch_id = f"batch_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}"
        
        # Extract location information
        location = farmer_data.get('location', {})
        elevation = location.get('elevation', 827)  # Default Kaski elevation
        district = location.get('district', 'Kaski')
        
        # Determine altitude zone
        altitude_zone = self._determine_altitude_zone(elevation)
        
        # Get climate adaptation recommendations if service available
        climate_analysis = {}
        climate_adapted_variety = None
        seasonal_adjustments = {}
        
        if CLIMATE_SERVICE_AVAILABLE:
            try:
                climate_analysis = gandaki_climate_service.analyze_long_term_climate_trends(
                    location, years=3
                )
                
                adapted_varieties = gandaki_climate_service.get_climate_adapted_varieties(
                    farmer_data['crop_type'], location, future_projection_years=5
                )
                
                if adapted_varieties:
                    climate_adapted_variety = adapted_varieties[0]['name']
                
                seasonal_adjustments = gandaki_climate_service.get_updated_planting_schedules(
                    farmer_data['crop_type'], location
                )
                
            except Exception as e:
                print(f"Climate analysis error: {e}")
        
        # Calculate climate-adjusted harvest date
        base_harvest_date = farmer_data.get('expected_harvest_date')
        climate_adjusted_harvest_date = base_harvest_date
        
        if seasonal_adjustments and 'harvesting' in seasonal_adjustments:
            # Adjust harvest date based on climate analysis
            adjustment_days = seasonal_adjustments['harvesting'].get('day_shift', 0)
            climate_adjusted_harvest_date = base_harvest_date + timedelta(days=adjustment_days)
        
        # Create enhanced batch
        batch = EnhancedCropBatch(
            batch_id=batch_id,
            farmer_id=farmer_data['farmer_id'],
            farmer_phone=farmer_data.get('farmer_phone', ''),
            crop_type=farmer_data['crop_type'],
            variety=farmer_data['variety'],
            climate_adapted_variety=climate_adapted_variety,
            field_name=farmer_data.get('field_name', f"Field_{batch_id}"),
            area_hectares=farmer_data['area_hectares'],
            sowing_date=farmer_data['sowing_date'],
            expected_harvest_date=base_harvest_date,
            climate_adjusted_harvest_date=climate_adjusted_harvest_date,
            current_stage=CropStage.PLANNING,
            location=location,
            created_at=datetime.now(),
            updated_at=datetime.now(),
            
            # Initialize tracking lists
            stages_completed=[],
            current_activities=[],
            upcoming_activities=[],
            ai_generated_activities=[],
            
            # AI & ML Integration
            ai_health_monitoring={'status': 'initialized', 'last_scan': None},
            disease_detection_history=[],
            disease_progression_tracking=[],
            ai_yield_predictions=[],
            quality_assessments=[],
            
            # Climate Adaptation
            climate_analysis=climate_analysis,
            altitude_zone=altitude_zone,
            seasonal_adjustments=seasonal_adjustments,
            weather_impact_tracking=[],
            climate_risk_assessment=climate_analysis.get('risk_assessment', {}),
            
            # Enhanced Financial Tracking
            investment_total=farmer_data.get('initial_investment', 0),
            expenses_by_category={},
            ai_cost_optimization={},
            market_price_tracking=[],
            cost_benefit_analysis={},
            yield_target=farmer_data.get('yield_target', 0),
            ai_yield_prediction=None,
            actual_yield=None,
            revenue=None,
            profit_loss=None,
            roi_analysis={},
            
            # Communication & Alerts
            whatsapp_notifications=[],
            voice_messages_received=[],
            farmer_group_id=None,
            alert_preferences=farmer_data.get('alert_preferences', {'whatsapp': True, 'sms': False}),
            language_preference=farmer_data.get('language', 'nepali'),
            
            # Performance Metrics
            health_score=100.0,
            ai_confidence_score=0.0,
            climate_adaptation_score=75.0 if climate_adapted_variety else 50.0,
            sustainability_score=70.0,
            technology_adoption_score=60.0
        )
        
        # Store batch
        self.batches[batch_id] = batch
        
        # Generate initial AI activities
        self._generate_ai_activities(batch_id)
        
        # Send welcome WhatsApp message
        if WHATSAPP_SERVICE_AVAILABLE and batch.farmer_phone:
            self._send_batch_creation_notification(batch_id)
        
        print(f"✅ Enhanced crop batch created: {batch_id}")
        print(f"🌾 Crop: {batch.crop_type} ({batch.variety})")
        print(f"🏔️ Altitude Zone: {batch.altitude_zone}")
        print(f"🌡️ Climate Adapted Variety: {batch.climate_adapted_variety or 'Not available'}")
        
        return batch_id

    def perform_ai_disease_detection(self, batch_id: str, image_path: str) -> Dict[str, Any]:
        """Perform AI disease detection with progression tracking"""
        
        if not ML_DETECTION_AVAILABLE:
            return {'success': False, 'error': 'ML detection not available'}
        
        if batch_id not in self.batches:
            return {'success': False, 'error': 'Batch not found'}
        
        batch = self.batches[batch_id]
        
        try:
            # Perform ensemble ML detection
            detection_result = enhanced_ml_detector.detect_disease_with_ensemble(
                image_data=image_path,
                crop_type=batch.crop_type,
                location=batch.location
            )
            
            # Track disease progression if disease detected
            progression_id = None
            if detection_result['confidence'] > 0.7 and 'healthy' not in detection_result['disease'].lower():
                progression_id = enhanced_ml_detector.track_disease_progression(
                    batch_id=batch_id,
                    detection_result=detection_result,
                    photo_path=image_path,
                    weather_data={}  # Would integrate with weather service
                )
                batch.disease_progression_tracking.append(progression_id)
            
            # Perform cost-benefit analysis
            cost_benefit = None
            if 'healthy' not in detection_result['disease'].lower():
                cost_benefit = enhanced_ml_detector.analyze_cost_benefit(
                    disease=detection_result['disease'],
                    crop_type=batch.crop_type,
                    area_hectares=batch.area_hectares,
                    location=batch.location
                )
            
            # Update batch health tracking
            detection_record = {
                'detection_id': str(uuid.uuid4()),
                'timestamp': datetime.now().isoformat(),
                'disease': detection_result['disease'],
                'confidence': detection_result['confidence'],
                'severity_score': detection_result.get('severity_score', 0),
                'progression_id': progression_id,
                'image_path': image_path,
                'cost_benefit': cost_benefit.dict() if cost_benefit else None,
                'treatment_recommended': detection_result.get('treatment_recommendation', ''),
                'model_agreement': detection_result.get('model_agreement', 0)
            }
            
            batch.disease_detection_history.append(detection_record)
            
            # Update health score
            if 'healthy' in detection_result['disease'].lower():
                batch.health_score = min(100.0, batch.health_score + 5)
            else:
                severity_impact = detection_result.get('severity_score', 50) * detection_result['confidence']
                batch.health_score = max(0.0, batch.health_score - severity_impact/10)
            
            batch.ai_confidence_score = detection_result['confidence']
            batch.updated_at = datetime.now()
            
            # Send WhatsApp notification
            if WHATSAPP_SERVICE_AVAILABLE and batch.farmer_phone:
                self._send_disease_detection_notification(batch_id, detection_record)
            
            # Generate treatment activities if disease found
            if 'healthy' not in detection_result['disease'].lower():
                self._generate_treatment_activities(batch_id, detection_record)
            
            return {
                'success': True,
                'detection_result': detection_record,
                'batch_health_score': batch.health_score,
                'progression_tracking': bool(progression_id),
                'whatsapp_notification_sent': bool(batch.farmer_phone and WHATSAPP_SERVICE_AVAILABLE)
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def get_climate_recommendations(self, batch_id: str) -> Dict[str, Any]:
        """Get climate adaptation recommendations for batch"""
        
        if not CLIMATE_SERVICE_AVAILABLE:
            return {'success': False, 'error': 'Climate service not available'}
        
        if batch_id not in self.batches:
            return {'success': False, 'error': 'Batch not found'}
        
        batch = self.batches[batch_id]
        
        try:
            # Get comprehensive climate recommendations
            climate_trends = gandaki_climate_service.analyze_long_term_climate_trends(
                batch.location, years=3
            )
            
            adapted_varieties = gandaki_climate_service.get_climate_adapted_varieties(
                batch.crop_type, batch.location, future_projection_years=5
            )
            
            seasonal_alerts = gandaki_climate_service.get_seasonal_shift_alerts(batch.location)
            
            altitude_recommendations = gandaki_climate_service.get_altitude_based_recommendations(
                batch.crop_type, batch.location.get('elevation', 827), batch.location.get('district', 'Kaski')
            )
            
            # Update batch climate data
            batch.climate_analysis.update(climate_trends)
            batch.climate_risk_assessment = climate_trends['risk_assessment']
            batch.updated_at = datetime.now()
            
            # Send WhatsApp climate advisory
            if WHATSAPP_SERVICE_AVAILABLE and batch.farmer_phone:
                advisory_data = {
                    'climate_trends': climate_trends,
                    'adapted_varieties': adapted_varieties[:3],  # Top 3 recommendations
                    'seasonal_alerts': seasonal_alerts,
                    'altitude_recommendations': altitude_recommendations
                }
                enhanced_whatsapp_service.send_crop_advisory(
                    batch.farmer_phone, advisory_data, batch.language_preference
                )
            
            return {
                'success': True,
                'climate_trends': climate_trends,
                'adapted_varieties': adapted_varieties,
                'seasonal_alerts': seasonal_alerts,
                'altitude_recommendations': altitude_recommendations,
                'batch_climate_score': batch.climate_adaptation_score
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def get_market_analysis(self, batch_id: str) -> Dict[str, Any]:
        """Get real-time market analysis and cost-benefit data"""
        
        if batch_id not in self.batches:
            return {'success': False, 'error': 'Batch not found'}
        
        batch = self.batches[batch_id]
        
        try:
            # Get market prices if ML detection available
            market_data = {}
            if ML_DETECTION_AVAILABLE:
                market_prices = enhanced_ml_detector._get_market_prices(
                    crop_type=batch.crop_type,
                    location=batch.location
                )
                market_data = market_prices
            
            # Calculate cost-benefit analysis
            total_investment = batch.investment_total + sum(batch.expenses_by_category.values())
            current_market_value = 0
            potential_revenue = 0
            
            if batch.ai_yield_prediction and market_data.get('current_price'):
                potential_revenue = batch.ai_yield_prediction * market_data['current_price']
                current_market_value = potential_revenue
            
            profit_projection = potential_revenue - total_investment
            roi_percentage = (profit_projection / total_investment * 100) if total_investment > 0 else 0
            
            # Update batch market tracking
            market_record = {
                'timestamp': datetime.now().isoformat(),
                'market_price': market_data.get('current_price', 0),
                'total_investment': total_investment,
                'potential_revenue': potential_revenue,
                'profit_projection': profit_projection,
                'roi_percentage': roi_percentage,
                'market_trend': market_data.get('trend', 'stable')
            }
            
            batch.market_price_tracking.append(market_record)
            batch.cost_benefit_analysis = {
                'current_investment': total_investment,
                'projected_revenue': potential_revenue,
                'projected_profit': profit_projection,
                'roi_percentage': roi_percentage,
                'break_even_yield': total_investment / market_data.get('current_price', 1) if market_data.get('current_price') else 0,
                'market_risk_level': 'medium'  # Would be calculated based on price volatility
            }
            batch.updated_at = datetime.now()
            
            # Send WhatsApp market update
            if WHATSAPP_SERVICE_AVAILABLE and batch.farmer_phone:
                enhanced_whatsapp_service.send_market_price_update(
                    batch.farmer_phone, market_data, batch.language_preference
                )
            
            return {
                'success': True,
                'market_analysis': batch.cost_benefit_analysis,
                'market_data': market_data,
                'investment_breakdown': batch.expenses_by_category,
                'recommendation': 'hold' if roi_percentage > 20 else 'monitor_closely'
            }
            
        except Exception as e:
            return {'success': False, 'error': str(e)}

    def _determine_altitude_zone(self, elevation: float) -> str:
        """Determine altitude zone based on elevation"""
        if elevation < 800:
            return 'valley'
        elif elevation < 2000:
            return 'mid-hills'
        elif elevation < 3500:
            return 'high-hills'
        else:
            return 'alpine'

    def _generate_ai_activities(self, batch_id: str):
        """Generate AI-powered activity recommendations"""
        batch = self.batches[batch_id]
        crop_lifecycle = self.enhanced_crop_lifecycles.get(batch.crop_type, {})
        
        current_stage_info = crop_lifecycle.get('stages', {}).get(batch.current_stage.value, {})
        
        # Generate AI activities for current stage
        ai_activities = current_stage_info.get('ai_activities', [])
        
        for activity in ai_activities:
            activity_record = {
                'activity_id': str(uuid.uuid4()),
                'type': activity,
                'generated_by': 'ai',
                'priority': 'high' if 'detection' in activity else 'medium',
                'scheduled_date': datetime.now() + timedelta(days=1),
                'description': f"AI-recommended: {activity.replace('_', ' ').title()}",
                'estimated_duration': 1,  # hours
                'cost_estimate': 1000,  # NPR
                'tools_required': [],
                'success_criteria': f"Complete {activity} successfully"
            }
            
            batch.ai_generated_activities.append(activity_record)

    def _send_batch_creation_notification(self, batch_id: str):
        """Send WhatsApp notification for new batch creation"""
        if not WHATSAPP_SERVICE_AVAILABLE:
            return
        
        batch = self.batches[batch_id]
        
        try:
            message = {
                'type': 'text',
                'text': f"🌾 नयाँ बाली ट्र्याकिंग सुरु भयो!\n\n"
                       f"बाली: {batch.crop_type}\n"
                       f"किसिम: {batch.variety}\n"
                       f"क्षेत्रफल: {batch.area_hectares} हेक्टेयर\n"
                       f"रोपाइँ मिति: {batch.sowing_date.strftime('%Y-%m-%d')}\n\n"
                       f"🤖 AI स्वास्थ्य निगरानी सक्रिय\n"
                       f"🌡️ जलवायु अनुकूलन सुझावहरू उपलब्ध\n"
                       f"📈 बजार मूल्य ट्र्याकिंग सुरु\n\n"
                       f"तपाईंलाई नियमित अपडेट पठाइनेछ। 📱"
            }
            
            result = enhanced_whatsapp_service.send_message(batch.farmer_phone, message)
            
            if result.get('status') == 'success':
                notification_record = {
                    'timestamp': datetime.now().isoformat(),
                    'type': 'batch_creation',
                    'message': message['text'],
                    'status': 'sent',
                    'message_id': result.get('message_id')
                }
                batch.whatsapp_notifications.append(notification_record)
                
        except Exception as e:
            print(f"WhatsApp notification error: {e}")

    def _send_disease_detection_notification(self, batch_id: str, detection_record: Dict[str, Any]):
        """Send WhatsApp notification for disease detection"""
        if not WHATSAPP_SERVICE_AVAILABLE:
            return
        
        batch = self.batches[batch_id]
        
        try:
            confidence = detection_record['confidence']
            disease = detection_record['disease']
            
            if 'healthy' in disease.lower():
                message = f"✅ राम्रो खबर! तपाईंको {batch.crop_type} स्वस्थ छ।\n\n" \
                         f"विश्वसनीयता: {confidence:.1%}\n" \
                         f"स्वास्थ्य स्कोर: {batch.health_score:.1f}/100\n\n" \
                         f"निरन्तर निगरानी जारी राख्नुहोस्! 🌱"
            else:
                urgency = "🚨 तत्काल ध्यान आवश्यक!" if confidence > 0.8 else "⚠️ निगरानी गर्नुहोस्"
                message = f"{urgency}\n\n" \
                         f"रोग पत्ता लाग्यो: {disease}\n" \
                         f"विश्वसनीयता: {confidence:.1%}\n" \
                         f"गम्भीरता: {detection_record.get('severity_score', 0)}/100\n\n"
                
                if detection_record.get('treatment_recommended'):
                    message += f"सुझावित उपचार: {detection_record['treatment_recommended']}\n\n"
                
                if detection_record.get('cost_benefit'):
                    cost_data = detection_record['cost_benefit']
                    message += f"💰 लागत विश्लेषण:\n"
                    message += f"उपचार लागत: रु. {cost_data.get('treatment_cost', 0)}\n"
                    message += f"सम्भावित नोकसान: रु. {cost_data.get('expected_loss_without_treatment', 0)}\n\n"
                
                message += f"तुरुन्त उपचार सुरु गर्नुहोस्! 🌿"
            
            result = enhanced_whatsapp_service.send_message(
                batch.farmer_phone, 
                {'type': 'text', 'text': message}
            )
            
            # Send image with detection results if possible
            if detection_record.get('image_path'):
                enhanced_whatsapp_service.send_message(
                    batch.farmer_phone,
                    {
                        'type': 'image',
                        'image_path': detection_record['image_path'],
                        'caption': f"AI विश्लेषण परिणाम - {disease} ({confidence:.1%} विश्वसनीयता)"
                    }
                )
            
        except Exception as e:
            print(f"Disease notification error: {e}")

    def _generate_treatment_activities(self, batch_id: str, detection_record: Dict[str, Any]):
        """Generate treatment activities based on AI disease detection"""
        batch = self.batches[batch_id]
        
        disease = detection_record['disease']
        severity = detection_record.get('severity_score', 50)
        
        # Generate treatment activities based on disease type and severity
        treatment_activities = []
        
        if 'fungal' in disease.lower() or 'blight' in disease.lower():
            treatment_activities.extend([
                {
                    'activity_type': ActivityType.DISEASE_TREATMENT,
                    'description': f'Apply fungicide for {disease}',
                    'priority': 'high' if severity > 70 else 'medium',
                    'estimated_cost': 3000 * batch.area_hectares,
                    'duration_days': 1,
                    'repeat_after_days': 7 if severity > 50 else 14
                },
                {
                    'activity_type': ActivityType.TREATMENT_MONITORING,
                    'description': f'Monitor {disease} treatment effectiveness',
                    'priority': 'medium',
                    'estimated_cost': 500,
                    'duration_days': 0.5,
                    'repeat_after_days': 3
                }
            ])
        
        elif 'pest' in disease.lower() or 'insect' in disease.lower():
            treatment_activities.extend([
                {
                    'activity_type': ActivityType.PEST_CONTROL,
                    'description': f'Apply insecticide for {disease}',
                    'priority': 'high',
                    'estimated_cost': 2500 * batch.area_hectares,
                    'duration_days': 1,
                    'repeat_after_days': 10
                }
            ])
        
        # Add activities to batch
        for activity in treatment_activities:
            activity['activity_id'] = str(uuid.uuid4())
            activity['scheduled_date'] = datetime.now() + timedelta(hours=2)  # Urgent
            activity['generated_by'] = 'ai_disease_detection'
            activity['detection_id'] = detection_record['detection_id']
            
            batch.current_activities.append(activity)
        
        batch.updated_at = datetime.now()

    def get_batch_comprehensive_status(self, batch_id: str) -> Dict[str, Any]:
        """Get comprehensive status of enhanced crop batch"""
        
        if batch_id not in self.batches:
            return {'success': False, 'error': 'Batch not found'}
        
        batch = self.batches[batch_id]
        
        # Calculate progress metrics
        total_stages = len(self.enhanced_crop_lifecycles.get(batch.crop_type, {}).get('stages', {}))
        completed_stages = len(batch.stages_completed)
        progress_percentage = (completed_stages / total_stages * 100) if total_stages > 0 else 0
        
        # Calculate days since sowing
        days_since_sowing = (datetime.now() - batch.sowing_date).days
        expected_total_days = self.enhanced_crop_lifecycles.get(batch.crop_type, {}).get('total_duration_days', 120)
        days_remaining = max(0, expected_total_days - days_since_sowing)
        
        # Health status assessment
        health_status = 'excellent' if batch.health_score > 90 else \
                      'good' if batch.health_score > 75 else \
                      'fair' if batch.health_score > 60 else \
                      'poor' if batch.health_score > 40 else 'critical'
        
        # Recent AI activities
        recent_detections = batch.disease_detection_history[-3:] if batch.disease_detection_history else []
        recent_market_data = batch.market_price_tracking[-1] if batch.market_price_tracking else {}
        
        return {
            'success': True,
            'batch_info': {
                'batch_id': batch_id,
                'farmer_id': batch.farmer_id,
                'crop_type': batch.crop_type,
                'variety': batch.variety,
                'climate_adapted_variety': batch.climate_adapted_variety,
                'field_name': batch.field_name,
                'area_hectares': batch.area_hectares,
                'altitude_zone': batch.altitude_zone
            },
            'progress': {
                'current_stage': batch.current_stage.value,
                'progress_percentage': progress_percentage,
                'days_since_sowing': days_since_sowing,
                'days_remaining': days_remaining,
                'stages_completed': batch.stages_completed
            },
            'health_assessment': {
                'health_score': batch.health_score,
                'health_status': health_status,
                'ai_confidence_score': batch.ai_confidence_score,
                'recent_detections': recent_detections,
                'disease_progression_tracking': len(batch.disease_progression_tracking)
            },
            'climate_adaptation': {
                'climate_adaptation_score': batch.climate_adaptation_score,
                'altitude_zone': batch.altitude_zone,
                'seasonal_adjustments': batch.seasonal_adjustments,
                'climate_risk_level': batch.climate_risk_assessment.get('risk_level', 'medium')
            },
            'financial_status': {
                'total_investment': batch.investment_total + sum(batch.expenses_by_category.values()),
                'cost_benefit_analysis': batch.cost_benefit_analysis,
                'recent_market_price': recent_market_data.get('market_price', 0),
                'projected_roi': recent_market_data.get('roi_percentage', 0)
            },
            'ai_features': {
                'ml_detection_available': ML_DETECTION_AVAILABLE,
                'climate_service_available': CLIMATE_SERVICE_AVAILABLE,
                'whatsapp_integration': WHATSAPP_SERVICE_AVAILABLE and bool(batch.farmer_phone),
                'ai_yield_prediction': batch.ai_yield_prediction,
                'technology_adoption_score': batch.technology_adoption_score
            },
            'communication': {
                'whatsapp_notifications_sent': len(batch.whatsapp_notifications),
                'voice_messages_processed': len(batch.voice_messages_received),
                'farmer_group_member': bool(batch.farmer_group_id),
                'language_preference': batch.language_preference
            },
            'upcoming_activities': batch.current_activities + batch.upcoming_activities,
            'ai_generated_activities': len(batch.ai_generated_activities),
            'last_updated': batch.updated_at.isoformat()
        }

# Create global enhanced tracker instance
enhanced_crop_tracker = EnhancedCropLifecycleTracker()

def get_enhanced_tracker():
    """Get the global enhanced crop tracker instance"""
    return enhanced_crop_tracker
