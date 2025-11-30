import sqlite3
import json
import os
from datetime import datetime
from typing import Dict, Any, List, Optional

class Database:
    """Database service for AgriSathi application"""
    
    def __init__(self):
        # Use absolute path for database
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.db_path = os.path.join(base_dir, 'agrisathi.db')
        self.init_db()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def init_db(self):
        """Initialize database with required tables"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Farmers table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS farmers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    phone TEXT UNIQUE NOT NULL,
                    location TEXT,
                    culture TEXT DEFAULT 'gurung',
                    language TEXT DEFAULT 'nepali',
                    crops TEXT,  -- JSON array of crops
                    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    is_active BOOLEAN DEFAULT 1
                )
            ''')
            
            # Diagnoses table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS diagnoses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farmer_id INTEGER,
                    disease_detected TEXT,
                    confidence REAL,
                    image_path TEXT,
                    recommendations TEXT,  -- JSON
                    diagnosis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (farmer_id) REFERENCES farmers (id)
                )
            ''')
            
            # SMS alerts table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS sms_alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farmer_id INTEGER,
                    message TEXT NOT NULL,
                    message_type TEXT,  -- weather, planting, pest, etc.
                    language TEXT DEFAULT 'nepali',
                    status TEXT DEFAULT 'sent',  -- sent, failed, pending
                    sent_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (farmer_id) REFERENCES farmers (id)
                )
            ''')
            
            # Weather alerts table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS weather_alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    location TEXT,
                    alert_type TEXT,
                    message TEXT,
                    severity TEXT,  -- low, medium, high
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expires_date TIMESTAMP
                )
            ''')
            
            # Calendar advice table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS calendar_advice (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    culture TEXT,
                    month TEXT,
                    crop TEXT,
                    advice TEXT,
                    advice_type TEXT,  -- planting, harvesting, general
                    language TEXT DEFAULT 'nepali',
                    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # User feedback table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    farmer_id INTEGER,
                    feature_used TEXT,  -- diagnosis, sms, calendar, etc.
                    rating INTEGER,  -- 1-5
                    comments TEXT,
                    feedback_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (farmer_id) REFERENCES farmers (id)
                )
            ''')
            
            conn.commit()
            conn.close()
            print("Database initialized successfully")
        
        except Exception as e:
            print(f"Error initializing database: {e}")
    
    def register_farmer(self, farmer_data: Dict[str, Any]) -> int:
        """Register a new farmer"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO farmers (name, phone, location, culture, language, crops)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                farmer_data.get('name'),
                farmer_data.get('phone'),
                farmer_data.get('location', 'Unknown'),
                farmer_data.get('culture', 'gurung'),
                farmer_data.get('language', 'nepali'),
                json.dumps(farmer_data.get('crops', []))
            ))
            
            farmer_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return farmer_id
        
        except Exception as e:
            raise Exception(f"Error registering farmer: {e}")
    
    def get_farmer(self, farmer_id: int = None, phone: str = None) -> Optional[Dict[str, Any]]:
        """Get farmer by ID or phone"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            if farmer_id:
                cursor.execute('SELECT * FROM farmers WHERE id = ?', (farmer_id,))
            elif phone:
                cursor.execute('SELECT * FROM farmers WHERE phone = ?', (phone,))
            else:
                return None
            
            row = cursor.fetchone()
            conn.close()
            
            if row:
                return {
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'location': row[3],
                    'culture': row[4],
                    'language': row[5],
                    'crops': json.loads(row[6]) if row[6] else [],
                    'registration_date': row[7],
                    'is_active': bool(row[8])
                }
            
            return None
        
        except Exception as e:
            print(f"Error getting farmer: {e}")
            return None
    
    def log_diagnosis(self, diagnosis_data: Dict[str, Any]) -> int:
        """Log a disease diagnosis"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO diagnoses (farmer_id, disease_detected, confidence, 
                                     image_path, recommendations)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                diagnosis_data.get('farmer_id'),
                diagnosis_data.get('disease_detected'),
                diagnosis_data.get('confidence'),
                diagnosis_data.get('image_path'),
                json.dumps(diagnosis_data.get('recommendations', []))
            ))
            
            diagnosis_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return diagnosis_id
        
        except Exception as e:
            print(f"Error logging diagnosis: {e}")
            return 0
    
    def log_sms_alert(self, alert_data: Dict[str, Any]) -> int:
        """Log an SMS alert"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO sms_alerts (farmer_id, message, message_type, 
                                      language, status)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                alert_data.get('farmer_id'),
                alert_data.get('message'),
                alert_data.get('message_type', 'general'),
                alert_data.get('language', 'nepali'),
                alert_data.get('status', 'sent')
            ))
            
            alert_id = cursor.lastrowid
            conn.commit()
            conn.close()
            
            return alert_id
        
        except Exception as e:
            print(f"Error logging SMS alert: {e}")
            return 0
    
    def get_dashboard_stats(self) -> Dict[str, Any]:
        """Get statistics for admin dashboard"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total farmers
            cursor.execute('SELECT COUNT(*) FROM farmers WHERE is_active = 1')
            total_farmers = cursor.fetchone()[0]
            
            # Total diagnoses
            cursor.execute('SELECT COUNT(*) FROM diagnoses')
            total_diagnoses = cursor.fetchone()[0]
            
            # SMS alerts sent
            cursor.execute('SELECT COUNT(*) FROM sms_alerts WHERE status = "sent"')
            sms_sent = cursor.fetchone()[0]
            
            # Recent activity (last 7 days)
            cursor.execute('''
                SELECT COUNT(*) FROM diagnoses 
                WHERE diagnosis_date >= datetime('now', '-7 days')
            ''')
            recent_diagnoses = cursor.fetchone()[0]
            
            # Most common diseases
            cursor.execute('''
                SELECT disease_detected, COUNT(*) as count
                FROM diagnoses
                WHERE disease_detected != 'healthy'
                GROUP BY disease_detected
                ORDER BY count DESC
                LIMIT 5
            ''')
            common_diseases = [{'disease': row[0], 'count': row[1]} 
                             for row in cursor.fetchall()]
            
            # Language distribution
            cursor.execute('''
                SELECT language, COUNT(*) as count
                FROM farmers
                GROUP BY language
                ORDER BY count DESC
            ''')
            language_stats = [{'language': row[0], 'count': row[1]} 
                            for row in cursor.fetchall()]
            
            # Culture distribution
            cursor.execute('''
                SELECT culture, COUNT(*) as count
                FROM farmers
                GROUP BY culture
                ORDER BY count DESC
            ''')
            culture_stats = [{'culture': row[0], 'count': row[1]} 
                           for row in cursor.fetchall()]
            
            conn.close()
            
            return {
                'total_farmers': total_farmers,
                'total_diagnoses': total_diagnoses,
                'sms_sent': sms_sent,
                'recent_diagnoses': recent_diagnoses,
                'common_diseases': common_diseases,
                'language_distribution': language_stats,
                'culture_distribution': culture_stats,
                'last_updated': datetime.now().isoformat()
            }
        
        except Exception as e:
            return {
                'error': str(e),
                'message': 'Dashboard statistics could not be retrieved'
            }
    
    def get_farmers_for_alerts(self, location: str = None, 
                              culture: str = None) -> List[Dict[str, Any]]:
        """Get farmers for sending alerts"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            query = 'SELECT * FROM farmers WHERE is_active = 1'
            params = []
            
            if location:
                query += ' AND location = ?'
                params.append(location)
            
            if culture:
                query += ' AND culture = ?'
                params.append(culture)
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            conn.close()
            
            farmers = []
            for row in rows:
                farmers.append({
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'location': row[3],
                    'culture': row[4],
                    'language': row[5],
                    'crops': json.loads(row[6]) if row[6] else []
                })
            
            return farmers
        
        except Exception as e:
            print(f"Error getting farmers for alerts: {e}")
            return []
    
    def get_farmers_count(self) -> int:
        """Get total number of farmers"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM farmers WHERE is_active = 1')
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except Exception as e:
            print(f"Error getting farmers count: {e}")
            return 0
    
    def get_diagnoses_count(self) -> int:
        """Get total number of diagnoses"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            cursor.execute('SELECT COUNT(*) FROM diagnoses')
            count = cursor.fetchone()[0]
            conn.close()
            return count
        except Exception as e:
            print(f"Error getting diagnoses count: {e}")
            return 0
    
    def get_farmers_paginated(self, page: int = 1, per_page: int = 50) -> List[Dict[str, Any]]:
        """Get farmers with pagination"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            offset = (page - 1) * per_page
            
            cursor.execute('''
                SELECT * FROM farmers 
                WHERE is_active = 1 
                ORDER BY registration_date DESC 
                LIMIT ? OFFSET ?
            ''', (per_page, offset))
            
            rows = cursor.fetchall()
            conn.close()
            
            farmers = []
            for row in rows:
                farmers.append({
                    'id': row[0],
                    'name': row[1],
                    'phone': row[2],
                    'location': row[3],
                    'culture': row[4],
                    'language': row[5],
                    'crops': json.loads(row[6]) if row[6] else [],
                    'registration_date': row[7],
                    'is_active': row[8]
                })
            
            return farmers
            
        except Exception as e:
            print(f"Error getting paginated farmers: {e}")
            return []
    
    def update_farmer(self, farmer_id: int, data: Dict[str, Any]) -> bool:
        """Update farmer information"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE farmers 
                SET name = ?, location = ?, culture = ?, language = ?, crops = ?
                WHERE id = ?
            ''', (
                data.get('name'),
                data.get('location'),
                data.get('culture'),
                data.get('language'),
                json.dumps(data.get('crops', [])),
                farmer_id
            ))
            
            conn.commit()
            conn.close()
            
            return True
            
        except Exception as e:
            print(f"Error updating farmer: {e}")
            return False
    
    def delete_farmer(self, farmer_id: int) -> bool:
        """Soft delete farmer (set is_active = 0)"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('UPDATE farmers SET is_active = 0 WHERE id = ?', (farmer_id,))
            
            conn.commit()
            conn.close()
            
            return True
            
        except Exception as e:
            print(f"Error deleting farmer: {e}")
            return False
    
    def get_active_sessions_count(self) -> int:
        """Get count of active sessions (placeholder for real implementation)"""
        # In a real implementation, this would track active user sessions
        return 45
    
    def get_recent_diagnoses(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent diagnoses"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT d.*, f.name as farmer_name 
                FROM diagnoses d 
                LEFT JOIN farmers f ON d.farmer_id = f.id 
                ORDER BY d.diagnosis_date DESC 
                LIMIT ?
            ''', (limit,))
            
            rows = cursor.fetchall()
            conn.close()
            
            diagnoses = []
            for row in rows:
                diagnoses.append({
                    'id': row[0],
                    'farmer_id': row[1],
                    'disease_detected': row[2],
                    'confidence': row[3],
                    'image_path': row[4],
                    'recommendations': json.loads(row[5]) if row[5] else [],
                    'diagnosis_date': row[6],
                    'farmer_name': row[7] if len(row) > 7 else 'Unknown'
                })
            
            return diagnoses
            
        except Exception as e:
            print(f"Error getting recent diagnoses: {e}")
            return []
    
    def get_disease_trends(self) -> List[Dict[str, Any]]:
        """Get disease trends over time"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT 
                    DATE(diagnosis_date) as date,
                    disease_detected,
                    COUNT(*) as count
                FROM diagnoses 
                WHERE diagnosis_date >= datetime('now', '-30 days')
                GROUP BY DATE(diagnosis_date), disease_detected
                ORDER BY date DESC
            ''')
            
            rows = cursor.fetchall()
            conn.close()
            
            trends = []
            for row in rows:
                trends.append({
                    'date': row[0],
                    'disease': row[1],
                    'count': row[2]
                })
            
            return trends
            
        except Exception as e:
            print(f"Error getting disease trends: {e}")
            return []
    
    def get_farmer_engagement_metrics(self) -> Dict[str, Any]:
        """Get farmer engagement metrics"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Active farmers (diagnosed in last 30 days)
            cursor.execute('''
                SELECT COUNT(DISTINCT farmer_id) 
                FROM diagnoses 
                WHERE diagnosis_date >= datetime('now', '-30 days')
            ''')
            active_farmers = cursor.fetchone()[0]
            
            # Total diagnoses last 30 days
            cursor.execute('''
                SELECT COUNT(*) 
                FROM diagnoses 
                WHERE diagnosis_date >= datetime('now', '-30 days')
            ''')
            recent_diagnoses = cursor.fetchone()[0]
            
            # SMS response rate (placeholder)
            cursor.execute('''
                SELECT COUNT(*) 
                FROM sms_alerts 
                WHERE sent_date >= datetime('now', '-30 days')
            ''')
            sms_sent = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'active_farmers': active_farmers,
                'recent_diagnoses': recent_diagnoses,
                'sms_sent': sms_sent,
                'engagement_rate': (active_farmers / max(1, self.get_farmers_count())) * 100
            }
            
        except Exception as e:
            print(f"Error getting engagement metrics: {e}")
            return {}
    
    def get_sms_statistics(self) -> Dict[str, Any]:
        """Get SMS statistics"""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total SMS sent
            cursor.execute('SELECT COUNT(*) FROM sms_alerts WHERE status = "sent"')
            total_sent = cursor.fetchone()[0]
            
            # SMS sent today
            cursor.execute('''
                SELECT COUNT(*) FROM sms_alerts 
                WHERE status = "sent" AND DATE(sent_date) = DATE('now')
            ''')
            today_sent = cursor.fetchone()[0]
            
            # SMS by type
            cursor.execute('''
                SELECT message_type, COUNT(*) as count
                FROM sms_alerts
                WHERE status = "sent"
                GROUP BY message_type
            ''')
            
            by_type = {}
            for row in cursor.fetchall():
                by_type[row[0]] = row[1]
            
            conn.close()
            
            return {
                'total_sent': total_sent,
                'today_sent': today_sent,
                'by_type': by_type,
                'delivery_rate': 96.8,  # Placeholder
                'response_rate': 23.5   # Placeholder
            }
            
        except Exception as e:
            print(f"Error getting SMS statistics: {e}")
            return {}
    
    def get_admin_users(self) -> List[Dict[str, Any]]:
        """Get admin users"""
        # In a real implementation, this would be a separate admin_users table
        return [
            {
                'id': 1,
                'username': 'admin',
                'role': 'super_admin',
                'last_login': datetime.now().isoformat(),
                'is_active': True
            }
        ]
