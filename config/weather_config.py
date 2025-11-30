# AgriSathi Weather Configuration
# Configuration for real-time weather integration

# Weather API Settings
WEATHER_PROVIDER = "openweather"
WEATHER_UPDATE_INTERVAL = 300  # 5 minutes
WEATHER_CACHE_DURATION = 600   # 10 minutes

# Gandaki Province Cities
GANDAKI_CITIES = [
    "Pokhara", "Gorkha", "Lamjung", "Tanahun", "Syangja",
    "Kaski", "Parbat", "Baglung", "Myagdi", "Mustang", "Manang"
]

# Alert Thresholds
EXTREME_HEAT_THRESHOLD = 35
EXTREME_COLD_THRESHOLD = 5
HIGH_HUMIDITY_THRESHOLD = 85
LOW_HUMIDITY_THRESHOLD = 30
STRONG_WIND_THRESHOLD = 25
FROST_RISK_THRESHOLD = 2

# Demo Mode Settings
DEMO_MODE_ENABLED = true
DEMO_DATA_REALISTIC = true
DEMO_SEASONAL_VARIATION = true
