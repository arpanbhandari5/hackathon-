#!/usr/bin/env python3
"""
Crop Lifecycle Tracking System for AgriSathi
Complete farm management from seed to sales with intelligent reminders
"""

from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
import json
import uuid
from dataclasses import dataclass, asdict
from enum import Enum

class CropStage(Enum):
    """Crop lifecycle stages"""
    PLANNING = "planning"
    SEED_PREPARATION = "seed_preparation" 
    SOWING = "sowing"
    GERMINATION = "germination"
    SEEDLING = "seedling"
    VEGETATIVE = "vegetative"
    FLOWERING = "flowering"
    FRUIT_DEVELOPMENT = "fruit_development"
    MATURATION = "maturation"
    HARVEST_READY = "harvest_ready"
    HARVESTING = "harvesting"
    POST_HARVEST = "post_harvest"
    STORAGE = "storage"
    MARKETING = "marketing"
    SOLD = "sold"
    COMPLETED = "completed"

class ActivityType(Enum):
    """Farm activity types"""
    LAND_PREPARATION = "land_preparation"
    SEED_TREATMENT = "seed_treatment"
    SOWING = "sowing"
    IRRIGATION = "irrigation"
    FERTILIZATION = "fertilization"
    PEST_CONTROL = "pest_control"
    DISEASE_TREATMENT = "disease_treatment"
    WEEDING = "weeding"
    HARVESTING = "harvesting"
    POST_HARVEST_PROCESSING = "post_harvest_processing"
    STORAGE = "storage"
    MARKETING = "marketing"
    SALES = "sales"

@dataclass
class CropBatch:
    """Individual crop batch tracking"""
    batch_id: str
    farmer_id: str
    crop_type: str
    variety: str
    field_name: str
    area_hectares: float
    sowing_date: datetime
    expected_harvest_date: datetime
    current_stage: CropStage
    location: Dict[str, Any]
    created_at: datetime
    updated_at: datetime
    
    # Stage completion tracking
    stages_completed: List[str]
    current_activities: List[Dict[str, Any]]
    upcoming_activities: List[Dict[str, Any]]
    
    # Performance metrics
    investment_total: float
    expenses_by_category: Dict[str, float]
    yield_target: float
    actual_yield: Optional[float]
    revenue: Optional[float]
    profit_loss: Optional[float]
    
    # Quality and health tracking
    health_score: float
    disease_incidents: List[Dict[str, Any]]
    treatment_history: List[Dict[str, Any]]
    weather_impact: List[Dict[str, Any]]
    
    # Market information
    market_price_at_sowing: Optional[float]
    current_market_price: Optional[float]
    buyers_interested: List[Dict[str, Any]]
    sale_contracts: List[Dict[str, Any]]

@dataclass
class FarmActivity:
    """Individual farm activity record"""
    activity_id: str
    batch_id: str
    activity_type: ActivityType
    description: str
    scheduled_date: datetime
    completed_date: Optional[datetime]
    is_completed: bool
    priority: str  # high, medium, low
    cost: float
    notes: str
    weather_conditions: Dict[str, Any]
    results: Dict[str, Any]

class CropLifecycleTracker:
    """Complete crop lifecycle management system"""
    
    def __init__(self):
        # Crop-specific lifecycle definitions
        self.crop_lifecycles = {
            'rice': {
                'total_duration_days': 120,
                'stages': {
                    'planning': {'duration': 7, 'activities': ['field_selection', 'soil_testing', 'seed_procurement']},
                    'seed_preparation': {'duration': 3, 'activities': ['seed_treatment', 'nursery_preparation']},
                    'sowing': {'duration': 1, 'activities': ['sowing', 'initial_irrigation']},
                    'germination': {'duration': 7, 'activities': ['monitoring', 'water_management']},
                    'seedling': {'duration': 21, 'activities': ['nursery_care', 'fertilization']},
                    'vegetative': {'duration': 35, 'activities': ['transplanting', 'weeding', 'fertilization']},
                    'flowering': {'duration': 20, 'activities': ['pest_monitoring', 'disease_prevention']},
                    'fruit_development': {'duration': 15, 'activities': ['water_management', 'nutrient_monitoring']},
                    'maturation': {'duration': 10, 'activities': ['harvest_preparation', 'drying']},
                    'harvest_ready': {'duration': 1, 'activities': ['quality_assessment']},
                    'harvesting': {'duration': 3, 'activities': ['cutting', 'threshing', 'cleaning']},
                    'post_harvest': {'duration': 7, 'activities': ['drying', 'processing', 'quality_grading']},
                    'storage': {'duration': 30, 'activities': ['storage_management', 'quality_monitoring']},
                    'marketing': {'duration': 15, 'activities': ['price_monitoring', 'buyer_contact']},
                    'sold': {'duration': 1, 'activities': ['sale_completion', 'payment_collection']}
                }
            },
            'wheat': {
                'total_duration_days': 110,
                'stages': {
                    'planning': {'duration': 5, 'activities': ['field_preparation', 'seed_selection']},
                    'sowing': {'duration': 2, 'activities': ['land_preparation', 'direct_sowing']},
                    'germination': {'duration': 10, 'activities': ['irrigation', 'monitoring']},
                    'vegetative': {'duration': 45, 'activities': ['fertilization', 'weeding', 'irrigation']},
                    'flowering': {'duration': 15, 'activities': ['pest_control', 'disease_monitoring']},
                    'fruit_development': {'duration': 20, 'activities': ['grain_filling_support', 'water_management']},
                    'maturation': {'duration': 10, 'activities': ['harvest_timing', 'field_drying']},
                    'harvesting': {'duration': 3, 'activities': ['cutting', 'threshing', 'winnowing']}
                }
            },
            'maize': {
                'total_duration_days': 100,
                'stages': {
                    'planning': {'duration': 5, 'activities': ['hybrid_selection', 'field_preparation']},
                    'sowing': {'duration': 1, 'activities': ['direct_sowing', 'spacing_management']},
                    'germination': {'duration': 7, 'activities': ['emergence_monitoring', 'bird_protection']},
                    'vegetative': {'duration': 40, 'activities': ['side_dressing', 'weeding', 'pest_control']},
                    'flowering': {'duration': 15, 'activities': ['pollination_support', 'water_stress_prevention']},
                    'fruit_development': {'duration': 25, 'activities': ['cob_development', 'nutrient_management']},
                    'maturation': {'duration': 7, 'activities': ['maturity_testing', 'harvest_planning']}
                }
            }
        }
        
        # Activity templates with detailed instructions
        self.activity_templates = {
            'land_preparation': {
                'nepali': {
                    'title': 'जमिन तयारी',
                    'description': 'खेत जोत्ने र माटो तयार गर्ने',
                    'instructions': [
                        'खेत सफा गर्नुहोस्',
                        'माटो गहिरो जोत्नुहोस्',
                        'ढुंगा र फोहोर हटाउनुहोस्',
                        'माटोको उर्वरता जाँच गर्नुहोस्'
                    ],
                    'tools_needed': ['हलो', 'कुदालो', 'खुर्पा'],
                    'estimated_cost': 5000
                }
            },
            'seed_treatment': {
                'nepali': {
                    'title': 'बीज उपचार',
                    'description': 'बीजलाई रोग र कीराबाट जोगाउन उपचार गर्ने',
                    'instructions': [
                        'राम्रो बीज छान्नुहोस्',
                        'फंगिसाइड ले उपचार गर्नुहोस्',
                        '२४ घण्टा छायामा सुकाउनुहोस्',
                        'ठण्डा ठाउँमा भण्डारण गर्नुहोस्'
                    ],
                    'tools_needed': ['फंगिसाइड', 'भाँडो', 'सुकाउने चटाई'],
                    'estimated_cost': 2000
                }
            },
            'irrigation': {
                'nepali': {
                    'title': 'सिंचाइ',
                    'description': 'बालीलाई आवश्यक पानी दिने',
                    'instructions': [
                        'माटोको नमी जाँच गर्नुहोस्',
                        'उचित समयमा पानी दिनुहोस्',
                        'पानी निकास को व्यवस्था गर्नुहोस्',
                        'पानीको गुणस्तर जाँच गर्नुहोस्'
                    ],
                    'tools_needed': ['पम्प', 'पाइप', 'स्प्रिंकलर'],
                    'estimated_cost': 3000
                }
            }
        }
        
        # Reminder templates
        self.reminder_templates = {
            'upcoming_activity': {
                'nepali': '{crop} को {activity} गर्ने समय आयो। {date} मा पूरा गर्नुहोस्।',
                'english': 'Time for {activity} in your {crop} field. Complete by {date}.'
            },
            'overdue_activity': {
                'nepali': 'ध्यान दिनुहोस्! {crop} को {activity} {days} दिन ढिलो भयो।',
                'english': 'Attention! {activity} for {crop} is {days} days overdue.'
            },
            'stage_transition': {
                'nepali': 'बधाई छ! {crop} {old_stage} बाट {new_stage} मा पुग्यो।',
                'english': 'Congratulations! Your {crop} has moved from {old_stage} to {new_stage}.'
            }
        }
    
    def create_crop_batch(self, farmer_id: str, crop_data: Dict[str, Any]) -> str:
        """Create a new crop batch for tracking"""
        batch_id = str(uuid.uuid4())
        
        # Calculate expected harvest date
        crop_type = crop_data['crop_type']
        lifecycle = self.crop_lifecycles.get(crop_type, self.crop_lifecycles['rice'])
        total_days = lifecycle['total_duration_days']
        
        sowing_date = datetime.fromisoformat(crop_data['sowing_date']) if isinstance(crop_data['sowing_date'], str) else crop_data['sowing_date']
        expected_harvest = sowing_date + timedelta(days=total_days)
        
        # Create initial activities
        initial_activities = self._generate_lifecycle_activities(batch_id, crop_type, sowing_date)
        
        batch = CropBatch(
            batch_id=batch_id,
            farmer_id=farmer_id,
            crop_type=crop_type,
            variety=crop_data.get('variety', 'Standard'),
            field_name=crop_data.get('field_name', f"{crop_type}_field_{batch_id[:8]}"),
            area_hectares=crop_data.get('area_hectares', 1.0),
            sowing_date=sowing_date,
            expected_harvest_date=expected_harvest,
            current_stage=CropStage.PLANNING,
            location=crop_data.get('location', {}),
            created_at=datetime.now(),
            updated_at=datetime.now(),
            stages_completed=[],
            current_activities=initial_activities[:3],  # First 3 activities
            upcoming_activities=initial_activities[3:],
            investment_total=crop_data.get('investment_budget', 50000.0),
            expenses_by_category={
                'seeds': 0.0,
                'fertilizers': 0.0,
                'pesticides': 0.0,
                'labor': 0.0,
                'equipment': 0.0,
                'irrigation': 0.0,
                'others': 0.0
            },
            yield_target=crop_data.get('yield_target', 5.0),  # tons per hectare
            actual_yield=None,
            revenue=None,
            profit_loss=None,
            health_score=85.0,  # Initial health score
            disease_incidents=[],
            treatment_history=[],
            weather_impact=[],
            market_price_at_sowing=crop_data.get('market_price', 25.0),  # NPR per kg
            current_market_price=None,
            buyers_interested=[],
            sale_contracts=[]
        )
        
        # Save batch (in real implementation, save to database)
        self._save_batch(batch)
        
        return batch_id
    
    def _generate_lifecycle_activities(self, batch_id: str, crop_type: str, start_date: datetime) -> List[Dict[str, Any]]:
        """Generate all lifecycle activities for a crop batch"""
        activities = []
        lifecycle = self.crop_lifecycles.get(crop_type, self.crop_lifecycles['rice'])
        
        current_date = start_date
        activity_id = 0
        
        for stage_name, stage_info in lifecycle['stages'].items():
            stage_duration = stage_info['duration']
            stage_activities = stage_info['activities']
            
            for activity_name in stage_activities:
                activity_id += 1
                activity = {
                    'activity_id': f"{batch_id}_{activity_id:03d}",
                    'batch_id': batch_id,
                    'stage': stage_name,
                    'activity_type': activity_name,
                    'title': self._get_activity_title(activity_name, 'nepali'),
                    'description': self._get_activity_description(activity_name, 'nepali'),
                    'instructions': self._get_activity_instructions(activity_name, 'nepali'),
                    'scheduled_date': current_date,
                    'deadline_date': current_date + timedelta(days=2),
                    'estimated_duration_hours': self._get_activity_duration(activity_name),
                    'estimated_cost': self._get_activity_cost(activity_name),
                    'priority': self._get_activity_priority(activity_name, stage_name),
                    'tools_needed': self._get_activity_tools(activity_name),
                    'weather_dependent': self._is_weather_dependent(activity_name),
                    'is_completed': False,
                    'completion_date': None,
                    'actual_cost': None,
                    'notes': '',
                    'photos': [],
                    'quality_score': None
                }
                activities.append(activity)
                
                # Move to next activity date (spacing activities appropriately)
                current_date += timedelta(days=max(1, stage_duration // len(stage_activities)))
        
        return activities
    
    def update_crop_stage(self, batch_id: str, new_stage: CropStage, completion_data: Dict[str, Any] = None) -> Dict[str, Any]:
        """Update crop to new stage with completion tracking"""
        batch = self._get_batch(batch_id)
        if not batch:
            return {'success': False, 'error': 'Batch not found'}
        
        old_stage = batch.current_stage
        batch.current_stage = new_stage
        batch.updated_at = datetime.now()
        
        # Mark stage as completed
        if old_stage.value not in batch.stages_completed:
            batch.stages_completed.append(old_stage.value)
        
        # Update activities
        self._update_stage_activities(batch, new_stage)
        
        # Calculate progress percentage
        total_stages = len(CropStage)
        progress_percentage = (len(batch.stages_completed) / total_stages) * 100
        
        # Update health score based on completion data
        if completion_data:
            batch.health_score = self._calculate_health_score(batch, completion_data)
        
        # Generate stage transition reminder
        reminder = self._create_stage_transition_reminder(batch, old_stage, new_stage)
        
        # Save updated batch
        self._save_batch(batch)
        
        return {
            'success': True,
            'batch_id': batch_id,
            'old_stage': old_stage.value,
            'new_stage': new_stage.value,
            'progress_percentage': progress_percentage,
            'health_score': batch.health_score,
            'reminder': reminder,
            'next_activities': batch.current_activities[:3]
        }
    
    def complete_activity(self, batch_id: str, activity_id: str, completion_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mark an activity as completed with results"""
        batch = self._get_batch(batch_id)
        if not batch:
            return {'success': False, 'error': 'Batch not found'}
        
        # Find and update the activity
        activity_found = False
        for activity in batch.current_activities + batch.upcoming_activities:
            if activity['activity_id'] == activity_id:
                activity['is_completed'] = True
                activity['completion_date'] = datetime.now()
                activity['actual_cost'] = completion_data.get('cost', activity['estimated_cost'])
                activity['notes'] = completion_data.get('notes', '')
                activity['quality_score'] = completion_data.get('quality_score', 85)
                activity['photos'] = completion_data.get('photos', [])
                activity_found = True
                
                # Update expenses
                category = self._get_expense_category(activity['activity_type'])
                batch.expenses_by_category[category] += activity['actual_cost']
                break
        
        if not activity_found:
            return {'success': False, 'error': 'Activity not found'}
        
        # Check if ready for next stage
        stage_completion = self._check_stage_completion(batch)
        next_stage_ready = stage_completion['ready_for_next_stage']
        
        # Update batch
        batch.updated_at = datetime.now()
        self._save_batch(batch)
        
        return {
            'success': True,
            'activity_completed': activity_id,
            'stage_completion': stage_completion,
            'next_stage_ready': next_stage_ready,
            'total_expenses': sum(batch.expenses_by_category.values()),
            'remaining_budget': batch.investment_total - sum(batch.expenses_by_category.values())
        }
    
    def get_farmer_dashboard(self, farmer_id: str) -> Dict[str, Any]:
        """Get comprehensive dashboard for farmer's crops"""
        batches = self._get_farmer_batches(farmer_id)
        
        # Calculate summary statistics
        total_batches = len(batches)
        active_batches = len([b for b in batches if b.current_stage not in [CropStage.COMPLETED, CropStage.SOLD]])
        total_area = sum(b.area_hectares for b in batches)
        total_investment = sum(b.investment_total for b in batches)
        total_expenses = sum(sum(b.expenses_by_category.values()) for b in batches)
        
        # Get pending activities across all batches
        pending_activities = []
        overdue_activities = []
        today = datetime.now()
        
        for batch in batches:
            for activity in batch.current_activities:
                if not activity['is_completed']:
                    if activity['deadline_date'] < today:
                        overdue_activities.append({
                            'batch_id': batch.batch_id,
                            'crop': batch.crop_type,
                            'field': batch.field_name,
                            'activity': activity,
                            'days_overdue': (today - activity['deadline_date']).days
                        })
                    else:
                        pending_activities.append({
                            'batch_id': batch.batch_id,
                            'crop': batch.crop_type,
                            'field': batch.field_name,
                            'activity': activity
                        })
        
        # Sort by priority and date
        pending_activities.sort(key=lambda x: (x['activity']['priority'], x['activity']['scheduled_date']))
        overdue_activities.sort(key=lambda x: x['days_overdue'], reverse=True)
        
        # Get upcoming reminders
        upcoming_reminders = self._generate_upcoming_reminders(batches)
        
        return {
            'farmer_id': farmer_id,
            'dashboard_generated': datetime.now().isoformat(),
            'summary': {
                'total_batches': total_batches,
                'active_batches': active_batches,
                'total_area_hectares': total_area,
                'total_investment': total_investment,
                'total_expenses': total_expenses,
                'remaining_budget': total_investment - total_expenses,
                'profit_loss': self._calculate_total_profit_loss(batches)
            },
            'pending_activities': pending_activities[:10],  # Top 10 pending
            'overdue_activities': overdue_activities[:5],   # Top 5 overdue
            'upcoming_reminders': upcoming_reminders[:10],
            'batch_overview': [
                {
                    'batch_id': b.batch_id,
                    'crop_type': b.crop_type,
                    'field_name': b.field_name,
                    'current_stage': b.current_stage.value,
                    'progress_percentage': (len(b.stages_completed) / len(CropStage)) * 100,
                    'health_score': b.health_score,
                    'days_since_sowing': (datetime.now() - b.sowing_date).days,
                    'days_to_harvest': (b.expected_harvest_date - datetime.now()).days,
                    'investment': b.investment_total,
                    'expenses': sum(b.expenses_by_category.values()),
                    'next_activity': b.current_activities[0]['title'] if b.current_activities and not b.current_activities[0]['is_completed'] else None
                }
                for b in batches if b.current_stage != CropStage.COMPLETED
            ]
        }
    
    def get_batch_details(self, batch_id: str) -> Dict[str, Any]:
        """Get detailed information about a specific crop batch"""
        batch = self._get_batch(batch_id)
        if not batch:
            return {'error': 'Batch not found'}
        
        # Calculate detailed analytics
        days_since_sowing = (datetime.now() - batch.sowing_date).days
        total_duration = (batch.expected_harvest_date - batch.sowing_date).days
        progress_percentage = min(100, (days_since_sowing / total_duration) * 100)
        
        # Financial analysis
        total_expenses = sum(batch.expenses_by_category.values())
        remaining_budget = batch.investment_total - total_expenses
        
        # Productivity metrics
        expected_revenue = batch.yield_target * batch.area_hectares * batch.market_price_at_sowing if batch.market_price_at_sowing else 0
        projected_profit = expected_revenue - batch.investment_total
        
        return {
            'batch_info': {
                'batch_id': batch.batch_id,
                'crop_type': batch.crop_type,
                'variety': batch.variety,
                'field_name': batch.field_name,
                'area_hectares': batch.area_hectares,
                'sowing_date': batch.sowing_date.isoformat(),
                'expected_harvest_date': batch.expected_harvest_date.isoformat(),
                'current_stage': batch.current_stage.value,
                'location': batch.location
            },
            'progress': {
                'current_stage': batch.current_stage.value,
                'stages_completed': batch.stages_completed,
                'progress_percentage': progress_percentage,
                'days_since_sowing': days_since_sowing,
                'days_to_harvest': (batch.expected_harvest_date - datetime.now()).days,
                'health_score': batch.health_score
            },
            'financial': {
                'investment_total': batch.investment_total,
                'expenses_by_category': batch.expenses_by_category,
                'total_expenses': total_expenses,
                'remaining_budget': remaining_budget,
                'budget_utilization_percentage': (total_expenses / batch.investment_total) * 100,
                'expected_revenue': expected_revenue,
                'projected_profit': projected_profit,
                'roi_percentage': (projected_profit / batch.investment_total) * 100 if batch.investment_total > 0 else 0
            },
            'activities': {
                'current_activities': [a for a in batch.current_activities if not a['is_completed']],
                'completed_activities': [a for a in batch.current_activities if a['is_completed']],
                'upcoming_activities': batch.upcoming_activities[:5],
                'overdue_count': len([a for a in batch.current_activities if not a['is_completed'] and a['deadline_date'] < datetime.now()])
            },
            'health_tracking': {
                'health_score': batch.health_score,
                'disease_incidents': batch.disease_incidents,
                'treatment_history': batch.treatment_history,
                'weather_impact': batch.weather_impact
            },
            'market_info': {
                'market_price_at_sowing': batch.market_price_at_sowing,
                'current_market_price': batch.current_market_price,
                'price_trend': self._calculate_price_trend(batch),
                'buyers_interested': batch.buyers_interested,
                'sale_contracts': batch.sale_contracts
            }
        }
    
    def generate_reminders(self, farmer_id: str, language: str = 'nepali') -> List[Dict[str, Any]]:
        """Generate intelligent reminders for farmer based on crops and calendar"""
        reminders = []
        batches = self._get_farmer_batches(farmer_id)
        today = datetime.now()
        
        for batch in batches:
            # Activity reminders
            for activity in batch.current_activities:
                if not activity['is_completed']:
                    days_until_deadline = (activity['deadline_date'] - today).days
                    
                    if days_until_deadline < 0:
                        # Overdue reminder
                        reminder = {
                            'type': 'overdue_activity',
                            'priority': 'high',
                            'batch_id': batch.batch_id,
                            'crop': batch.crop_type,
                            'field': batch.field_name,
                            'activity': activity['title'],
                            'message': self.reminder_templates['overdue_activity'][language].format(
                                crop=batch.crop_type,
                                activity=activity['title'],
                                days=abs(days_until_deadline)
                            ),
                            'action_required': True,
                            'deadline_passed': True,
                            'days_overdue': abs(days_until_deadline)
                        }
                    elif days_until_deadline <= 2:
                        # Upcoming reminder
                        reminder = {
                            'type': 'upcoming_activity',
                            'priority': 'medium',
                            'batch_id': batch.batch_id,
                            'crop': batch.crop_type,
                            'field': batch.field_name,
                            'activity': activity['title'],
                            'message': self.reminder_templates['upcoming_activity'][language].format(
                                crop=batch.crop_type,
                                activity=activity['title'],
                                date=activity['deadline_date'].strftime('%Y-%m-%d')
                            ),
                            'action_required': True,
                            'deadline_passed': False,
                            'days_remaining': days_until_deadline
                        }
                    else:
                        continue
                    
                    reminders.append(reminder)
            
            # Stage transition reminders
            stage_readiness = self._check_stage_completion(batch)
            if stage_readiness['ready_for_next_stage']:
                next_stage = self._get_next_stage(batch.current_stage)
                if next_stage:
                    reminder = {
                        'type': 'stage_transition',
                        'priority': 'medium',
                        'batch_id': batch.batch_id,
                        'crop': batch.crop_type,
                        'field': batch.field_name,
                        'message': f"{batch.crop_type} can move to {next_stage.value} stage",
                        'action_required': False,
                        'next_stage': next_stage.value
                    }
                    reminders.append(reminder)
            
            # Harvest reminders
            days_to_harvest = (batch.expected_harvest_date - today).days
            if 0 <= days_to_harvest <= 7:
                reminder = {
                    'type': 'harvest_ready',
                    'priority': 'high',
                    'batch_id': batch.batch_id,
                    'crop': batch.crop_type,
                    'field': batch.field_name,
                    'message': f"{batch.crop_type} will be ready for harvest in {days_to_harvest} days",
                    'action_required': True,
                    'days_to_harvest': days_to_harvest
                }
                reminders.append(reminder)
        
        # Sort reminders by priority and urgency
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        reminders.sort(key=lambda x: (priority_order.get(x['priority'], 2), x.get('days_overdue', 0)), reverse=True)
        
        return reminders
    
    # Helper methods
    def _get_activity_title(self, activity_name: str, language: str) -> str:
        """Get localized activity title"""
        template = self.activity_templates.get(activity_name)
        if template and language in template:
            return template[language]['title']
        return activity_name.replace('_', ' ').title()
    
    def _get_activity_description(self, activity_name: str, language: str) -> str:
        """Get localized activity description"""
        template = self.activity_templates.get(activity_name)
        if template and language in template:
            return template[language]['description']
        return f"Perform {activity_name.replace('_', ' ')}"
    
    def _get_activity_instructions(self, activity_name: str, language: str) -> List[str]:
        """Get localized activity instructions"""
        template = self.activity_templates.get(activity_name)
        if template and language in template:
            return template[language]['instructions']
        return []
    
    def _get_activity_duration(self, activity_name: str) -> int:
        """Get estimated duration in hours"""
        duration_map = {
            'land_preparation': 8,
            'seed_treatment': 4,
            'sowing': 6,
            'irrigation': 2,
            'fertilization': 3,
            'weeding': 6,
            'pest_control': 2,
            'harvesting': 8
        }
        return duration_map.get(activity_name, 4)
    
    def _get_activity_cost(self, activity_name: str) -> float:
        """Get estimated cost"""
        template = self.activity_templates.get(activity_name)
        if template and 'nepali' in template:
            return template['nepali'].get('estimated_cost', 1000.0)
        
        cost_map = {
            'land_preparation': 5000,
            'seed_treatment': 2000,
            'sowing': 3000,
            'irrigation': 1500,
            'fertilization': 4000,
            'weeding': 2500,
            'pest_control': 3500,
            'harvesting': 6000
        }
        return cost_map.get(activity_name, 1000.0)
    
    def _get_activity_priority(self, activity_name: str, stage_name: str) -> str:
        """Determine activity priority"""
        high_priority = ['sowing', 'irrigation', 'pest_control', 'harvesting']
        medium_priority = ['fertilization', 'weeding', 'disease_treatment']
        
        if activity_name in high_priority:
            return 'high'
        elif activity_name in medium_priority:
            return 'medium'
        else:
            return 'low'
    
    def _get_activity_tools(self, activity_name: str) -> List[str]:
        """Get tools needed for activity"""
        template = self.activity_templates.get(activity_name)
        if template and 'nepali' in template:
            return template['nepali'].get('tools_needed', [])
        return []
    
    def _is_weather_dependent(self, activity_name: str) -> bool:
        """Check if activity is weather dependent"""
        weather_dependent = ['sowing', 'irrigation', 'pest_control', 'harvesting', 'land_preparation']
        return activity_name in weather_dependent
    
    def _get_expense_category(self, activity_type: str) -> str:
        """Map activity to expense category"""
        category_map = {
            'seed_treatment': 'seeds',
            'sowing': 'seeds',
            'fertilization': 'fertilizers',
            'pest_control': 'pesticides',
            'disease_treatment': 'pesticides',
            'irrigation': 'irrigation',
            'weeding': 'labor',
            'harvesting': 'labor'
        }
        return category_map.get(activity_type, 'others')
    
    # Database simulation methods (replace with actual database operations)
    def _save_batch(self, batch: CropBatch):
        """Save batch to database (simulated)"""
        # In real implementation, save to database
        pass
    
    def _get_batch(self, batch_id: str) -> Optional[CropBatch]:
        """Get batch from database (simulated)"""
        # In real implementation, query from database
        # For now, return a mock batch
        return None
    
    def _get_farmer_batches(self, farmer_id: str) -> List[CropBatch]:
        """Get all batches for a farmer (simulated)"""
        # In real implementation, query from database
        return []
    
    def _check_stage_completion(self, batch: CropBatch) -> Dict[str, Any]:
        """Check if current stage activities are completed"""
        current_activities = [a for a in batch.current_activities if not a['is_completed']]
        total_current = len(batch.current_activities)
        completed_current = total_current - len(current_activities)
        
        completion_percentage = (completed_current / total_current) * 100 if total_current > 0 else 100
        ready_for_next = completion_percentage >= 80  # 80% completion threshold
        
        return {
            'completion_percentage': completion_percentage,
            'ready_for_next_stage': ready_for_next,
            'remaining_activities': len(current_activities),
            'completed_activities': completed_current
        }
    
    def _get_next_stage(self, current_stage: CropStage) -> Optional[CropStage]:
        """Get the next stage in crop lifecycle"""
        stages = list(CropStage)
        try:
            current_index = stages.index(current_stage)
            if current_index < len(stages) - 1:
                return stages[current_index + 1]
        except ValueError:
            pass
        return None

# Global instance
crop_lifecycle_tracker = CropLifecycleTracker()

# Export for use in other modules
__all__ = ['CropLifecycleTracker', 'CropBatch', 'FarmActivity', 'CropStage', 'ActivityType', 'crop_lifecycle_tracker']
