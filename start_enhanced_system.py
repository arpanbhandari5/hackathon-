#!/usr/bin/env python3
"""
AgriSathi Enhanced System Startup Script
Initializes database, checks dependencies, and starts the application
"""

import os
import sys
import subprocess
import time
from datetime import datetime

def check_python_version():
    """Check if Python version is compatible"""
    
    print("Checking Python version...")
    
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} is compatible")

def check_dependencies():
    """Check if all required dependencies are installed"""
    
    print("Checking dependencies...")
    
    try:
        import flask
        import flask_sqlalchemy
        import flask_cors
        import flask_jwt_extended
        import PIL
        import numpy
        import requests
        
        print("✓ Core dependencies found")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        sys.exit(1)

def setup_environment():
    """Setup environment variables and configuration"""
    
    print("Setting up environment...")
    
    # Check for .env file
    if not os.path.exists('.env'):
        if os.path.exists('config_enhanced.env'):
            print("Creating .env from config_enhanced.env...")
            with open('config_enhanced.env', 'r') as src:
                with open('.env', 'w') as dst:
                    dst.write(src.read())
            print("✓ .env file created")
        else:
            print("⚠️  No .env file found. Using default configuration.")
    
    # Create necessary directories
    directories = ['logs', 'uploads', 'backups', 'temp']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created directory: {directory}")

def initialize_database():
    """Initialize the database with default data"""
    
    print("Initializing database...")
    
    try:
        # Run database setup script
        result = subprocess.run([
            sys.executable, 'database_setup.py', 'init'
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✓ Database initialized successfully")
        else:
            print(f"❌ Database initialization failed: {result.stderr}")
            sys.exit(1)
    except Exception as e:
        print(f"❌ Database initialization error: {e}")
        sys.exit(1)

def test_ai_services():
    """Test AI service connections"""
    
    print("Testing AI services...")
    
    # Test OpenAI
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key:
        print("✓ OpenAI API key found")
    else:
        print("⚠️  OpenAI API key not found (will use local AI)")
    
    # Test Google Gemini
    google_key = os.getenv('GOOGLE_API_KEY')
    if google_key:
        print("✓ Google Gemini API key found")
    else:
        print("⚠️  Google Gemini API key not found (will use local AI)")
    
    # Test local AI components
    try:
        sys.path.append('src')
        from dynamic_ai_detection import get_dynamic_ai_instance
        ai_instance = get_dynamic_ai_instance()
        print("✓ Local AI detection system ready")
    except Exception as e:
        print(f"⚠️  Local AI system warning: {e}")

def start_application():
    """Start the AgriSathi Enhanced application"""
    
    print("Starting AgriSathi Enhanced System...")
    print("=" * 50)
    
    # Import and configure the app
    from app_enhanced import app
    
    # Print startup information
    print(f"🌾 AgriSathi Enhanced v2.0.0")
    print(f"🚀 Starting at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🌐 Server: http://localhost:5000")
    print(f"👨‍💼 Admin Panel: http://localhost:5000/admin")
    print(f"📊 Health Check: http://localhost:5000/api/health")
    print("=" * 50)
    
    # Start the application
    try:
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            use_reloader=False  # Disable reloader to prevent startup script from running twice
        )
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
    except Exception as e:
        print(f"❌ Application error: {e}")
        sys.exit(1)

def run_health_check():
    """Run a basic health check"""
    
    print("Running health check...")
    
    try:
        import requests
        time.sleep(2)  # Wait for server to start
        
        response = requests.get('http://localhost:5000/api/health', timeout=10)
        if response.status_code == 200:
            print("✓ Health check passed")
            return True
        else:
            print(f"⚠️  Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"⚠️  Health check error: {e}")
        return False

def main():
    """Main startup function"""
    
    print("🌾 AgriSathi Enhanced System Startup")
    print("=" * 40)
    
    # Run startup checks
    check_python_version()
    check_dependencies()
    setup_environment()
    
    # Initialize system
    initialize_database()
    test_ai_services()
    
    print("\n🎉 System initialization complete!")
    print("Starting application server...")
    print("\nPress Ctrl+C to stop the server")
    print("=" * 40)
    
    # Start the application
    start_application()

if __name__ == '__main__':
    main()
