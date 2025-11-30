# Real-time Weather Setup Guide

## Current Status
- ✅ Enhanced demo mode with seasonal patterns
- ⚠️ Real-time weather requires API key

## To Enable Real-time Weather Data:

### 1. Get OpenWeather API Key
- Visit: https://openweathermap.org/api
- Sign up for free account
- Get your API key

### 2. Configure API Key
- Open `.env` file in project root
- Replace: `OPENWEATHER_API_KEY=`
- With: `OPENWEATHER_API_KEY=your_actual_api_key`

### 3. Restart Server
```bash
python app.py
```

## Features
- ✅ Real-time weather for any location
- ✅ 5-day forecast
- ✅ Weather-based farming alerts
- ✅ Multilingual support (English/Nepali)
- ✅ Seasonal crop recommendations

## Current Demo Mode
The system provides realistic weather data based on:
- Current month and season
- Nepal's typical weather patterns
- Monsoon and dry season variations
- Temperature ranges appropriate for each month

## Benefits of Real-time Weather
- Actual current conditions
- Accurate forecasts
- Real precipitation data
- Live wind and humidity readings
- Weather alerts and warnings
