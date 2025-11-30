#!/usr/bin/env python3
"""
Flask API endpoints for Crop Lifecycle Tracking - "My Farm" Feature
Complete farm management from seed to sales with intelligent reminders
"""

from flask import Flask, request, jsonify
from datetime import datetime, timedelta
import uuid
import json
from typing import Dict, Any, List

# Import our crop lifecycle modules
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from crop_lifecycle import crop_lifecycle_tracker, CropStage, ActivityType
from crop_lifecycle_db import lifecycle_db
from calendar_service import IndigenousCalendarService
from weather_service import WeatherService
from sms_service import SMSService

# Initialize services
calendar_service = IndigenousCalendarService()
weather_service = WeatherService()
sms_service = SMSService()

def init_crop_lifecycle_routes(app: Flask):
    """Initialize crop lifecycle tracking routes"""
    
    @app.route('/api/v2/farm/batches', methods=['POST'])
    def create_crop_batch():
        """Create a new crop batch for tracking"""
        try:
            data = request.json
            farmer_id = data.get('farmer_id')
            
            if not farmer_id:
                return jsonify({'error': 'Farmer ID is required'}), 400
            
            # Generate batch ID
            batch_id = str(uuid.uuid4())
            
            # Prepare batch data
            batch_data = {
                'batch_id': batch_id,
                'farmer_id': farmer_id,
                'crop_type': data.get('crop_type', 'rice'),
                'variety': data.get('variety', 'Standard'),
                'field_name': data.get('field_name', f"Field_{batch_id[:8]}"),
                'area_hectares': float(data.get('area_hectares', 1.0)),
                'sowing_date': data.get('sowing_date', datetime.now().isoformat()),
                'investment_total': float(data.get('investment_budget', 50000.0)),
                'yield_target': float(data.get('yield_target', 5.0)),
                'location': data.get('location', {}),
                'market_price_at_sowing': data.get('current_market_price', 25.0)
            }
            
            # Calculate expected harvest date
            crop_lifecycles = crop_lifecycle_tracker.crop_lifecycles
            crop_type = batch_data['crop_type']
            lifecycle = crop_lifecycles.get(crop_type, crop_lifecycles['rice'])
            total_days = lifecycle['total_duration_days']
            
            sowing_date = datetime.fromisoformat(batch_data['sowing_date']) if isinstance(batch_data['sowing_date'], str) else batch_data['sowing_date']
            batch_data['expected_harvest_date'] = (sowing_date + timedelta(days=total_days)).isoformat()
            batch_data['current_stage'] = 'planning'
            batch_data['sowing_date'] = sowing_date.isoformat()
            
            # Save to database
            lifecycle_db.create_crop_batch(batch_data)
            
            # Generate initial activities
            activities = crop_lifecycle_tracker._generate_lifecycle_activities(batch_id, crop_type, sowing_date)
            
            # Save first 5 activities
            for activity in activities[:5]:
                activity['batch_id'] = batch_id
                lifecycle_db.create_farm_activity(activity)
            
            # Create initial reminders
            first_activity = activities[0] if activities else None
            if first_activity:
                reminder_data = {
                    'reminder_id': str(uuid.uuid4()),
                    'farmer_id': farmer_id,
                    'batch_id': batch_id,
                    'activity_id': first_activity['activity_id'],
                    'reminder_type': 'upcoming_activity',
                    'priority': 'medium',
                    'title': f"Start {batch_data['crop_type']} farming",
                    'message': f"Time to start {first_activity['title']} for your {batch_data['crop_type']} crop",
                    'scheduled_for': datetime.now() + timedelta(hours=1),
                    'language': 'nepali',
                    'action_required': True
                }
                lifecycle_db.create_reminder(reminder_data)
            
            return jsonify({
                'success': True,
                'batch_id': batch_id,
                'message': f'{crop_type.title()} batch created successfully',
                'expected_harvest': batch_data['expected_harvest_date'],
                'initial_activities': activities[:3],
                'total_duration_days': total_days
            })
            
        except Exception as e:
            return jsonify({'error': f'Failed to create crop batch: {str(e)}'}), 500
    
    @app.route('/api/v2/farm/dashboard/<farmer_id>', methods=['GET'])
    def get_farmer_dashboard(farmer_id: str):
        """Get comprehensive dashboard for farmer's crops"""
        try:
            # Get dashboard summary from database
            summary = lifecycle_db.get_farmer_dashboard_data(farmer_id)
            
            # Get active batches
            batches = lifecycle_db.get_farmer_batches(farmer_id, active_only=True)
            
            # Get pending activities
            pending_activities = lifecycle_db.get_farmer_pending_activities(farmer_id, days_ahead=7)
            
            # Get reminders
            reminders = lifecycle_db.get_pending_reminders(farmer_id)
            
            # Calculate additional metrics
            overdue_count = sum(1 for activity in pending_activities 
                              if datetime.fromisoformat(activity['deadline_date']) < datetime.now())
            
            # Get current weather for farming advice
            location = batches[0]['location_data'] if batches and batches[0].get('location_data') else {'city': 'Pokhara'}
            current_weather = weather_service.get_current_weather(location.get('city', 'Pokhara'))
            
            # Get calendar recommendations
            today = datetime.now()
            calendar_advice = calendar_service.get_farming_advice_for_date(today, 'nepali')
            
            dashboard = {
                'farmer_id': farmer_id,
                'generated_at': datetime.now().isoformat(),
                'summary': {
                    'total_batches': summary.get('total_batches', 0),
                    'active_batches': summary.get('active_batches', 0),
                    'total_area_hectares': round(summary.get('total_area', 0.0), 2),
                    'total_investment': summary.get('total_investment', 0.0),
                    'total_expenses': summary.get('total_expenses', 0.0),
                    'remaining_budget': summary.get('total_investment', 0.0) - summary.get('total_expenses', 0.0),
                    'avg_health_score': round(summary.get('avg_health_score', 85.0), 1),
                    'pending_activities': summary.get('pending_activities', 0),
                    'overdue_activities': overdue_count
                },
                'crop_batches': [
                    {
                        'batch_id': batch['batch_id'],
                        'crop_type': batch['crop_type'],
                        'variety': batch['variety'],
                        'field_name': batch['field_name'],
                        'area_hectares': batch['area_hectares'],
                        'current_stage': batch['current_stage'],
                        'sowing_date': batch['sowing_date'],
                        'expected_harvest_date': batch['expected_harvest_date'],
                        'days_since_sowing': (datetime.now() - datetime.fromisoformat(batch['sowing_date'])).days,
                        'days_to_harvest': (datetime.fromisoformat(batch['expected_harvest_date']) - datetime.now()).days,
                        'health_score': batch['health_score'],
                        'progress_percentage': batch.get('progress_percentage', 0),
                        'total_expenses': (batch.get('expenses_seeds', 0) + batch.get('expenses_fertilizers', 0) + 
                                         batch.get('expenses_pesticides', 0) + batch.get('expenses_labor', 0) + 
                                         batch.get('expenses_equipment', 0) + batch.get('expenses_irrigation', 0) + 
                                         batch.get('expenses_others', 0)),
                        'investment_total': batch['investment_total']
                    }
                    for batch in batches
                ],
                'pending_activities': [
                    {
                        'activity_id': activity['activity_id'],
                        'batch_id': activity['batch_id'],
                        'crop_type': activity['crop_type'],
                        'field_name': activity['field_name'],
                        'title': activity['title'],
                        'description': activity['description'],
                        'scheduled_date': activity['scheduled_date'],
                        'deadline_date': activity['deadline_date'],
                        'priority': activity['priority'],
                        'estimated_cost': activity['estimated_cost'],
                        'is_overdue': datetime.fromisoformat(activity['deadline_date']) < datetime.now(),
                        'days_remaining': (datetime.fromisoformat(activity['deadline_date']) - datetime.now()).days
                    }
                    for activity in pending_activities[:10]
                ],
                'reminders': [
                    {
                        'reminder_id': reminder['reminder_id'],
                        'type': reminder['reminder_type'],
                        'priority': reminder['priority'],
                        'title': reminder['title'],
                        'message': reminder['message'],
                        'action_required': bool(reminder['action_required']),
                        'scheduled_for': reminder['scheduled_for']
                    }
                    for reminder in reminders[:5]
                ],
                'weather_info': current_weather,
                'calendar_advice': calendar_advice,
                'recommendations': _generate_farmer_recommendations(batches, pending_activities, current_weather)
            }
            
            return jsonify(dashboard)
            
        except Exception as e:
            return jsonify({'error': f'Failed to get farmer dashboard: {str(e)}'}), 500
    
    @app.route('/api/v2/farm/batch/<batch_id>', methods=['GET'])
    def get_batch_details(batch_id: str):
        """Get detailed information about a specific crop batch"""
        try:
            # Get batch from database
            batch = lifecycle_db.get_crop_batch(batch_id)
            if not batch:
                return jsonify({'error': 'Batch not found'}), 404
            
            # Get all activities for this batch
            activities = lifecycle_db.get_batch_activities(batch_id, include_completed=True)
            
            # Calculate metrics
            days_since_sowing = (datetime.now() - datetime.fromisoformat(batch['sowing_date'])).days
            days_to_harvest = (datetime.fromisoformat(batch['expected_harvest_date']) - datetime.now()).days
            
            total_expenses = (batch.get('expenses_seeds', 0) + batch.get('expenses_fertilizers', 0) + 
                            batch.get('expenses_pesticides', 0) + batch.get('expenses_labor', 0) + 
                            batch.get('expenses_equipment', 0) + batch.get('expenses_irrigation', 0) + 
                            batch.get('expenses_others', 0))
            
            # Get current market price
            current_market_price = lifecycle_db.get_latest_market_price(batch['crop_type'])
            
            # Calculate financial projections
            expected_yield = batch.get('yield_target', 5.0) * batch['area_hectares']
            expected_revenue = expected_yield * 1000 * (current_market_price or batch.get('market_price_at_sowing', 25.0))  # kg to tons
            projected_profit = expected_revenue - batch['investment_total']
            
            batch_details = {
                'batch_info': {
                    'batch_id': batch['batch_id'],
                    'farmer_id': batch['farmer_id'],
                    'crop_type': batch['crop_type'],
                    'variety': batch['variety'],
                    'field_name': batch['field_name'],
                    'area_hectares': batch['area_hectares'],
                    'sowing_date': batch['sowing_date'],
                    'expected_harvest_date': batch['expected_harvest_date'],
                    'actual_harvest_date': batch.get('actual_harvest_date'),
                    'current_stage': batch['current_stage'],
                    'location': batch.get('location_data', {})
                },
                'progress': {
                    'current_stage': batch['current_stage'],
                    'progress_percentage': batch.get('progress_percentage', 0),
                    'days_since_sowing': days_since_sowing,
                    'days_to_harvest': days_to_harvest,
                    'health_score': batch['health_score'],
                    'stages_completed': batch.get('stages_completed', [])
                },
                'financial': {
                    'investment_total': batch['investment_total'],
                    'expenses_by_category': {
                        'seeds': batch.get('expenses_seeds', 0),
                        'fertilizers': batch.get('expenses_fertilizers', 0),
                        'pesticides': batch.get('expenses_pesticides', 0),
                        'labor': batch.get('expenses_labor', 0),
                        'equipment': batch.get('expenses_equipment', 0),
                        'irrigation': batch.get('expenses_irrigation', 0),
                        'others': batch.get('expenses_others', 0)
                    },
                    'total_expenses': total_expenses,
                    'remaining_budget': batch['investment_total'] - total_expenses,
                    'budget_utilization_percentage': (total_expenses / batch['investment_total']) * 100 if batch['investment_total'] > 0 else 0,
                    'expected_revenue': expected_revenue,
                    'projected_profit': projected_profit,
                    'roi_percentage': (projected_profit / batch['investment_total']) * 100 if batch['investment_total'] > 0 else 0
                },
                'activities': {
                    'total_activities': len(activities),
                    'completed_activities': len([a for a in activities if a['is_completed']]),
                    'pending_activities': len([a for a in activities if not a['is_completed']]),
                    'overdue_activities': len([a for a in activities if not a['is_completed'] and 
                                             datetime.fromisoformat(a['deadline_date']) < datetime.now()]),
                    'upcoming_activities': [
                        {
                            'activity_id': activity['activity_id'],
                            'title': activity['title'],
                            'description': activity['description'],
                            'scheduled_date': activity['scheduled_date'],
                            'deadline_date': activity['deadline_date'],
                            'priority': activity['priority'],
                            'estimated_cost': activity['estimated_cost'],
                            'stage': activity['stage']
                        }
                        for activity in activities if not activity['is_completed']
                    ][:5],
                    'recent_completed': [
                        {
                            'activity_id': activity['activity_id'],
                            'title': activity['title'],
                            'completed_date': activity['completed_date'],
                            'actual_cost': activity['actual_cost'],
                            'quality_score': activity['quality_score'],
                            'stage': activity['stage']
                        }
                        for activity in activities if activity['is_completed'] and activity['completed_date']
                    ][-5:]  # Last 5 completed activities
                },
                'health_tracking': {
                    'health_score': batch['health_score'],
                    'disease_incidents': batch.get('disease_incidents', []),
                    'treatment_history': batch.get('treatment_history', []),
                    'weather_impact': batch.get('weather_impact', [])
                },
                'market_info': {
                    'market_price_at_sowing': batch.get('market_price_at_sowing'),
                    'current_market_price': current_market_price,
                    'price_change_percentage': ((current_market_price - batch.get('market_price_at_sowing', 25)) / 
                                               batch.get('market_price_at_sowing', 25)) * 100 if current_market_price and batch.get('market_price_at_sowing') else 0,
                    'yield_target': batch.get('yield_target'),
                    'actual_yield': batch.get('actual_yield'),
                    'quality_grade': batch.get('quality_grade')
                }
            }
            
            return jsonify(batch_details)
            
        except Exception as e:
            return jsonify({'error': f'Failed to get batch details: {str(e)}'}), 500
    
    @app.route('/api/v2/farm/batch/<batch_id>/stage', methods=['PUT'])
    def update_crop_stage(batch_id: str):
        """Update crop to new stage"""
        try:
            data = request.json
            new_stage = data.get('new_stage')
            completion_data = data.get('completion_data', {})
            
            if not new_stage:
                return jsonify({'error': 'New stage is required'}), 400
            
            # Get batch
            batch = lifecycle_db.get_crop_batch(batch_id)
            if not batch:
                return jsonify({'error': 'Batch not found'}), 404
            
            # Update stage in database
            updates = {
                'current_stage': new_stage,
                'updated_at': datetime.now()
            }
            
            # Update stages completed
            stages_completed = batch.get('stages_completed', [])
            if batch['current_stage'] not in stages_completed:
                stages_completed.append(batch['current_stage'])
                updates['stages_completed'] = stages_completed
            
            # Calculate progress percentage
            total_stages = len(CropStage)
            progress_percentage = (len(stages_completed) / total_stages) * 100
            updates['progress_percentage'] = progress_percentage
            
            lifecycle_db.update_crop_batch(batch_id, updates)
            
            # Create stage transition reminder
            reminder_data = {
                'reminder_id': str(uuid.uuid4()),
                'farmer_id': batch['farmer_id'],
                'batch_id': batch_id,
                'reminder_type': 'stage_transition',
                'priority': 'medium',
                'title': f"{batch['crop_type']} stage updated",
                'message': f"Your {batch['crop_type']} has moved to {new_stage} stage",
                'scheduled_for': datetime.now(),
                'language': 'nepali'
            }
            lifecycle_db.create_reminder(reminder_data)
            
            return jsonify({
                'success': True,
                'batch_id': batch_id,
                'old_stage': batch['current_stage'],
                'new_stage': new_stage,
                'progress_percentage': progress_percentage,
                'message': f'Crop stage updated to {new_stage}'
            })
            
        except Exception as e:
            return jsonify({'error': f'Failed to update crop stage: {str(e)}'}), 500
    
    @app.route('/api/v2/farm/activity/<activity_id>/complete', methods=['PUT'])
    def complete_activity(activity_id: str):
        """Mark an activity as completed"""
        try:
            data = request.json
            
            # Get activity from database
            with lifecycle_db.get_connection() as conn:
                cursor = conn.execute('SELECT * FROM farm_activities WHERE activity_id = ?', (activity_id,))
                activity = cursor.fetchone()
                
                if not activity:
                    return jsonify({'error': 'Activity not found'}), 404
                
                activity = dict(activity)
            
            # Update activity as completed
            updates = {
                'is_completed': True,
                'completed_date': datetime.now(),
                'actual_cost': data.get('actual_cost', activity['estimated_cost']),
                'actual_duration_hours': data.get('actual_duration_hours', activity['estimated_duration_hours']),
                'quality_score': data.get('quality_score', 85),
                'notes': data.get('notes', ''),
                'photos': data.get('photos', []),
                'results': data.get('results', {}),
                'updated_at': datetime.now()
            }
            
            lifecycle_db.update_activity(activity_id, updates)
            
            # Update batch expenses
            batch = lifecycle_db.get_crop_batch(activity['batch_id'])
            if batch:
                expense_category = f"expenses_{crop_lifecycle_tracker._get_expense_category(activity['activity_type'])}"
                current_expense = batch.get(expense_category, 0)
                batch_updates = {
                    expense_category: current_expense + updates['actual_cost']
                }
                lifecycle_db.update_crop_batch(activity['batch_id'], batch_updates)
            
            # Check if ready for next stage
            batch_activities = lifecycle_db.get_batch_activities(activity['batch_id'], include_completed=False)
            current_stage_activities = [a for a in batch_activities if a['stage'] == batch['current_stage']]
            completed_current_stage = len([a for a in current_stage_activities if a['is_completed']])
            total_current_stage = len(current_stage_activities)
            
            stage_completion_percentage = (completed_current_stage / total_current_stage) * 100 if total_current_stage > 0 else 100
            next_stage_ready = stage_completion_percentage >= 80
            
            return jsonify({
                'success': True,
                'activity_id': activity_id,
                'completed_date': updates['completed_date'].isoformat(),
                'actual_cost': updates['actual_cost'],
                'stage_completion_percentage': stage_completion_percentage,
                'next_stage_ready': next_stage_ready,
                'message': f"Activity '{activity['title']}' completed successfully"
            })
            
        except Exception as e:
            return jsonify({'error': f'Failed to complete activity: {str(e)}'}), 500
    
    @app.route('/api/v2/farm/reminders/<farmer_id>', methods=['GET'])
    def get_farmer_reminders(farmer_id: str):
        """Get reminders for farmer with location and calendar context"""
        try:
            # Get farmer's batches for location context
            batches = lifecycle_db.get_farmer_batches(farmer_id)
            location = batches[0]['location_data'] if batches and batches[0].get('location_data') else {'city': 'Pokhara'}
            
            # Get current weather
            current_weather = weather_service.get_current_weather(location.get('city', 'Pokhara'))
            
            # Get calendar-based reminders
            today = datetime.now()
            calendar_advice = calendar_service.get_farming_advice_for_date(today, 'nepali')
            
            # Get database reminders
            db_reminders = lifecycle_db.get_pending_reminders(farmer_id)
            
            # Get activity-based reminders
            pending_activities = lifecycle_db.get_farmer_pending_activities(farmer_id, days_ahead=7)
            
            # Generate intelligent reminders
            intelligent_reminders = []
            
            # Weather-based reminders
            if current_weather.get('weather') == 'rain':
                intelligent_reminders.append({
                    'type': 'weather_alert',
                    'priority': 'high',
                    'title': 'पानी परेको चेतावनी',
                    'message': 'आज पानी पर्ने सम्भावना छ। बाहिरको काम स्थगित गर्नुहोस्।',
                    'action_required': False,
                    'weather_dependent': True
                })
            elif current_weather.get('temperature', 0) > 35:
                intelligent_reminders.append({
                    'type': 'heat_alert',
                    'priority': 'medium',
                    'title': 'धेरै गर्मी',
                    'message': 'आज धेरै गर्मी छ। सिंचाइमा विशेष ध्यान दिनुहोस्।',
                    'action_required': True,
                    'weather_dependent': True
                })
            
            # Calendar-based reminders
            if calendar_advice.get('advice'):
                intelligent_reminders.append({
                    'type': 'calendar_advice',
                    'priority': 'medium',
                    'title': 'पारम्परिक सल्लाह',
                    'message': calendar_advice['advice'],
                    'action_required': False,
                    'calendar_based': True
                })
            
            # Activity deadline reminders
            for activity in pending_activities:
                deadline = datetime.fromisoformat(activity['deadline_date'])
                days_remaining = (deadline - datetime.now()).days
                
                if days_remaining < 0:
                    intelligent_reminders.append({
                        'type': 'overdue_activity',
                        'priority': 'high',
                        'title': f"{activity['title']} ढिलो भयो",
                        'message': f"{activity['crop_type']} को {activity['title']} {abs(days_remaining)} दिन ढिलो भयो।",
                        'action_required': True,
                        'activity_id': activity['activity_id'],
                        'batch_id': activity['batch_id']
                    })
                elif days_remaining <= 1:
                    intelligent_reminders.append({
                        'type': 'urgent_activity',
                        'priority': 'high',
                        'title': f"{activity['title']} गर्ने समय",
                        'message': f"आज वा भोलि {activity['crop_type']} को {activity['title']} पूरा गर्नुहोस्।",
                        'action_required': True,
                        'activity_id': activity['activity_id'],
                        'batch_id': activity['batch_id']
                    })
            
            # Market price reminders (simulate - in real implementation, connect to market API)
            for batch in batches:
                if batch['current_stage'] in ['fruit_development', 'maturation', 'harvest_ready']:
                    intelligent_reminders.append({
                        'type': 'market_info',
                        'priority': 'medium',
                        'title': f"{batch['crop_type']} को बजार मूल्य",
                        'message': f"आजको {batch['crop_type']} को मूल्य प्रति केजी रु. २७ छ।",
                        'action_required': False,
                        'batch_id': batch['batch_id']
                    })
            
            # Combine all reminders
            all_reminders = []
            
            # Add database reminders
            for reminder in db_reminders:
                all_reminders.append({
                    'reminder_id': reminder['reminder_id'],
                    'type': reminder['reminder_type'],
                    'priority': reminder['priority'],
                    'title': reminder['title'],
                    'message': reminder['message'],
                    'scheduled_for': reminder['scheduled_for'],
                    'action_required': bool(reminder['action_required']),
                    'batch_id': reminder.get('batch_id'),
                    'activity_id': reminder.get('activity_id'),
                    'source': 'database'
                })
            
            # Add intelligent reminders
            for reminder in intelligent_reminders:
                all_reminders.append({
                    'reminder_id': str(uuid.uuid4()),
                    'source': 'intelligent',
                    **reminder
                })
            
            # Sort by priority and urgency
            priority_order = {'high': 0, 'medium': 1, 'low': 2}
            all_reminders.sort(key=lambda x: priority_order.get(x['priority'], 2))
            
            return jsonify({
                'farmer_id': farmer_id,
                'generated_at': datetime.now().isoformat(),
                'total_reminders': len(all_reminders),
                'high_priority': len([r for r in all_reminders if r['priority'] == 'high']),
                'action_required': len([r for r in all_reminders if r.get('action_required', False)]),
                'reminders': all_reminders[:20],  # Top 20 reminders
                'weather_context': current_weather,
                'calendar_context': calendar_advice,
                'location': location
            })
            
        except Exception as e:
            return jsonify({'error': f'Failed to get reminders: {str(e)}'}), 500
    
    @app.route('/api/v2/farm/market-prices', methods=['GET'])
    def get_market_prices():
        """Get current market prices for crops"""
        try:
            crop_type = request.args.get('crop_type')
            location = request.args.get('location', 'Pokhara')
            
            if crop_type:
                price = lifecycle_db.get_latest_market_price(crop_type, location)
                return jsonify({
                    'crop_type': crop_type,
                    'location': location,
                    'price_per_kg': price,
                    'currency': 'NPR',
                    'updated_at': datetime.now().isoformat()
                })
            else:
                # Get prices for all major crops (simulated data)
                crops = ['rice', 'wheat', 'maize', 'potato', 'tomato']
                prices = {}
                
                for crop in crops:
                    price = lifecycle_db.get_latest_market_price(crop, location)
                    if not price:
                        # Simulated prices if not in database
                        base_prices = {'rice': 28, 'wheat': 32, 'maize': 25, 'potato': 35, 'tomato': 45}
                        price = base_prices.get(crop, 30)
                        # Update database with simulated price
                        lifecycle_db.update_market_price(crop, 'standard', location, price, 'simulated')
                    
                    prices[crop] = price
                
                return jsonify({
                    'location': location,
                    'prices': prices,
                    'currency': 'NPR',
                    'updated_at': datetime.now().isoformat()
                })
                
        except Exception as e:
            return jsonify({'error': f'Failed to get market prices: {str(e)}'}), 500

def _generate_farmer_recommendations(batches: List[Dict], pending_activities: List[Dict], weather: Dict) -> List[str]:
    """Generate intelligent recommendations for farmer"""
    recommendations = []
    
    if not batches:
        return ['स्वागतम! आफ्नो पहिलो बाली सुरु गर्न नयाँ batch बनाउनुहोस्।']
    
    # Activity-based recommendations
    overdue_count = len([a for a in pending_activities 
                        if datetime.fromisoformat(a['deadline_date']) < datetime.now()])
    
    if overdue_count > 0:
        recommendations.append(f'{overdue_count} वटा काम ढिलो भएको छ। तुरुन्त पूरा गर्नुहोस्।')
    
    # Weather-based recommendations
    if weather.get('weather') == 'rain':
        recommendations.append('पानी पर्ने सम्भावना छ। घर भित्र काम गर्नुहोस्।')
    elif weather.get('temperature', 0) > 30:
        recommendations.append('आज गर्मी छ। बिहान वा बेलुका खेतको काम गर्नुहोस्।')
    
    # Stage-based recommendations
    harvest_ready = len([b for b in batches if b['current_stage'] in ['maturation', 'harvest_ready']])
    if harvest_ready > 0:
        recommendations.append(f'{harvest_ready} वटा बाली फसल काट्न तयार छ।')
    
    # Financial recommendations
    total_expenses = sum(
        (b.get('expenses_seeds', 0) + b.get('expenses_fertilizers', 0) + 
         b.get('expenses_pesticides', 0) + b.get('expenses_labor', 0) + 
         b.get('expenses_equipment', 0) + b.get('expenses_irrigation', 0) + 
         b.get('expenses_others', 0))
        for b in batches
    )
    total_budget = sum(b['investment_total'] for b in batches)
    
    if total_expenses > total_budget * 0.8:
        recommendations.append('बजेट सकिँदै छ। खर्च नियन्त्रण गर्नुहोस्।')
    
    if not recommendations:
        recommendations.append('सबै ठीक छ! नियमित रूपमा आफ्नो बाली हेर्न जारी राख्नुहोस्।')
    
    return recommendations

# Export function for main app
__all__ = ['init_crop_lifecycle_routes']
