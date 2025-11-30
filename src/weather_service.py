try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False

import os
from datetime import datetime, timedelta
from typing import Dict, Any, List

class WeatherService:
    """Weather-based farming alerts and recommendations"""
    
    def __init__(self):
        self.api_key = os.getenv('OPENWEATHER_API_KEY')
        self.base_url = "http://api.openweathermap.org/data/2.5"
        
        # Major cities in Gandaki Province
        self.gandaki_cities = {
            'Pokhara': {'lat': 28.2096, 'lon': 83.9856, 'elevation': 827},
            'Gorkha': {'lat': 28.0000, 'lon': 84.6167, 'elevation': 1000},
            'Lamjung': {'lat': 28.2333, 'lon': 84.3833, 'elevation': 850},
            'Tanahun': {'lat': 27.9167, 'lon': 84.2500, 'elevation': 450},
            'Syangja': {'lat': 28.0833, 'lon': 83.8667, 'elevation': 900},
            'Kaski': {'lat': 28.2167, 'lon': 83.9833, 'elevation': 827},
            'Parbat': {'lat': 28.2167, 'lon': 83.6833, 'elevation': 1200},
            'Baglung': {'lat': 28.2667, 'lon': 83.5833, 'elevation': 980},
            'Myagdi': {'lat': 28.6000, 'lon': 83.5500, 'elevation': 1200},
            'Mustang': {'lat': 28.7833, 'lon': 83.7833, 'elevation': 2800},
            'Manang': {'lat': 28.6667, 'lon': 84.0167, 'elevation': 3500}
        }
        
        # Weather alert thresholds
        self.alert_thresholds = {
            'extreme_heat': 35,
            'extreme_cold': 5,
            'high_humidity': 85,
            'low_humidity': 30,
            'strong_wind': 25,
            'heavy_rain': 50,  # mm per hour
            'frost_risk': 2,
            'drought_risk': 20  # humidity percentage
        }
        
        # Weather-based farming advice
        self.weather_advice = {
            'rain': {
                'english': {
                    'advice': 'Avoid field work during rainy conditions',
                    'actions': [
                        'Check field drainage systems',
                        'Control water levels in rice fields',
                        'Increased risk of pests and diseases'
                    ]
                },
                'nepali': {
                    'advice': 'पानी परेको अवस्थामा खेत काम नगर्नुहोस्',
                    'actions': [
                        'खेतको पानी निकास जाँच गर्नुहोस्',
                        'धान खेतमा पानीको स्तर नियन्त्रण गर्नुहोस्',
                        'कीरा र रोगको सम्भावना बढेको छ'
                    ]
                }
            },
            'sunny': {
                'english': {
                    'advice': 'Perfect weather for sowing and field work',
                    'actions': [
                        'Good time for grain drying activities',
                        'Ideal conditions for seed sowing',
                        'Check irrigation requirements'
                    ]
                },
                'nepali': {
                    'advice': 'घाम लागेको दिनमा छर्ने काम गर्नुहोस्',
                    'actions': [
                        'धान सुकाउने काम गर्नुहोस्',
                        'बीउ छर्न राम्रो समय',
                        'पानी हाल्ने आवश्यकता जाँच गर्नुहोस्'
                    ]
                }
            },
            'cloudy': {
                'english': {
                    'advice': 'Take precautions during cloudy weather',
                    'actions': [
                        'Good time for transplanting activities',
                        'Prepare for possible rainfall',
                        'Optimal time for fertilizer application'
                    ]
                },
                'nepali': {
                    'advice': 'बादल लागेको दिनमा सावधानी अपनाउनुहोस्',
                    'actions': [
                        'रोपाई काम गर्न राम्रो समय',
                        'पानी पर्न सक्ने तयारी गर्नुहोस्',
                        'उर्वरक हाल्न उत्तम समय'
                    ]
                }
            }
        }
        
        # Critical weather thresholds for alerts
        self.thresholds = {
            'heavy_rain': 50,  # mm per day
            'drought_days': 7,  # consecutive days without rain
            'high_temp': 35,   # Celsius
            'low_temp': 5,     # Celsius
            'high_humidity': 85,  # percentage
            'strong_wind': 25   # km/h
        }
    
    def get_current_weather(self, location: str = 'Kathmandu') -> Dict[str, Any]:
        """Get current weather for specified location"""
        # Check if API key is properly configured
        if not self.api_key or self.api_key == 'your-openweather-api-key' or len(self.api_key) < 10:
            # Enhanced demo mode with realistic data
            import random
            from datetime import datetime
            
            # Generate realistic weather based on current month
            current_month = datetime.now().month
            
            # Nepal weather patterns by month
            weather_patterns = {
                1: {'temp': (8, 20), 'humidity': (50, 70), 'desc': 'clear sky'},  # January
                2: {'temp': (10, 22), 'humidity': (45, 65), 'desc': 'few clouds'},  # February
                3: {'temp': (15, 28), 'humidity': (40, 60), 'desc': 'partly cloudy'},  # March
                4: {'temp': (18, 32), 'humidity': (35, 55), 'desc': 'clear sky'},  # April
                5: {'temp': (22, 35), 'humidity': (40, 65), 'desc': 'scattered clouds'},  # May
                6: {'temp': (24, 32), 'humidity': (70, 90), 'desc': 'light rain'},  # June
                7: {'temp': (24, 30), 'humidity': (80, 95), 'desc': 'moderate rain'},  # July
                8: {'temp': (24, 30), 'humidity': (85, 95), 'desc': 'heavy rain'},  # August
                9: {'temp': (22, 28), 'humidity': (75, 85), 'desc': 'light rain'},  # September
                10: {'temp': (18, 26), 'humidity': (60, 75), 'desc': 'clear sky'},  # October
                11: {'temp': (12, 23), 'humidity': (55, 70), 'desc': 'few clouds'},  # November
                12: {'temp': (8, 20), 'humidity': (50, 70), 'desc': 'clear sky'}   # December
            }
            
            pattern = weather_patterns.get(current_month, weather_patterns[1])
            
            return {
                'location': location,
                'temperature': random.randint(pattern['temp'][0], pattern['temp'][1]),
                'humidity': random.randint(pattern['humidity'][0], pattern['humidity'][1]),
                'description': pattern['desc'],
                'wind_speed': random.randint(5, 15),
                'pressure': random.randint(1010, 1020),
                'visibility': random.randint(8, 15),
                'demo_mode': True,
                'timestamp': datetime.now().isoformat(),
                'note': 'Real-time weather requires OpenWeather API key'
            }
        
        # Real API call with proper error handling
        try:
            if not REQUESTS_AVAILABLE:
                return {
                    'error': 'Requests library not available',
                    'location': location,
                    'demo_mode': True,
                    'message': 'इन्टरनेट जडान आवश्यक छ'
                }
            
            url = f"{self.base_url}/weather"
            params = {
                'q': location,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if response.status_code == 200:
                return {
                    'location': data['name'],
                    'temperature': data['main']['temp'],
                    'humidity': data['main']['humidity'],
                    'description': data['weather'][0]['description'],
                    'wind_speed': data.get('wind', {}).get('speed', 0),
                    'pressure': data['main']['pressure'],
                    'visibility': data.get('visibility', 0) / 1000,  # Convert to km
                    'demo_mode': False
                }
            else:
                raise Exception(f"Weather API error: {data.get('message', 'Unknown error')}")
        
        except Exception as e:
            return {
                'error': str(e),
                'location': location,
                'demo_mode': True,
                'message': 'मौसम जानकारी प्राप्त गर्न सकिएन'
            }
    
    def get_gandaki_weather(self, language: str = 'english') -> Dict[str, Any]:
        """Get weather data for all major cities in Gandaki Province"""
        gandaki_weather = {}
        
        for city, coordinates in self.gandaki_cities.items():
            try:
                weather_data = self.get_current_weather(city)
                
                # Add altitude adjustment for temperature
                if not weather_data.get('demo_mode'):
                    # Adjust temperature based on elevation (approx 6.5°C per 1000m)
                    altitude_adjustment = (coordinates['elevation'] - 827) * 0.0065  # Relative to Pokhara
                    weather_data['temperature'] -= altitude_adjustment
                
                # Add farming recommendations based on weather
                weather_data['farming_advice'] = self._get_farming_advice_by_weather(
                    weather_data, language
                )
                
                gandaki_weather[city] = weather_data
                
            except Exception as e:
                gandaki_weather[city] = {
                    'error': str(e),
                    'location': city,
                    'coordinates': coordinates
                }
        
        return {
            'province': 'Gandaki',
            'cities': gandaki_weather,
            'summary': self._generate_province_summary(gandaki_weather, language),
            'timestamp': datetime.now().isoformat()
        }
    
    def get_weather_alerts(self, location: str = 'Pokhara', language: str = 'english') -> Dict[str, Any]:
        """Generate comprehensive weather alerts for farming"""
        weather_data = self.get_current_weather(location)
        alerts = []
        
        # Temperature alerts
        if weather_data.get('temperature', 0) > self.alert_thresholds['extreme_heat']:
            alerts.append({
                'type': 'extreme_heat',
                'severity': 'high',
                'message': self._get_alert_message('extreme_heat', language),
                'farming_impact': self._get_farming_impact('extreme_heat', language),
                'recommendations': self._get_recommendations('extreme_heat', language)
            })
        
        if weather_data.get('temperature', 0) < self.alert_thresholds['extreme_cold']:
            alerts.append({
                'type': 'extreme_cold',
                'severity': 'high',
                'message': self._get_alert_message('extreme_cold', language),
                'farming_impact': self._get_farming_impact('extreme_cold', language),
                'recommendations': self._get_recommendations('extreme_cold', language)
            })
        
        # Humidity alerts
        if weather_data.get('humidity', 0) > self.alert_thresholds['high_humidity']:
            alerts.append({
                'type': 'high_humidity',
                'severity': 'medium',
                'message': self._get_alert_message('high_humidity', language),
                'farming_impact': self._get_farming_impact('high_humidity', language),
                'recommendations': self._get_recommendations('high_humidity', language)
            })
        
        if weather_data.get('humidity', 0) < self.alert_thresholds['low_humidity']:
            alerts.append({
                'type': 'low_humidity',
                'severity': 'medium',
                'message': self._get_alert_message('low_humidity', language),
                'farming_impact': self._get_farming_impact('low_humidity', language),
                'recommendations': self._get_recommendations('low_humidity', language)
            })
        
        # Wind alerts
        if weather_data.get('wind_speed', 0) > self.alert_thresholds['strong_wind']:
            alerts.append({
                'type': 'strong_wind',
                'severity': 'medium',
                'message': self._get_alert_message('strong_wind', language),
                'farming_impact': self._get_farming_impact('strong_wind', language),
                'recommendations': self._get_recommendations('strong_wind', language)
            })
        
        # Frost risk (temperature < 2°C)
        if weather_data.get('temperature', 0) < self.alert_thresholds['frost_risk']:
            alerts.append({
                'type': 'frost_risk',
                'severity': 'high',
                'message': self._get_alert_message('frost_risk', language),
                'farming_impact': self._get_farming_impact('frost_risk', language),
                'recommendations': self._get_recommendations('frost_risk', language)
            })
        
        # Drought risk (low humidity + high temperature)
        if (weather_data.get('humidity', 0) < self.alert_thresholds['drought_risk'] and 
            weather_data.get('temperature', 0) > 30):
            alerts.append({
                'type': 'drought_risk',
                'severity': 'high',
                'message': self._get_alert_message('drought_risk', language),
                'farming_impact': self._get_farming_impact('drought_risk', language),
                'recommendations': self._get_recommendations('drought_risk', language)
            })
        
        return {
            'location': location,
            'current_weather': weather_data,
            'alerts': alerts,
            'alert_count': len(alerts),
            'highest_severity': self._get_highest_severity(alerts),
            'timestamp': datetime.now().isoformat()
        }
    
    def get_weather_forecast(self, location: str = 'Kathmandu', days: int = 5) -> Dict[str, Any]:
        """Get weather forecast for specified location"""
        try:
            if not self.api_key:
                # Demo mode
                return {
                    'location': location,
                    'forecast': [
                        {'date': 'आज', 'temp': 25, 'description': 'partly cloudy', 'rain_chance': 20},
                        {'date': 'भोली', 'temp': 27, 'description': 'sunny', 'rain_chance': 10},
                        {'date': 'पर्सी', 'temp': 23, 'description': 'rainy', 'rain_chance': 80}
                    ],
                    'demo_mode': True
                }
            
            url = f"{self.base_url}/forecast"
            params = {
                'q': location,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(url, params=params)
            data = response.json()
            
            if response.status_code == 200:
                forecast = []
                for item in data['list'][:days*8]:  # 8 forecasts per day (3-hour intervals)
                    if len(forecast) < days:
                        forecast.append({
                            'date': datetime.fromtimestamp(item['dt']).strftime('%Y-%m-%d'),
                            'temp': item['main']['temp'],
                            'description': item['weather'][0]['description'],
                            'rain_chance': item.get('pop', 0) * 100  # Probability of precipitation
                        })
                
                return {
                    'location': data['city']['name'],
                    'forecast': forecast,
                    'demo_mode': False
                }
            else:
                raise Exception(f"Forecast API error: {data.get('message', 'Unknown error')}")
        
        except Exception as e:
            return {
                'error': str(e),
                'location': location,
                'demo_mode': True
            }
    
    def analyze_weather_for_farming(self, weather_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze weather conditions and provide farming recommendations"""
        try:
            analysis = {
                'alerts': [],
                'recommendations': [],
                'risk_level': 'low',
                'suitable_activities': []
            }
            
            temp = weather_data.get('temperature', 25)
            humidity = weather_data.get('humidity', 70)
            description = weather_data.get('description', '').lower()
            wind_speed = weather_data.get('wind_speed', 0)
            
            # Temperature analysis
            if temp > self.thresholds['high_temp']:
                analysis['alerts'].append('उच्च तापक्रम: पानीको व्यवस्था गर्नुहोस्')
                analysis['risk_level'] = 'high'
            elif temp < self.thresholds['low_temp']:
                analysis['alerts'].append('कम तापक्रम: शीतबाट बचाउनुहोस्')
                analysis['risk_level'] = 'medium'
            
            # Humidity analysis
            if humidity > self.thresholds['high_humidity']:
                analysis['alerts'].append('उच्च आर्द्रता: रोग फैलने खतरा')
                analysis['recommendations'].append('कवकनाशी दवाइ प्रयोग गर्नुहोस्')
            
            # Wind analysis
            if wind_speed > self.thresholds['strong_wind']:
                analysis['alerts'].append('तेज हावा: बालीलाई सहारा दिनुहोस्')
            
            # Weather condition analysis
            if 'rain' in description:
                analysis['recommendations'].extend(self.weather_advice['rain']['nepali']['actions'])
                analysis['suitable_activities'].append('धान खेतको हेरचाह')
            elif 'clear' in description or 'sunny' in description:
                analysis['recommendations'].extend(self.weather_advice['sunny']['nepali']['actions'])
                analysis['suitable_activities'].extend(['बीउ छर्ने', 'धान सुकाउने'])
            elif 'cloud' in description:
                analysis['recommendations'].extend(self.weather_advice['cloudy']['nepali']['actions'])
                analysis['suitable_activities'].extend(['रोपाई', 'मल हाल्ने'])
            
            return analysis
        
        except Exception as e:
            return {
                'error': str(e),
                'alerts': ['मौसम विश्लेषण गर्न सकिएन'],
                'recommendations': ['सामान्य सावधानी अपनाउनुहोस्']
            }
    
    def get_farming_alerts(self, location: str = 'Kathmandu', 
                          language: str = 'nepali') -> Dict[str, Any]:
        """Get comprehensive farming alerts based on weather"""
        try:
            # Get current weather
            current_weather = self.get_current_weather(location)
            
            # Get forecast
            forecast = self.get_weather_forecast(location)
            
            # Analyze weather for farming
            analysis = self.analyze_weather_for_farming(current_weather)
            
            # Combine all information
            alerts = {
                'location': location,
                'current_weather': current_weather,
                'forecast': forecast.get('forecast', []),
                'analysis': analysis,
                'emergency_alerts': self.get_emergency_alerts(current_weather, forecast),
                'irrigation_advice': self.get_irrigation_advice(current_weather, forecast),
                'pest_warnings': self.get_pest_warnings(current_weather)
            }
            
            return alerts
        
        except Exception as e:
            return {
                'error': str(e),
                'location': location,
                'message': 'मौसम आधारित सुझाव प्राप्त गर्न सकिएन'
            }
    
    def get_emergency_alerts(self, current: Dict, forecast: Dict) -> List[str]:
        """Get emergency weather alerts"""
        alerts = []
        
        # Check for extreme weather in forecast
        for day in forecast.get('forecast', []):
            if day.get('rain_chance', 0) > 80:
                alerts.append('भारी वर्षाको सम्भावना - खेतको तयारी गर्नुहोस्')
                break
        
        # Check current conditions
        temp = current.get('temperature', 25)
        if temp > 35:
            alerts.append('अत्यधिक गर्मी - बालीलाई छाया दिनुहोस्')
        elif temp < 5:
            alerts.append('अत्यधिक चिसो - शीतबाट बचाउनुहोस्')
        
        return alerts
    
    def get_irrigation_advice(self, current: Dict, forecast: Dict) -> Dict[str, str]:
        """Get irrigation recommendations based on weather"""
        advice = {
            'immediate': 'सामान्य सिंचाई जारी राख्नुहोस्',
            'next_3_days': 'मौसम अनुसार पानी हाल्नुहोस्'
        }
        
        # Check if rain is expected
        rain_expected = any(day.get('rain_chance', 0) > 50 
                           for day in forecast.get('forecast', [])[:3])
        
        if rain_expected:
            advice['immediate'] = 'पानी पर्ने सम्भावना - सिंचाई घटाउनुहोस्'
            advice['next_3_days'] = 'वर्षाको कारण सिंचाई आवश्यक नपर्न सक्छ'
        else:
            temp = current.get('temperature', 25)
            if temp > 30:
                advice['immediate'] = 'गर्मीको कारण बढी पानी आवश्यक'
        
        return advice
    
    def get_pest_warnings(self, weather: Dict) -> List[str]:
        """Get pest and disease warnings based on weather"""
        warnings = []
        
        humidity = weather.get('humidity', 70)
        temp = weather.get('temperature', 25)
        
        if humidity > 80 and 20 < temp < 30:
            warnings.append('फङ्गल रोग फैलने उच्च सम्भावना')
            warnings.append('कवकनाशी दवाइ तयार राख्नुहोस्')
        
        if temp > 25 and humidity < 60:
            warnings.append('कीराको आक्रमण बढ्न सक्छ')
            warnings.append('नियमित निरीक्षण गर्नुहोस्')
        
        return warnings

    def _get_farming_advice_by_weather(self, weather_data: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Get farming advice based on weather conditions"""
        temp = weather_data.get('temperature', 25)
        humidity = weather_data.get('humidity', 70)
        description = weather_data.get('description', '').lower()
        
        advice = {
            'suitable_activities': [],
            'avoid_activities': [],
            'recommendations': []
        }
        
        if language == 'nepali':
            if 'rain' in description:
                advice['suitable_activities'] = ['धान रोपाई', 'सिंचाई रोक्नुहोस्']
                advice['avoid_activities'] = ['धान काट्ने', 'खेत जोत्ने']
                advice['recommendations'] = ['पानी निकास जाँच गर्नुहोस्', 'बाली संरक्षण गर्नुहोस्']
            elif temp > 30:
                advice['suitable_activities'] = ['सुकेको धान भण्डारण', 'छाया प्रदान गर्नुहोस्']
                advice['avoid_activities'] = ['दिउँसो खेत काम']
                advice['recommendations'] = ['पानी थप्नुहोस्', 'बिरुवालाई छाया दिनुहोस्']
            elif temp < 10:
                advice['suitable_activities'] = ['शीतकालीन तयारी', 'फसल सुरक्षा']
                advice['avoid_activities'] = ['नयाँ बीउ रोप्ने']
                advice['recommendations'] = ['शीतबाट बचाउनुहोस्', 'हावा रोक्ने व्यवस्था गर्नुहोस्']
        else:
            # English advice
            if 'rain' in description:
                advice['suitable_activities'] = ['Rice planting', 'Stop irrigation']
                advice['avoid_activities'] = ['Harvesting', 'Field plowing']
                advice['recommendations'] = ['Check drainage', 'Protect crops']
            elif temp > 30:
                advice['suitable_activities'] = ['Grain storage', 'Provide shade']
                advice['avoid_activities'] = ['Midday field work']
                advice['recommendations'] = ['Increase watering', 'Provide plant shade']
            elif temp < 10:
                advice['suitable_activities'] = ['Winter preparation', 'Crop protection']
                advice['avoid_activities'] = ['New seed sowing']
                advice['recommendations'] = ['Protect from frost', 'Wind protection']
        
        return advice
    
    def _generate_province_summary(self, gandaki_weather: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Generate weather summary for Gandaki Province"""
        successful_cities = [city for city, data in gandaki_weather.items() if 'error' not in data]
        
        if not successful_cities:
            return {'error': 'No weather data available'}
        
        temperatures = [gandaki_weather[city]['temperature'] for city in successful_cities]
        humidity_levels = [gandaki_weather[city]['humidity'] for city in successful_cities]
        
        avg_temp = sum(temperatures) / len(temperatures)
        avg_humidity = sum(humidity_levels) / len(humidity_levels)
        
        if language == 'nepali':
            return {
                'average_temperature': round(avg_temp, 1),
                'average_humidity': round(avg_humidity, 1),
                'cities_count': len(successful_cities),
                'warmest_city': max(successful_cities, key=lambda x: gandaki_weather[x]['temperature']),
                'coolest_city': min(successful_cities, key=lambda x: gandaki_weather[x]['temperature']),
                'summary_text': f'गण्डकी प्रदेशमा औसत तापक्रम {avg_temp:.1f}°C र आर्द्रता {avg_humidity:.1f}% छ'
            }
        else:
            return {
                'average_temperature': round(avg_temp, 1),
                'average_humidity': round(avg_humidity, 1),
                'cities_count': len(successful_cities),
                'warmest_city': max(successful_cities, key=lambda x: gandaki_weather[x]['temperature']),
                'coolest_city': min(successful_cities, key=lambda x: gandaki_weather[x]['temperature']),
                'summary_text': f'Gandaki Province average temperature is {avg_temp:.1f}°C with {avg_humidity:.1f}% humidity'
            }
    
    def _get_alert_message(self, alert_type: str, language: str) -> str:
        """Get alert message based on type and language"""
        messages = {
            'extreme_heat': {
                'nepali': 'अति उच्च तापक्रम चेतावनी - 35°C भन्दा माथि',
                'english': 'Extreme heat warning - Above 35°C'
            },
            'extreme_cold': {
                'nepali': 'अति चिसो चेतावनी - 5°C भन्दा तल',
                'english': 'Extreme cold warning - Below 5°C'
            },
            'high_humidity': {
                'nepali': 'उच्च आर्द्रता चेतावनी - 85% भन्दा माथि',
                'english': 'High humidity warning - Above 85%'
            },
            'low_humidity': {
                'nepali': 'कम आर्द्रता चेतावनी - 30% भन्दा तल',
                'english': 'Low humidity warning - Below 30%'
            },
            'strong_wind': {
                'nepali': 'तेज हावा चेतावनी - 25 km/h भन्दा माथि',
                'english': 'Strong wind warning - Above 25 km/h'
            },
            'frost_risk': {
                'nepali': 'शीत जोखिम चेतावनी - 2°C भन्दा तल',
                'english': 'Frost risk warning - Below 2°C'
            },
            'drought_risk': {
                'nepali': 'खडेरी जोखिम चेतावनी - कम आर्द्रता र उच्च तापक्रम',
                'english': 'Drought risk warning - Low humidity and high temperature'
            }
        }
        
        return messages.get(alert_type, {}).get(language, messages[alert_type]['english'])
    
    def _get_farming_impact(self, alert_type: str, language: str) -> str:
        """Get farming impact description"""
        impacts = {
            'extreme_heat': {
                'nepali': 'बालीमा तनाव, पानीको आवश्यकता बढ्ने, फल-फूल झर्ने',
                'english': 'Crop stress, increased water needs, fruit drop'
            },
            'extreme_cold': {
                'nepali': 'शीत क्षति, बृद्धि रोकिने, फ्रस्ट डामेज',
                'english': 'Frost damage, stunted growth, plant injury'
            },
            'high_humidity': {
                'nepali': 'फङ्गल रोग बढ्ने, कीरा-जन्तुको वृद्धि',
                'english': 'Increased fungal diseases, pest proliferation'
            },
            'low_humidity': {
                'nepali': 'पानीको कमी, बिरुवा सुक्ने, धूलोको समस्या',
                'english': 'Water stress, plant wilting, dust problems'
            },
            'strong_wind': {
                'nepali': 'बिरुवा ढल्ने, फल-फूल झर्ने, भौतिक क्षति',
                'english': 'Plant lodging, fruit drop, physical damage'
            },
            'frost_risk': {
                'nepali': 'शीत क्षति, नयाँ पात मर्ने, फसल नष्ट',
                'english': 'Frost damage, new leaf death, crop loss'
            },
            'drought_risk': {
                'nepali': 'फसल सुक्ने, उत्पादन घट्ने, माटो फाट्ने',
                'english': 'Crop withering, yield reduction, soil cracking'
            }
        }
        
        return impacts.get(alert_type, {}).get(language, impacts[alert_type]['english'])
    
    def _get_recommendations(self, alert_type: str, language: str) -> List[str]:
        """Get recommendations based on alert type"""
        recommendations = {
            'extreme_heat': {
                'nepali': [
                    'बिहान र बेलुकी पानी दिनुहोस्',
                    'छाया प्रदान गर्नुहोस्',
                    'मल्चिङ प्रयोग गर्नुहोस्',
                    'दिउँसो खेत काम नगर्नुहोस्'
                ],
                'english': [
                    'Water early morning and evening',
                    'Provide shade to crops',
                    'Use mulching',
                    'Avoid midday field work'
                ]
            },
            'extreme_cold': {
                'nepali': [
                    'शीत संरक्षण गर्नुहोस्',
                    'हावा रोक्ने व्यवस्था गर्नुहोस्',
                    'प्लास्टिक टनल प्रयोग गर्नुहोस्',
                    'पानी कम दिनुहोस्'
                ],
                'english': [
                    'Provide frost protection',
                    'Install windbreaks',
                    'Use plastic tunnels',
                    'Reduce watering'
                ]
            },
            'high_humidity': {
                'nepali': [
                    'हावा चलाचल बढाउनुहोस्',
                    'कवकनाशी दवाइ प्रयोग गर्नुहोस्',
                    'अतिरिक्त पानी नदिनुहोस्',
                    'बाली निरीक्षण गर्नुहोस्'
                ],
                'english': [
                    'Improve air circulation',
                    'Apply fungicides',
                    'Reduce watering',
                    'Monitor crops regularly'
                ]
            },
            'low_humidity': {
                'nepali': [
                    'सिंचाई बढाउनुहोस्',
                    'मल्चिङ प्रयोग गर्नुहोस्',
                    'ह्युमिडिफायर राख्नुहोस्',
                    'पानी स्प्रे गर्नुहोस्'
                ],
                'english': [
                    'Increase irrigation',
                    'Use mulching',
                    'Install humidifiers',
                    'Spray water on leaves'
                ]
            },
            'strong_wind': {
                'nepali': [
                    'हावा रोक्ने व्यवस्था गर्नुहोस्',
                    'बिरुवा साहारा दिनुहोस्',
                    'फसल काट्ने तयारी गर्नुहोस्',
                    'सुरक्षा जाल प्रयोग गर्नुहोस्'
                ],
                'english': [
                    'Install windbreaks',
                    'Provide plant support',
                    'Prepare for harvest',
                    'Use protective nets'
                ]
            },
            'frost_risk': {
                'nepali': [
                    'शीत संरक्षण गर्नुहोस्',
                    'धुवाँ जलाउनुहोस्',
                    'पानीको स्प्रे गर्नुहोस्',
                    'कभर प्रयोग गर्नुहोस्'
                ],
                'english': [
                    'Provide frost protection',
                    'Light smudge pots',
                    'Spray water',
                    'Use covers'
                ]
            },
            'drought_risk': {
                'nepali': [
                    'पानी संरक्षण गर्नुहोस्',
                    'ड्रिप सिंचाई प्रयोग गर्नुहोस्',
                    'सुक्खा प्रतिरोधी बाली रोप्नुहोस्',
                    'मल्चिङ प्रयोग गर्नुहोस्'
                ],
                'english': [
                    'Conserve water',
                    'Use drip irrigation',
                    'Plant drought-resistant crops',
                    'Use mulching'
                ]
            }
        }
        
        return recommendations.get(alert_type, {}).get(language, recommendations[alert_type]['english'])
    
    def _get_highest_severity(self, alerts: List[Dict]) -> str:
        """Get the highest severity level from alerts"""
        if not alerts:
            return 'none'
        
        severity_levels = {'low': 1, 'medium': 2, 'high': 3}
        max_severity = max(alerts, key=lambda x: severity_levels.get(x['severity'], 0))
        
        return max_severity['severity']
