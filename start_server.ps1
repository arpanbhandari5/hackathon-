# PowerShell script to start AgriSathi server
Write-Host "Starting AgriSathi Enhanced System..." -ForegroundColor Green
Write-Host "=" * 50 -ForegroundColor Yellow

Set-Location "C:\hackthon"

# Use virtual environment Python
Write-Host "Using Virtual Environment Python..." -ForegroundColor Cyan
Write-Host "Starting main AgriSathi application..." -ForegroundColor Yellow
& "C:\hackthon\.venv\Scripts\python.exe" "app.py"
