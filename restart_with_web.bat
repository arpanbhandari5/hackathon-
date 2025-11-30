@echo off
echo 🔄 RESTARTING AGRISATHI WITH WEB INTERFACE
echo =========================================
echo.
echo 🛑 If server is running, press Ctrl+C to stop it first
echo ⏳ Then run this script to restart with web interface
echo.
cd /d C:\hackthon
echo 🚀 Starting AgriSathi with Beautiful Web Interface...
echo.
C:\hackthon\.venv\Scripts\python.exe start_complete_agrisathi.py
pause
