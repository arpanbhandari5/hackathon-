#!/usr/bin/env python3
"""
Database initialization and migration script for AgriSathi Enhanced
"""

import os
import sys
sys.path.append('.')

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate, init, migrate, upgrade
from datetime import datetime
from werkzeug.security import generate_password_hash

# Import the app and models
from app_enhanced import app, db, User, Diagnosis, Feedback, CropData, SystemMetrics

def init_database():
    """Initialize the database with tables and default data"""
    
    print("Initializing AgriSathi Enhanced Database...")
    
    with app.app_context():
        # Create all tables
        db.create_all()
        print("✓ Database tables created")
        
        # Create default admin user
        create_admin_user()
        
        # Populate crop data
        populate_crop_data()
        
        # Create sample system metrics
        create_system_metrics()
        
        print("✓ Database initialization complete!")

def create_admin_user():
    """Create default admin user if doesn't exist"""
    
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(
            username='admin',
            email='admin@agrisathi.com',
            password_hash=generate_password_hash('admin123'),
            phone='+977-9800000000',
            location='Kathmandu',
            preferred_language='english',
            user_type='admin'
        )
        db.session.add(admin)
        db.session.commit()
        print("✓ Default admin user created (username: admin, password: admin123)")
    else:
        print("✓ Admin user already exists")

def populate_crop_data():
    """Populate the database with crop and disease information"""
    
    crop_diseases = [
        # Rice diseases
        {
            'crop_name': 'rice',
            'disease_name': 'brown_spot',
            'symptoms': 'Brown spots on leaves, yellowing, wilting',
            'treatments': '{"chemical": ["Mancozeb", "Copper Oxychloride"], "organic": ["Neem Oil", "Garlic Extract"]}',
            'prevention_methods': 'Proper spacing, water management, resistant varieties',
            'seasonal_info': 'More common during monsoon season'
        },
        {
            'crop_name': 'rice',
            'disease_name': 'blast',
            'symptoms': 'Diamond-shaped lesions, white centers, brown borders',
            'treatments': '{"chemical": ["Tricyclazole", "Carbendazim"], "organic": ["Trichoderma", "Pseudomonas"]}',
            'prevention_methods': 'Balanced fertilization, avoid over-watering',
            'seasonal_info': 'Peak during flowering stage'
        },
        # Potato diseases
        {
            'crop_name': 'potato',
            'disease_name': 'late_blight',
            'symptoms': 'Dark brown lesions, white fungal growth, tuber rot',
            'treatments': '{"chemical": ["Metalaxyl", "Mancozeb"], "organic": ["Copper Sulfate", "Bacillus subtilis"]}',
            'prevention_methods': 'Crop rotation, proper drainage, resistant varieties',
            'seasonal_info': 'Common in cool, wet weather'
        },
        {
            'crop_name': 'potato',
            'disease_name': 'early_blight',
            'symptoms': 'Circular brown spots, target-like patterns',
            'treatments': '{"chemical": ["Chlorothalonil", "Propiconazole"], "organic": ["Compost tea", "Baking soda spray"]}',
            'prevention_methods': 'Mulching, proper spacing, soil management',
            'seasonal_info': 'More frequent in warm, humid conditions'
        },
        # Tomato diseases
        {
            'crop_name': 'tomato',
            'disease_name': 'bacterial_spot',
            'symptoms': 'Small dark spots, yellow halos, leaf drop',
            'treatments': '{"chemical": ["Copper compounds", "Streptomycin"], "organic": ["Copper soap", "Hydrogen peroxide"]}',
            'prevention_methods': 'Seed treatment, crop rotation, overhead watering avoidance',
            'seasonal_info': 'Spreads rapidly in warm, wet weather'
        },
        {
            'crop_name': 'tomato',
            'disease_name': 'mosaic_virus',
            'symptoms': 'Mottled green and yellow leaves, stunted growth',
            'treatments': '{"chemical": ["No chemical cure"], "organic": ["Remove infected plants", "Control aphids"]}',
            'prevention_methods': 'Virus-free seeds, control insect vectors',
            'seasonal_info': 'Transmitted by aphids and other insects'
        },
        # Maize diseases
        {
            'crop_name': 'maize',
            'disease_name': 'northern_leaf_blight',
            'symptoms': 'Long, elliptical gray-green lesions',
            'treatments': '{"chemical": ["Propiconazole", "Azoxystrobin"], "organic": ["Crop rotation", "Resistant varieties"]}',
            'prevention_methods': 'Proper field sanitation, crop rotation',
            'seasonal_info': 'Favored by moderate temperatures and high humidity'
        },
        {
            'crop_name': 'maize',
            'disease_name': 'common_rust',
            'symptoms': 'Small, circular, golden-brown pustules',
            'treatments': '{"chemical": ["Propiconazole", "Tebuconazole"], "organic": ["Sulfur fungicides", "Resistant varieties"]}',
            'prevention_methods': 'Early planting, resistant hybrids',
            'seasonal_info': 'Develops in warm, humid weather'
        }
    ]
    
    for crop_data in crop_diseases:
        existing = CropData.query.filter_by(
            crop_name=crop_data['crop_name'],
            disease_name=crop_data['disease_name']
        ).first()
        
        if not existing:
            crop_record = CropData(**crop_data)
            db.session.add(crop_record)
    
    db.session.commit()
    print("✓ Crop disease data populated")

def create_system_metrics():
    """Create initial system metrics"""
    
    metrics = [
        {'metric_name': 'total_diagnoses', 'metric_value': 0, 'metric_data': '{}'},
        {'metric_name': 'active_users', 'metric_value': 0, 'metric_data': '{}'},
        {'metric_name': 'avg_confidence', 'metric_value': 0.0, 'metric_data': '{}'},
        {'metric_name': 'system_uptime', 'metric_value': 0.0, 'metric_data': '{}'},
    ]
    
    for metric_data in metrics:
        existing = SystemMetrics.query.filter_by(
            metric_name=metric_data['metric_name']
        ).first()
        
        if not existing:
            metric = SystemMetrics(**metric_data)
            db.session.add(metric)
    
    db.session.commit()
    print("✓ System metrics initialized")

def migrate_database():
    """Run database migrations"""
    
    print("Running database migrations...")
    
    # Initialize migrations if not exists
    if not os.path.exists('migrations'):
        with app.app_context():
            init()
            print("✓ Migration repository initialized")
    
    # Create migration
    with app.app_context():
        migrate(message='Enhanced AgriSathi database schema')
        print("✓ Migration created")
    
    # Apply migration
    with app.app_context():
        upgrade()
        print("✓ Migration applied")

def backup_database():
    """Create a backup of the current database"""
    
    print("Creating database backup...")
    
    backup_dir = 'backups'
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f"{backup_dir}/agrisathi_backup_{timestamp}.sql"
    
    # For SQLite, copy the file
    if 'sqlite' in app.config['SQLALCHEMY_DATABASE_URI']:
        db_file = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
        import shutil
        shutil.copy2(db_file, backup_file.replace('.sql', '.db'))
        print(f"✓ Database backup created: {backup_file.replace('.sql', '.db')}")
    else:
        # For PostgreSQL/MySQL, use appropriate tools
        print("✓ Manual backup required for non-SQLite databases")

def reset_database():
    """Reset the database (WARNING: This will delete all data!)"""
    
    response = input("⚠️  This will delete ALL data! Are you sure? (type 'yes' to confirm): ")
    if response.lower() != 'yes':
        print("Database reset cancelled")
        return
    
    print("Resetting database...")
    
    with app.app_context():
        db.drop_all()
        print("✓ All tables dropped")
        
        init_database()
        print("✓ Database reset complete!")

def main():
    """Main function to handle command line arguments"""
    
    if len(sys.argv) < 2:
        print("Usage: python database_setup.py [init|migrate|backup|reset]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == 'init':
        init_database()
    elif command == 'migrate':
        migrate_database()
    elif command == 'backup':
        backup_database()
    elif command == 'reset':
        reset_database()
    else:
        print(f"Unknown command: {command}")
        print("Available commands: init, migrate, backup, reset")
        sys.exit(1)

if __name__ == '__main__':
    main()
