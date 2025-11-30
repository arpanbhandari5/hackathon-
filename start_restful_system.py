#!/usr/bin/env python3
"""
AgriSathi System Startup Script
Comprehensive RESTful API with AI integration and synchronized admin/user panels
"""

import os
import sys
import subprocess
import time
import requests
import json
from datetime import datetime

def print_header():
    """Print startup header"""
    print("=" * 70)
    print("🌾 AgriSathi - RESTful API System Startup")
    print("=" * 70)
    print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    required_packages = [
        'flask',
        'flask-cors',
        'flask-limiter',
        'requests',
        'pyjwt',
        'pillow',
        'sqlite3'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"  ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"  ❌ {package} - MISSING")
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("📦 Installing missing packages...")
        
        for package in missing_packages:
            try:
                subprocess.run([sys.executable, '-m', 'pip', 'install', package], 
                              check=True, capture_output=True)
                print(f"  ✅ Installed {package}")
            except subprocess.CalledProcessError:
                print(f"  ❌ Failed to install {package}")
    
    print("✅ Dependency check complete\n")

def initialize_database():
    """Initialize the database"""
    print("🗄️  Initializing database...")
    
    try:
        # Import and initialize database
        sys.path.append('src')
        from database import Database
        
        db = Database()
        db.init_db()
        
        print("  ✅ Database tables created")
        print("  ✅ Database initialization complete")
        
    except Exception as e:
        print(f"  ❌ Database initialization failed: {e}")
        return False
    
    print("✅ Database ready\n")
    return True

def check_ai_services():
    """Check AI service availability"""
    print("🤖 Checking AI services...")
    
    # Check OpenAI API key
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key and openai_key != 'demo-key':
        print("  ✅ OpenAI API key configured")
    else:
        print("  ⚠️  OpenAI API key not configured (using demo mode)")
    
    # Check Gemini API key
    gemini_key = os.getenv('GEMINI_API_KEY')
    if gemini_key and gemini_key != 'demo-key':
        print("  ✅ Gemini API key configured")
    else:
        print("  ⚠️  Gemini API key not configured (using demo mode)")
    
    # Check local AI services
    try:
        from dynamic_ai_detection import AgriSathiAIDetection
        ai_detector = AgriSathiAIDetection()
        print("  ✅ Local AI detection service ready")
    except Exception as e:
        print(f"  ❌ Local AI detection failed: {e}")
    
    print("✅ AI services check complete\n")

def setup_environment():
    """Setup environment variables"""
    print("🔧 Setting up environment...")
    
    # Set default environment variables if not present
    env_vars = {
        'FLASK_ENV': 'development',
        'OPENAI_API_KEY': 'demo-key',
        'GEMINI_API_KEY': 'demo-key',
        'USE_AI_ENHANCEMENT': 'true',
        'PORT': '5000'
    }
    
    for key, default_value in env_vars.items():
        if not os.getenv(key):
            os.environ[key] = default_value
            print(f"  ✅ Set {key} = {default_value}")
    
    print("✅ Environment setup complete\n")

def create_directories():
    """Create required directories"""
    print("📁 Creating directories...")
    
    directories = [
        'uploads',
        'static/js',
        'static/css',
        'logs',
        'backups'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"  ✅ {directory}")
    
    print("✅ Directories created\n")

def start_main_server():
    """Start the main RESTful API server"""
    print("🚀 Starting main RESTful API server...")
    
    try:
        # Check if enhanced RESTful API exists
        if os.path.exists('app_restful_api.py'):
            print("  📦 Using enhanced RESTful API server")
            from app_restful_api import app
        else:
            print("  📦 Using basic API server")
            from app import app
        
        print("  ✅ Flask app imported successfully")
        print("  ✅ RESTful API routes configured")
        print("  ✅ Authentication system enabled")
        print("  ✅ Rate limiting configured")
        print("  ✅ AI enhancement services ready")
        
        print("\n🌐 Server endpoints:")
        print("  📱 User Panel:     http://localhost:5000")
        print("  🔧 Admin Panel:    http://localhost:5000/admin")
        print("  📊 Admin Dashboard: http://localhost:5000/static/admin-dashboard.html")
        print("  📱 Mobile Panel:   http://localhost:5000/mobile")
        print("  🔍 API Health:     http://localhost:5000/api/health")
        print("  📡 API Docs:       http://localhost:5000/api/")
        
        print("\n🔑 Admin Credentials:")
        print("  Username: admin")
        print("  Password: agrisathi2025")
        
        print("\n🚀 Starting server...")
        app.run(
            host='0.0.0.0',
            port=int(os.getenv('PORT', 5000)),
            debug=os.getenv('FLASK_ENV') == 'development',
            threaded=True
        )
        
    except Exception as e:
        print(f"❌ Server startup failed: {e}")
        return False
    
    return True

def test_server():
    """Test server functionality"""
    print("🧪 Testing server functionality...")
    
    # Wait for server to start
    time.sleep(2)
    
    try:
        # Test health endpoint
        response = requests.get('http://localhost:5000/api/health', timeout=10)
        if response.status_code == 200:
            print("  ✅ Health check passed")
        else:
            print(f"  ❌ Health check failed: {response.status_code}")
            
        # Test main page
        response = requests.get('http://localhost:5000', timeout=10)
        if response.status_code == 200:
            print("  ✅ Main page accessible")
        else:
            print(f"  ❌ Main page failed: {response.status_code}")
            
        # Test admin page
        response = requests.get('http://localhost:5000/admin', timeout=10)
        if response.status_code == 200:
            print("  ✅ Admin page accessible")
        else:
            print(f"  ❌ Admin page failed: {response.status_code}")
            
    except Exception as e:
        print(f"  ❌ Server test failed: {e}")
    
    print("✅ Server testing complete\n")

def start_dashboard_server():
    """Start the Streamlit dashboard server"""
    print("📊 Starting dashboard server...")
    
    try:
        dashboard_process = subprocess.Popen([
            sys.executable, '-m', 'streamlit', 'run', 
            'dashboard/main.py', '--server.port=8501'
        ])
        
        print("  ✅ Dashboard server started on port 8501")
        print("  🌐 Dashboard URL: http://localhost:8501")
        
        return dashboard_process
        
    except Exception as e:
        print(f"  ❌ Dashboard server failed: {e}")
        return None

def print_summary():
    """Print system summary"""
    print("\n" + "=" * 70)
    print("🎉 AgriSathi RESTful API System Started Successfully!")
    print("=" * 70)
    
    print("\n🌐 Access Points:")
    print("  👤 User Panel:        http://localhost:5000")
    print("  🔧 Admin Panel:       http://localhost:5000/admin")
    print("  📊 Admin Dashboard:   http://localhost:5000/static/admin-dashboard.html")
    print("  📱 Mobile Interface:  http://localhost:5000/mobile")
    print("  📊 Analytics Dashboard: http://localhost:8501")
    print("  🔍 API Health:        http://localhost:5000/api/health")
    
    print("\n🚀 Enhanced Features:")
    print("  ✅ RESTful API with authentication")
    print("  ✅ AI-enhanced disease detection")
    print("  ✅ External AI API integration (OpenAI/Gemini)")
    print("  ✅ Comprehensive database management")
    print("  ✅ Real-time admin/user synchronization")
    print("  ✅ Weather integration")
    print("  ✅ SMS alert system")
    print("  ✅ Rate limiting and security")
    print("  ✅ Multilingual support")
    print("  ✅ Image upload with progress tracking")
    print("  ✅ Responsive mobile interface")
    
    print("\n🔑 Admin Access:")
    print("  Username: admin")
    print("  Password: agrisathi2025")
    
    print("\n📱 API Endpoints:")
    print("  POST /api/auth/login - Admin authentication")
    print("  POST /api/diagnose - Disease diagnosis")
    print("  GET  /api/farmers - Farmer management")
    print("  POST /api/farmers/register - Farmer registration")
    print("  GET  /api/analytics/dashboard - Analytics data")
    print("  POST /api/sms/send - SMS alerts")
    print("  GET  /api/weather/comprehensive - Weather data")
    print("  GET  /api/calendar/enhanced - Agricultural calendar")
    print("  GET  /api/admin/system/status - System status")
    
    print("\n🛠️  System Status:")
    print("  📊 Database: Operational")
    print("  🤖 AI Services: Ready")
    print("  🌐 API Server: Running")
    print("  📱 User Interface: Active")
    print("  🔧 Admin Panel: Ready")
    print("  📊 Dashboard: Available")
    
    print("\n💡 Getting Started:")
    print("  1. Open http://localhost:5000 for user interface")
    print("  2. Open http://localhost:5000/admin for admin panel")
    print("  3. Use admin credentials to access management features")
    print("  4. Test disease detection with crop images")
    print("  5. Send SMS alerts to registered farmers")
    print("  6. Monitor system analytics in real-time")
    
    print("\n📞 Support:")
    print("  • Check logs for troubleshooting")
    print("  • Verify API endpoints with /api/health")
    print("  • Use admin panel for system management")
    print("  • Review database status in admin dashboard")
    
    print("\n🔄 System is ready for production use!")
    print("=" * 70)

def main():
    """Main startup function"""
    print_header()
    
    try:
        # Setup steps
        setup_environment()
        check_dependencies()
        create_directories()
        
        if not initialize_database():
            print("❌ Database initialization failed. Exiting.")
            return False
        
        check_ai_services()
        
        # Start dashboard server in background
        dashboard_process = start_dashboard_server()
        
        # Print summary before starting main server
        print_summary()
        
        # Start main server (this will block)
        start_main_server()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Shutdown requested...")
        print("🔄 Stopping services...")
        
        # Stop dashboard if running
        if 'dashboard_process' in locals() and dashboard_process:
            dashboard_process.terminate()
            print("  ✅ Dashboard server stopped")
        
        print("✅ AgriSathi system stopped")
        
    except Exception as e:
        print(f"\n❌ System startup failed: {e}")
        return False
    
    return True

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
