#!/usr/bin/env python3
"""
Database schema and operations for Crop Lifecycle Tracking
"""

import sqlite3
import json
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional
from contextlib import contextmanager

class CropLifecycleDatabase:
    """Database operations for crop lifecycle tracking"""
    
    def __init__(self, db_path: str = "agrisathi.db"):
        self.db_path = db_path
        self.init_database()
    
    @contextmanager
    def get_connection(self):
        """Context manager for database connections"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable dict-like access
        try:
            yield conn
        finally:
            conn.close()
    
    def init_database(self):
        """Initialize database with crop lifecycle tables"""
        with self.get_connection() as conn:
            # Crop batches table
            conn.execute('''
                CREATE TABLE IF NOT EXISTS crop_batches (
                    batch_id TEXT PRIMARY KEY,
                    farmer_id TEXT NOT NULL,
                    crop_type TEXT NOT NULL,
                    variety TEXT NOT NULL,
                    field_name TEXT NOT NULL,
                    area_hectares REAL NOT NULL,
                    sowing_date TIMESTAMP NOT NULL,
                    expected_harvest_date TIMESTAMP NOT NULL,
                    actual_harvest_date TIMESTAMP NULL,
                    current_stage TEXT NOT NULL,
                    location_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    -- Progress tracking
                    stages_completed TEXT,  -- JSON array
                    progress_percentage REAL DEFAULT 0,
                    health_score REAL DEFAULT 85.0,
                    
                    -- Financial tracking
                    investment_total REAL NOT NULL,
                    expenses_seeds REAL DEFAULT 0,
                    expenses_fertilizers REAL DEFAULT 0,
                    expenses_pesticides REAL DEFAULT 0,
                    expenses_labor REAL DEFAULT 0,
                    expenses_equipment REAL DEFAULT 0,
                    expenses_irrigation REAL DEFAULT 0,
                    expenses_others REAL DEFAULT 0,
                    
                    -- Yield tracking
                    yield_target REAL,
                    actual_yield REAL NULL,
                    quality_grade TEXT NULL,
                    
                    -- Market tracking
                    market_price_at_sowing REAL,
                    sale_price REAL NULL,
                    revenue REAL NULL,
                    profit_loss REAL NULL,
                    
                    -- Additional data
                    disease_incidents TEXT,  -- JSON array
                    treatment_history TEXT,  -- JSON array
                    weather_impact TEXT,     -- JSON array
                    notes TEXT,
                    is_active BOOLEAN DEFAULT 1,
                    
                    FOREIGN KEY (farmer_id) REFERENCES farmers(farmer_id)
                )
            ''')
            
            # Farm activities table
            conn.execute('''
                CREATE TABLE IF NOT EXISTS farm_activities (
                    activity_id TEXT PRIMARY KEY,
                    batch_id TEXT NOT NULL,
                    activity_type TEXT NOT NULL,
                    stage TEXT NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT,
                    instructions TEXT,  -- JSON array
                    
                    -- Scheduling
                    scheduled_date TIMESTAMP NOT NULL,
                    deadline_date TIMESTAMP NOT NULL,
                    completed_date TIMESTAMP NULL,
                    is_completed BOOLEAN DEFAULT 0,
                    
                    -- Cost and resources
                    estimated_cost REAL DEFAULT 0,
                    actual_cost REAL NULL,
                    estimated_duration_hours INTEGER DEFAULT 4,
                    actual_duration_hours INTEGER NULL,
                    priority TEXT DEFAULT 'medium',
                    tools_needed TEXT,  -- JSON array
                    
                    -- Execution details
                    weather_dependent BOOLEAN DEFAULT 0,
                    weather_conditions TEXT,  -- JSON object
                    quality_score INTEGER NULL,
                    notes TEXT,
                    photos TEXT,  -- JSON array of photo paths
                    results TEXT,  -- JSON object
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    FOREIGN KEY (batch_id) REFERENCES crop_batches(batch_id)
                )
            ''')
            
            # Reminders table
            conn.execute('''
                CREATE TABLE IF NOT EXISTS farmer_reminders (
                    reminder_id TEXT PRIMARY KEY,
                    farmer_id TEXT NOT NULL,
                    batch_id TEXT,
                    activity_id TEXT,
                    reminder_type TEXT NOT NULL,
                    priority TEXT DEFAULT 'medium',
                    title TEXT NOT NULL,
                    message TEXT NOT NULL,
                    
                    -- Scheduling
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    scheduled_for TIMESTAMP NOT NULL,
                    sent_at TIMESTAMP NULL,
                    acknowledged_at TIMESTAMP NULL,
                    
                    -- Delivery
                    delivery_methods TEXT,  -- JSON array: ['sms', 'app', 'voice']
                    is_sent BOOLEAN DEFAULT 0,
                    is_acknowledged BOOLEAN DEFAULT 0,
                    response_data TEXT,  -- JSON object
                    
                    -- Content
                    language TEXT DEFAULT 'nepali',
                    action_required BOOLEAN DEFAULT 0,
                    action_url TEXT,
                    expiry_date TIMESTAMP,
                    
                    is_active BOOLEAN DEFAULT 1,
                    
                    FOREIGN KEY (farmer_id) REFERENCES farmers(farmer_id),
                    FOREIGN KEY (batch_id) REFERENCES crop_batches(batch_id),
                    FOREIGN KEY (activity_id) REFERENCES farm_activities(activity_id)
                )
            ''')
            
            # Market data table for pricing
            conn.execute('''
                CREATE TABLE IF NOT EXISTS market_prices (
                    price_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    crop_type TEXT NOT NULL,
                    variety TEXT,
                    market_location TEXT NOT NULL,
                    price_per_kg REAL NOT NULL,
                    quality_grade TEXT,
                    recorded_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    source TEXT,  -- 'manual', 'api', 'farmer_report'
                    is_active BOOLEAN DEFAULT 1
                )
            ''')
            
            # Buyer contacts and contracts
            conn.execute('''
                CREATE TABLE IF NOT EXISTS buyer_contacts (
                    buyer_id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    phone TEXT,
                    location TEXT,
                    crop_interests TEXT,  -- JSON array
                    payment_terms TEXT,
                    rating REAL DEFAULT 0,
                    total_deals INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT 1
                )
            ''')
            
            conn.execute('''
                CREATE TABLE IF NOT EXISTS sale_contracts (
                    contract_id TEXT PRIMARY KEY,
                    batch_id TEXT NOT NULL,
                    buyer_id TEXT NOT NULL,
                    quantity_tons REAL NOT NULL,
                    price_per_kg REAL NOT NULL,
                    total_amount REAL NOT NULL,
                    quality_requirements TEXT,
                    delivery_date TIMESTAMP,
                    contract_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    status TEXT DEFAULT 'pending',  -- pending, confirmed, completed, cancelled
                    payment_status TEXT DEFAULT 'pending',
                    payment_date TIMESTAMP NULL,
                    notes TEXT,
                    
                    FOREIGN KEY (batch_id) REFERENCES crop_batches(batch_id),
                    FOREIGN KEY (buyer_id) REFERENCES buyer_contacts(buyer_id)
                )
            ''')
            
            # Create indexes for better performance
            conn.execute('CREATE INDEX IF NOT EXISTS idx_batches_farmer ON crop_batches(farmer_id)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_batches_stage ON crop_batches(current_stage)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_batches_sowing_date ON crop_batches(sowing_date)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_activities_batch ON farm_activities(batch_id)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_activities_scheduled ON farm_activities(scheduled_date)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_reminders_farmer ON farmer_reminders(farmer_id)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_reminders_scheduled ON farmer_reminders(scheduled_for)')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_market_crop_date ON market_prices(crop_type, recorded_date)')
            
            conn.commit()
    
    def create_crop_batch(self, batch_data: Dict[str, Any]) -> str:
        """Create a new crop batch"""
        with self.get_connection() as conn:
            conn.execute('''
                INSERT INTO crop_batches (
                    batch_id, farmer_id, crop_type, variety, field_name, area_hectares,
                    sowing_date, expected_harvest_date, current_stage, location_data,
                    investment_total, yield_target, market_price_at_sowing,
                    stages_completed, disease_incidents, treatment_history, weather_impact
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                batch_data['batch_id'],
                batch_data['farmer_id'],
                batch_data['crop_type'],
                batch_data['variety'],
                batch_data['field_name'],
                batch_data['area_hectares'],
                batch_data['sowing_date'],
                batch_data['expected_harvest_date'],
                batch_data['current_stage'],
                json.dumps(batch_data.get('location', {})),
                batch_data['investment_total'],
                batch_data.get('yield_target'),
                batch_data.get('market_price_at_sowing'),
                json.dumps(batch_data.get('stages_completed', [])),
                json.dumps(batch_data.get('disease_incidents', [])),
                json.dumps(batch_data.get('treatment_history', [])),
                json.dumps(batch_data.get('weather_impact', []))
            ))
            conn.commit()
            return batch_data['batch_id']
    
    def update_crop_batch(self, batch_id: str, updates: Dict[str, Any]):
        """Update crop batch information"""
        with self.get_connection() as conn:
            # Build dynamic update query
            update_fields = []
            values = []
            
            for field, value in updates.items():
                if field in ['stages_completed', 'disease_incidents', 'treatment_history', 'weather_impact', 'location_data']:
                    update_fields.append(f"{field} = ?")
                    values.append(json.dumps(value))
                elif field == 'updated_at':
                    update_fields.append(f"{field} = ?")
                    values.append(datetime.now())
                else:
                    update_fields.append(f"{field} = ?")
                    values.append(value)
            
            if update_fields:
                values.append(batch_id)
                query = f"UPDATE crop_batches SET {', '.join(update_fields)} WHERE batch_id = ?"
                conn.execute(query, values)
                conn.commit()
    
    def get_crop_batch(self, batch_id: str) -> Optional[Dict[str, Any]]:
        """Get crop batch by ID"""
        with self.get_connection() as conn:
            cursor = conn.execute('SELECT * FROM crop_batches WHERE batch_id = ?', (batch_id,))
            row = cursor.fetchone()
            
            if row:
                batch_data = dict(row)
                # Parse JSON fields
                json_fields = ['location_data', 'stages_completed', 'disease_incidents', 'treatment_history', 'weather_impact']
                for field in json_fields:
                    if batch_data.get(field):
                        batch_data[field] = json.loads(batch_data[field])
                return batch_data
            return None
    
    def get_farmer_batches(self, farmer_id: str, active_only: bool = True) -> List[Dict[str, Any]]:
        """Get all crop batches for a farmer"""
        with self.get_connection() as conn:
            query = 'SELECT * FROM crop_batches WHERE farmer_id = ?'
            params = [farmer_id]
            
            if active_only:
                query += ' AND is_active = 1'
            
            query += ' ORDER BY sowing_date DESC'
            
            cursor = conn.execute(query, params)
            batches = []
            
            for row in cursor.fetchall():
                batch_data = dict(row)
                # Parse JSON fields
                json_fields = ['location_data', 'stages_completed', 'disease_incidents', 'treatment_history', 'weather_impact']
                for field in json_fields:
                    if batch_data.get(field):
                        batch_data[field] = json.loads(batch_data[field])
                batches.append(batch_data)
            
            return batches
    
    def create_farm_activity(self, activity_data: Dict[str, Any]) -> str:
        """Create a new farm activity"""
        with self.get_connection() as conn:
            conn.execute('''
                INSERT INTO farm_activities (
                    activity_id, batch_id, activity_type, stage, title, description,
                    instructions, scheduled_date, deadline_date, estimated_cost,
                    estimated_duration_hours, priority, tools_needed, weather_dependent
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                activity_data['activity_id'],
                activity_data['batch_id'],
                activity_data['activity_type'],
                activity_data['stage'],
                activity_data['title'],
                activity_data['description'],
                json.dumps(activity_data.get('instructions', [])),
                activity_data['scheduled_date'],
                activity_data['deadline_date'],
                activity_data['estimated_cost'],
                activity_data['estimated_duration_hours'],
                activity_data['priority'],
                json.dumps(activity_data.get('tools_needed', [])),
                activity_data.get('weather_dependent', False)
            ))
            conn.commit()
            return activity_data['activity_id']
    
    def update_activity(self, activity_id: str, updates: Dict[str, Any]):
        """Update farm activity"""
        with self.get_connection() as conn:
            update_fields = []
            values = []
            
            for field, value in updates.items():
                if field in ['instructions', 'tools_needed', 'weather_conditions', 'photos', 'results']:
                    update_fields.append(f"{field} = ?")
                    values.append(json.dumps(value))
                elif field == 'updated_at':
                    update_fields.append(f"{field} = ?")
                    values.append(datetime.now())
                else:
                    update_fields.append(f"{field} = ?")
                    values.append(value)
            
            if update_fields:
                values.append(activity_id)
                query = f"UPDATE farm_activities SET {', '.join(update_fields)} WHERE activity_id = ?"
                conn.execute(query, values)
                conn.commit()
    
    def get_batch_activities(self, batch_id: str, include_completed: bool = True) -> List[Dict[str, Any]]:
        """Get all activities for a crop batch"""
        with self.get_connection() as conn:
            query = 'SELECT * FROM farm_activities WHERE batch_id = ?'
            params = [batch_id]
            
            if not include_completed:
                query += ' AND is_completed = 0'
            
            query += ' ORDER BY scheduled_date'
            
            cursor = conn.execute(query, params)
            activities = []
            
            for row in cursor.fetchall():
                activity_data = dict(row)
                # Parse JSON fields
                json_fields = ['instructions', 'tools_needed', 'weather_conditions', 'photos', 'results']
                for field in json_fields:
                    if activity_data.get(field):
                        activity_data[field] = json.loads(activity_data[field])
                activities.append(activity_data)
            
            return activities
    
    def get_farmer_pending_activities(self, farmer_id: str, days_ahead: int = 7) -> List[Dict[str, Any]]:
        """Get pending activities for farmer within specified days"""
        with self.get_connection() as conn:
            end_date = datetime.now() + timedelta(days=days_ahead)
            
            query = '''
                SELECT fa.*, cb.crop_type, cb.field_name, cb.variety
                FROM farm_activities fa
                JOIN crop_batches cb ON fa.batch_id = cb.batch_id
                WHERE cb.farmer_id = ? 
                AND fa.is_completed = 0 
                AND fa.scheduled_date <= ?
                AND cb.is_active = 1
                ORDER BY fa.deadline_date, fa.priority DESC
            '''
            
            cursor = conn.execute(query, (farmer_id, end_date))
            activities = []
            
            for row in cursor.fetchall():
                activity_data = dict(row)
                # Parse JSON fields
                json_fields = ['instructions', 'tools_needed', 'weather_conditions', 'photos', 'results']
                for field in json_fields:
                    if activity_data.get(field):
                        activity_data[field] = json.loads(activity_data[field])
                activities.append(activity_data)
            
            return activities
    
    def create_reminder(self, reminder_data: Dict[str, Any]) -> str:
        """Create a new reminder"""
        with self.get_connection() as conn:
            conn.execute('''
                INSERT INTO farmer_reminders (
                    reminder_id, farmer_id, batch_id, activity_id, reminder_type,
                    priority, title, message, scheduled_for, delivery_methods,
                    language, action_required, expiry_date
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                reminder_data['reminder_id'],
                reminder_data['farmer_id'],
                reminder_data.get('batch_id'),
                reminder_data.get('activity_id'),
                reminder_data['reminder_type'],
                reminder_data['priority'],
                reminder_data['title'],
                reminder_data['message'],
                reminder_data['scheduled_for'],
                json.dumps(reminder_data.get('delivery_methods', ['app'])),
                reminder_data.get('language', 'nepali'),
                reminder_data.get('action_required', False),
                reminder_data.get('expiry_date')
            ))
            conn.commit()
            return reminder_data['reminder_id']
    
    def get_pending_reminders(self, farmer_id: str = None) -> List[Dict[str, Any]]:
        """Get pending reminders"""
        with self.get_connection() as conn:
            query = '''
                SELECT * FROM farmer_reminders 
                WHERE is_sent = 0 AND is_active = 1 
                AND scheduled_for <= ?
            '''
            params = [datetime.now()]
            
            if farmer_id:
                query += ' AND farmer_id = ?'
                params.append(farmer_id)
            
            query += ' ORDER BY priority DESC, scheduled_for'
            
            cursor = conn.execute(query, params)
            reminders = []
            
            for row in cursor.fetchall():
                reminder_data = dict(row)
                if reminder_data.get('delivery_methods'):
                    reminder_data['delivery_methods'] = json.loads(reminder_data['delivery_methods'])
                reminders.append(reminder_data)
            
            return reminders
    
    def update_market_price(self, crop_type: str, variety: str, location: str, price: float, source: str = 'manual'):
        """Update market price for a crop"""
        with self.get_connection() as conn:
            conn.execute('''
                INSERT INTO market_prices (crop_type, variety, market_location, price_per_kg, source)
                VALUES (?, ?, ?, ?, ?)
            ''', (crop_type, variety, location, price, source))
            conn.commit()
    
    def get_latest_market_price(self, crop_type: str, location: str = None) -> Optional[float]:
        """Get latest market price for a crop"""
        with self.get_connection() as conn:
            query = '''
                SELECT price_per_kg FROM market_prices 
                WHERE crop_type = ? AND is_active = 1
            '''
            params = [crop_type]
            
            if location:
                query += ' AND market_location = ?'
                params.append(location)
            
            query += ' ORDER BY recorded_date DESC LIMIT 1'
            
            cursor = conn.execute(query, params)
            row = cursor.fetchone()
            
            return row['price_per_kg'] if row else None
    
    def get_farmer_dashboard_data(self, farmer_id: str) -> Dict[str, Any]:
        """Get comprehensive dashboard data for farmer"""
        with self.get_connection() as conn:
            # Get batch summary
            cursor = conn.execute('''
                SELECT 
                    COUNT(*) as total_batches,
                    COUNT(CASE WHEN current_stage NOT IN ('completed', 'sold') THEN 1 END) as active_batches,
                    SUM(area_hectares) as total_area,
                    SUM(investment_total) as total_investment,
                    SUM(expenses_seeds + expenses_fertilizers + expenses_pesticides + 
                        expenses_labor + expenses_equipment + expenses_irrigation + expenses_others) as total_expenses,
                    AVG(health_score) as avg_health_score
                FROM crop_batches 
                WHERE farmer_id = ? AND is_active = 1
            ''', (farmer_id,))
            
            summary = dict(cursor.fetchone()) if cursor.fetchone() else {}
            
            # Get pending activities count
            cursor = conn.execute('''
                SELECT COUNT(*) as pending_activities
                FROM farm_activities fa
                JOIN crop_batches cb ON fa.batch_id = cb.batch_id
                WHERE cb.farmer_id = ? AND fa.is_completed = 0 AND cb.is_active = 1
            ''', (farmer_id,))
            
            summary['pending_activities'] = cursor.fetchone()['pending_activities']
            
            # Get overdue activities count
            cursor = conn.execute('''
                SELECT COUNT(*) as overdue_activities
                FROM farm_activities fa
                JOIN crop_batches cb ON fa.batch_id = cb.batch_id
                WHERE cb.farmer_id = ? AND fa.is_completed = 0 
                AND fa.deadline_date < ? AND cb.is_active = 1
            ''', (farmer_id, datetime.now()))
            
            summary['overdue_activities'] = cursor.fetchone()['overdue_activities']
            
            return summary
    
    def get_crop_analytics(self, farmer_id: str, crop_type: str = None, days: int = 365) -> Dict[str, Any]:
        """Get analytics for farmer's crops"""
        with self.get_connection() as conn:
            start_date = datetime.now() - timedelta(days=days)
            
            query = '''
                SELECT 
                    crop_type,
                    COUNT(*) as batch_count,
                    AVG(area_hectares) as avg_area,
                    SUM(area_hectares) as total_area,
                    AVG(investment_total) as avg_investment,
                    AVG(actual_yield) as avg_yield,
                    AVG(profit_loss) as avg_profit,
                    AVG(health_score) as avg_health
                FROM crop_batches 
                WHERE farmer_id = ? AND sowing_date >= ?
            '''
            params = [farmer_id, start_date]
            
            if crop_type:
                query += ' AND crop_type = ?'
                params.append(crop_type)
            
            query += ' GROUP BY crop_type'
            
            cursor = conn.execute(query, params)
            analytics = []
            
            for row in cursor.fetchall():
                analytics.append(dict(row))
            
            return {'crop_analytics': analytics, 'period_days': days}

# Global database instance
lifecycle_db = CropLifecycleDatabase()

# Export for use in other modules
__all__ = ['CropLifecycleDatabase', 'lifecycle_db']
