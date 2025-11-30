#!/usr/bin/env python3
"""
Minimal Test Server - Just to verify Flask is working
"""

print("🔍 MINIMAL SERVER TEST")
print("=" * 30)

try:
    from flask import Flask, jsonify
    print("✅ Flask imported successfully")
    
    app = Flask(__name__)
    print("✅ Flask app created")
    
    @app.route('/')
    def home():
        return "<h1>🌱 AgriSathi Server Works!</h1><p>If you see this, the server is running correctly.</p>"
    
    @app.route('/test')
    def test():
        return jsonify({"status": "working", "message": "Server is functional"})
    
    print("✅ Routes defined")
    print("\n🚀 Starting server on http://localhost:5000")
    print("📝 Open your browser to: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)
    
except Exception as e:
    print(f"❌ ERROR: {e}")
    print("Try installing Flask: pip install flask")
