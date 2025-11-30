@echo off
echo 🌾 AGRISATHI ENHANCED SYSTEM - STARTING...
echo ==========================================

cd /d "C:\hackthon"

echo 📍 Current Directory: %CD%
echo 🐍 Using Python: C:/hackthon/.venv/Scripts/python.exe

echo.
echo 🚀 Starting AgriSathi Enhanced Server...
echo 📡 Server will be available at: http://localhost:5000
echo 📚 API Documentation: http://localhost:5000/api/v3/documentation
echo 🏥 Health Check: http://localhost:5000/api/v3/system/health
echo.
echo ⚠️  Press Ctrl+C to stop the server
echo ==========================================

"C:/hackthon/.venv/Scripts/python.exe" run_agrisathi.py

pause
