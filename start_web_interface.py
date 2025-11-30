#!/usr/bin/env python3
"""
Quick AgriSathi Web Interface Launcher
Uses the original working app.py with beautiful web interface
"""

import sys
import os
from pathlib import Path

print("🌐 AGRISATHI WEB INTERFACE LAUNCHER")
print("=" * 45)
print("🎨 Loading Beautiful Web Interface...")
print("📱 Mobile-Friendly Agricultural Companion")
print("-" * 45)

# Set up paths
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))
os.chdir(current_dir)

# Check if static directory exists
static_dir = current_dir / "static"
if static_dir.exists():
    html_files = list(static_dir.glob("*.html"))
    print(f"✅ Static directory found with {len(html_files)} HTML files")
    for html_file in html_files[:5]:  # Show first 5
        print(f"   📄 {html_file.name}")
else:
    print("❌ Static directory not found!")
    sys.exit(1)

print(f"\n🚀 Starting web server...")
print("📡 Server will be available at: http://localhost:5000")
print("🌐 Main interface: http://localhost:5000")
print("📊 Admin panel: http://localhost:5000/admin")
print("🌾 My Farm: http://localhost:5000/my-farm")
print("\n🛑 Press Ctrl+C to stop the server")
print("=" * 45)

try:
    # Import and run the original app
    from app import app
    
    if __name__ == '__main__':
        app.run(
            host='0.0.0.0',
            port=int(os.getenv('PORT', 5000)),
            debug=False,
            use_reloader=False
        )
        
except ImportError as e:
    print(f"❌ Could not import app.py: {e}")
    print("💡 Make sure all dependencies are installed")
    
except Exception as e:
    print(f"❌ Error starting server: {e}")
    import traceback
    traceback.print_exc()
    
input("\nPress Enter to exit...")
