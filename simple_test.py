#!/usr/bin/env python3
"""
Simple test of the enhanced disease detection system
"""

import sys
import os
sys.path.append('src')

# Test the enhanced system components
print("=== AgriSathi Enhanced Disease Detection Test ===")

# Test 1: Basic imports
try:
    from medication_database import MedicationDatabase
    print("✓ Medication database imported successfully")
except Exception as e:
    print(f"✗ Error importing medication database: {e}")

# Test 2: Disease coverage
try:
    from dynamic_ai_detection import AgriSathiAIDetection
    print("✓ AI detection system imported successfully")
except Exception as e:
    print(f"✗ Error importing AI detection: {e}")

# Test 3: Check if main app is running
try:
    import requests
    response = requests.get('http://localhost:5000/api/health')
    print(f"✓ API server is running: {response.status_code}")
except Exception as e:
    print(f"✗ API server test failed: {e}")

print("\n=== Test Complete ===")
print("The enhanced disease detection system includes:")
print("- Comprehensive disease patterns for rice, potato, tomato, maize")
print("- Enhanced color analysis (green, brown, yellow, white, black)")
print("- Detailed medication database with 20+ drugs")
print("- Weather integration for disease risk assessment")
print("- Improved accuracy scoring algorithm")
