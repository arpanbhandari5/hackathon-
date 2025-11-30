#!/usr/bin/env python3
"""
Simple AgriSathi Server Startup
Runs the enhanced system with proper error handling
"""

import sys
import os
from pathlib import Path

# Add project to path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

print("🌾 AGRISATHI ENHANCED SYSTEM STARTUP")
print("=" * 40)

try:
    # Check if we can import Flask
    import flask
    print(f"✅ Flask {flask.__version__} available")
except ImportError:
    print("❌ Flask not available - install with: pip install flask flask-cors")
    sys.exit(1)

# Try to run the enhanced API integration
try:
    print("🚀 Starting Enhanced API Integration...")
    from src.enhanced_api_integration import app
    
    print("✅ Enhanced API Integration loaded successfully")
    print("📡 Starting server on http://localhost:5000")
    print("📚 API Documentation: http://localhost:5000/api/v3/documentation")
    print("🏥 Health Check: http://localhost:5000/api/v3/system/health")
    print("-" * 40)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
    
except ImportError as e:
    print(f"⚠️ Enhanced features not fully available: {e}")
    print("🔄 Falling back to basic AgriSathi...")
    
    # Fall back to basic app.py
    try:
        import app as basic_app
        print("✅ Basic AgriSathi loaded")
        print("📡 Starting basic server on http://localhost:5000")
        basic_app.app.run(host='0.0.0.0', port=5000, debug=True)
    except Exception as e:
        print(f"❌ Failed to start basic app: {e}")
        print("\n📝 Manual startup instructions:")
        print("1. Install dependencies: pip install flask flask-cors")
        print("2. Run server: python app.py")
        sys.exit(1)

except Exception as e:
    print(f"❌ Error starting enhanced system: {e}")
    print("🔄 Trying basic startup...")
    
    try:
        # Simple Flask app as last resort
        from flask import Flask
        
        simple_app = Flask(__name__)
        
        @simple_app.route('/')
        def home():
            return """
            <html>
                <head><title>AgriSathi - Enhanced Agriculture System</title></head>
                <body>
                    <h1>🌾 AgriSathi Enhanced System</h1>
                    <h2>Available Endpoints:</h2>
                    <ul>
                        <li><a href="/api/v3/system/health">/api/v3/system/health</a> - System health check</li>
                        <li><a href="/api/v3/documentation">/api/v3/documentation</a> - API documentation</li>
                    </ul>
                    <p>Enhanced features available when all dependencies are installed.</p>
                </body>
            </html>
            """
        
        @simple_app.route('/api/v3/system/health')
        def health():
            return {
                'status': 'basic_mode',
                'message': 'AgriSathi running in basic mode',
                'enhanced_features': 'Install tensorflow, configure APIs for full features'
            }
        
        @simple_app.route('/api/v3/documentation')
        def docs():
            return {
                'title': 'AgriSathi Enhanced API',
                'version': '3.0.0',
                'status': 'basic_mode',
                'message': 'Running with limited features',
                'full_documentation': 'See ENHANCED_AGRISATHI_COMPLETE_DOCUMENTATION.md'
            }
        
        print("✅ Simple AgriSathi server ready")
        print("📡 Access at: http://localhost:5000")
        simple_app.run(host='0.0.0.0', port=5000, debug=True)
        
    except Exception as final_error:
        print(f"❌ Complete startup failure: {final_error}")
        sys.exit(1)
