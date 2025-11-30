#!/usr/bin/env python3
"""
AgriSathi System Validator
Quick validation of complete system
"""

import requests
import json
from datetime import datetime

print("🔍 AGRISATHI SYSTEM VALIDATOR")
print("=" * 40)

base_url = "http://localhost:5000"

def quick_test():
    """Quick system validation"""
    try:
        print("🌐 Testing server connection...")
        response = requests.get(f"{base_url}/api/health", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Server is running!")
            print(f"   Version: {data.get('version', 'Unknown')}")
            print(f"   Status: {data.get('status', 'Unknown')}")
            
            if 'modules' in data:
                modules = data['modules']
                active = sum(modules.values())
                total = len(modules)
                print(f"   Modules: {active}/{total} active")
            
            print(f"\n🔗 Access your system:")
            print(f"   Main: {base_url}")
            print(f"   Health: {base_url}/api/health")
            print(f"   Features: {base_url}/api/farmer/register")
            
            return True
            
        else:
            print(f"⚠️  Server responded with status: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server")
        print("\n🚀 To start the server:")
        print("   Option 1: .\\start_server_with_venv.bat")
        print("   Option 2: C:\\hackthon\\.venv\\Scripts\\python.exe start_complete_agrisathi.py")
        return False
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == "__main__":
    if quick_test():
        print("\n🎉 AGRISATHI SYSTEM IS READY!")
    else:
        print("\n🔧 Please start the server first")
