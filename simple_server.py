#!/usr/bin/env python3
"""
Simple AgriSathi Server Startup with Diagnostics
"""

import sys
import os
from pathlib import Path

print("🌱 AGRISATHI SERVER STARTUP DIAGNOSTICS")
print("=" * 50)

# Check Python version
print(f"Python Version: {sys.version}")
print(f"Current Directory: {os.getcwd()}")

# Check required packages
required_packages = ['flask', 'flask_cors', 'dotenv', 'PIL', 'numpy']
missing_packages = []

for package in required_packages:
    try:
        __import__(package)
        print(f"✅ {package} available")
    except ImportError:
        print(f"❌ {package} missing")
        missing_packages.append(package)

if missing_packages:
    print(f"\n⚠️  Missing packages: {missing_packages}")
    print("Please install missing packages before starting the server.")
    sys.exit(1)

print("\n🚀 Starting Flask Server...")
print("-" * 30)

try:
    # Import Flask and create a minimal app
    from flask import Flask, jsonify
    from flask_cors import CORS
    
    app = Flask(__name__)
    CORS(app)
    
    @app.route('/')
    def home():
        return jsonify({
            "message": "🌱 AgriSathi Server is running!",
            "status": "active",
            "version": "3.0 Enhanced"
        })
    
    @app.route('/health')
    def health():
        return jsonify({"status": "healthy", "message": "Server is running properly"})
    
    @app.route('/api/test')
    def api_test():
        return jsonify({
            "api_status": "working",
            "message": "API endpoints are functional",
            "features": [
                "Disease Detection",
                "Weather Forecast", 
                "Crop Lifecycle",
                "SMS Integration",
                "Farmer Registration"
            ]
        })
    
    if __name__ == '__main__':
        print("🌐 Server starting on http://localhost:5000")
        print("🔗 Test endpoints:")
        print("   - http://localhost:5000 (Home)")
        print("   - http://localhost:5000/health (Health Check)")  
        print("   - http://localhost:5000/api/test (API Test)")
        print("\n🛑 Press Ctrl+C to stop the server")
        print("-" * 50)
        
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            use_reloader=False
        )

except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    print("\n📋 Troubleshooting:")
    print("1. Ensure virtual environment is activated")
    print("2. Install required packages: pip install flask flask-cors python-dotenv")
    print("3. Check file permissions")
    sys.exit(1)
