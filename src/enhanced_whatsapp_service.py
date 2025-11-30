#!/usr/bin/env python3
"""
Enhanced WhatsApp Integration Service for AgriSathi
Rich media sharing, voice messages, and farmer community features
"""

import os
import sys
import json
import base64
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass
import requests
import mimetypes
from pathlib import Path
import logging

# Add project path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

try:
    from src.sms_service import SMSService
    from src.enhanced_ml_ai_detection import enhanced_ml_detector
    SMS_SERVICE_AVAILABLE = True
except ImportError:
    SMS_SERVICE_AVAILABLE = False

@dataclass
class WhatsAppMessage:
    """WhatsApp message structure"""
    message_id: str
    farmer_phone: str
    message_type: str  # text, image, video, document, audio, location
    content: Any
    language: str
    timestamp: datetime
    delivery_status: str
    read_status: bool

@dataclass
class FarmerGroup:
    """Farmer community group"""
    group_id: str
    group_name: str
    district: str
    crop_focus: List[str]
    members: List[str]  # Phone numbers
    admin_phone: str
    created_date: datetime
    active: bool

class EnhancedWhatsAppService:
    """Advanced WhatsApp Business API integration for comprehensive farmer communication"""
    
    def __init__(self, config_dir: str = "config/whatsapp/"):
        self.config_dir = Path(config_dir)
        self.config_dir.mkdir(parents=True, exist_ok=True)
        
        # WhatsApp Business API configuration
        self.config = self._load_config()
        self.headers = {
            'Authorization': f'Bearer {self.config.get("access_token", "")}',
            'Content-Type': 'application/json'
        }
        
        # Message templates for different scenarios
        self.message_templates = self._load_message_templates()
        
        # Farmer groups database
        self.farmer_groups = self._load_farmer_groups()
        
        # Message history
        self.message_history = []
        
        # Initialize logging
        logging.basicConfig(
            filename=f"{self.config_dir}/whatsapp.log",
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        
        print("📱 Enhanced WhatsApp Service initialized")
        
    def setup_business_api(self, phone_number_id: str, access_token: str, 
                          app_id: str, app_secret: str) -> Dict[str, Any]:
        """Setup WhatsApp Business API with comprehensive configuration"""
        
        try:
            # Test API connection
            test_url = f"https://graph.facebook.com/v18.0/{phone_number_id}"
            test_headers = {
                'Authorization': f'Bearer {access_token}',
                'Content-Type': 'application/json'
            }
            
            response = requests.get(test_url, headers=test_headers)
            
            if response.status_code == 200:
                # Save configuration
                new_config = {
                    'phone_number_id': phone_number_id,
                    'access_token': access_token,
                    'app_id': app_id,
                    'app_secret': app_secret,
                    'base_url': 'https://graph.facebook.com/v18.0',
                    'webhook_verify_token': self._generate_webhook_token(),
                    'webhook_url': f"{os.getenv('APP_URL', 'https://localhost:5000')}/webhook/whatsapp",
                    'setup_date': datetime.now().isoformat(),
                    'active': True
                }
                
                self._save_config(new_config)
                self.config = new_config
                self.headers = {
                    'Authorization': f'Bearer {access_token}',
                    'Content-Type': 'application/json'
                }
                
                # Setup webhook
                webhook_setup = self._setup_webhook()
                
                # Create message templates
                template_setup = self._create_message_templates()
                
                return {
                    'status': 'success',
                    'message': 'WhatsApp Business API configured successfully',
                    'config': {
                        'phone_number_id': phone_number_id,
                        'webhook_url': new_config['webhook_url'],
                        'features_enabled': [
                            'Text messaging with multilingual support',
                            'Rich media sharing (images, videos, documents)',
                            'Voice message support',
                            'Location sharing',
                            'Interactive buttons and templates',
                            'Group messaging for farmer communities',
                            'Automated disease detection alerts',
                            'Weather and crop advisory',
                            'Market price notifications',
                            'Expert consultation booking'
                        ]
                    },
                    'webhook_setup': webhook_setup,
                    'templates': template_setup
                }
            else:
                raise Exception(f"API validation failed: {response.status_code} - {response.text}")
                
        except Exception as e:
            logging.error(f"WhatsApp setup error: {e}")
            return {
                'status': 'error',
                'message': f'WhatsApp setup failed: {str(e)}',
                'fallback': 'SMS service will be used as backup'
            }
    
    def send_disease_detection_alert(self, farmer_phone: str, detection_result: Dict[str, Any],
                                   image_path: str = None, language: str = 'nepali') -> Dict[str, Any]:
        """Send comprehensive disease detection alert with rich media"""
        
        try:
            disease = detection_result['disease']
            confidence = detection_result.get('confidence', 0.0)
            severity = detection_result.get('severity_score', 0)
            cost_benefit = detection_result.get('cost_benefit_analysis')
            
            # Send disease image first if available
            if image_path and os.path.exists(image_path):
                image_result = self._send_image_message(
                    farmer_phone, 
                    image_path, 
                    caption=self._get_image_caption(disease, confidence, language)
                )
            
            # Send detailed text message
            message_text = self._format_disease_alert_message(
                disease, confidence, severity, cost_benefit, language
            )
            
            text_result = self._send_text_message(farmer_phone, message_text)
            
            # Send interactive treatment options if available
            if cost_benefit and cost_benefit.get('treatment_options'):
                interactive_result = self._send_treatment_options(
                    farmer_phone, cost_benefit['treatment_options'], language
                )
            
            # Send voice guidance in local language
            voice_result = self._send_voice_guidance(farmer_phone, disease, language)
            
            # Log the alert
            self._log_message(farmer_phone, 'disease_alert', {
                'disease': disease,
                'confidence': confidence,
                'components_sent': ['image', 'text', 'interactive', 'voice']
            })
            
            return {
                'status': 'success',
                'message': 'Comprehensive disease alert sent',
                'components': {
                    'image': image_result if image_path else None,
                    'text': text_result,
                    'interactive': interactive_result if cost_benefit else None,
                    'voice': voice_result
                }
            }
            
        except Exception as e:
            logging.error(f"Disease alert error: {e}")
            return self._fallback_to_sms(farmer_phone, detection_result, language)
    
    def send_crop_advisory(self, farmer_phone: str, advisory_data: Dict[str, Any],
                         language: str = 'nepali') -> Dict[str, Any]:
        """Send comprehensive crop advisory with multimedia content"""
        
        try:
            crop_type = advisory_data.get('crop_type', 'general')
            stage = advisory_data.get('crop_stage', 'unknown')
            activities = advisory_data.get('pending_activities', [])
            weather_info = advisory_data.get('weather_forecast', {})
            
            # Send main advisory message
            advisory_text = self._format_crop_advisory(advisory_data, language)
            text_result = self._send_text_message(farmer_phone, advisory_text)
            
            # Send weather-integrated guidance
            if weather_info:
                weather_guidance = self._send_weather_guidance(farmer_phone, weather_info, language)
            
            # Send activity reminders with rich content
            activities_result = None
            if activities:
                activities_result = self._send_activity_reminders(farmer_phone, activities, language)
            
            # Send instructional videos if available
            video_result = self._send_instructional_video(farmer_phone, crop_type, stage, language)
            
            return {
                'status': 'success',
                'message': 'Comprehensive crop advisory sent',
                'components': {
                    'advisory_text': text_result,
                    'weather_guidance': weather_guidance if weather_info else None,
                    'activities': activities_result,
                    'video': video_result
                }
            }
            
        except Exception as e:
            logging.error(f"Crop advisory error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def send_market_price_update(self, farmer_phone: str, price_data: Dict[str, Any],
                                language: str = 'nepali') -> Dict[str, Any]:
        """Send market price updates with trend analysis"""
        
        try:
            # Format price message with trends
            price_message = self._format_market_prices(price_data, language)
            
            # Send main price update
            text_result = self._send_text_message(farmer_phone, price_message)
            
            # Send price trend chart if available
            chart_result = None
            if price_data.get('trend_chart_path'):
                chart_result = self._send_image_message(
                    farmer_phone,
                    price_data['trend_chart_path'],
                    caption=self._get_chart_caption(language)
                )
            
            # Send selling recommendations
            if price_data.get('selling_recommendation'):
                recommendation = self._send_selling_recommendation(
                    farmer_phone, price_data['selling_recommendation'], language
                )
            
            return {
                'status': 'success',
                'components': {
                    'price_text': text_result,
                    'trend_chart': chart_result,
                    'recommendation': recommendation if price_data.get('selling_recommendation') else None
                }
            }
            
        except Exception as e:
            logging.error(f"Market price update error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def create_farmer_group(self, group_name: str, district: str, crop_focus: List[str],
                           admin_phone: str, member_phones: List[str]) -> Dict[str, Any]:
        """Create farmer community group for knowledge sharing"""
        
        try:
            group_id = f"group_{len(self.farmer_groups) + 1:04d}_{district.lower()}"
            
            new_group = FarmerGroup(
                group_id=group_id,
                group_name=group_name,
                district=district,
                crop_focus=crop_focus,
                members=member_phones,
                admin_phone=admin_phone,
                created_date=datetime.now(),
                active=True
            )
            
            self.farmer_groups[group_id] = new_group
            
            # Send welcome messages to all members
            welcome_results = []
            for phone in member_phones:
                welcome_msg = self._format_group_welcome_message(group_name, crop_focus, 'nepali')
                result = self._send_text_message(phone, welcome_msg)
                welcome_results.append({'phone': phone, 'result': result})
            
            # Send admin instructions
            admin_instructions = self._format_admin_instructions(group_name, 'nepali')
            admin_result = self._send_text_message(admin_phone, admin_instructions)
            
            # Save groups
            self._save_farmer_groups()
            
            return {
                'status': 'success',
                'group_id': group_id,
                'group_name': group_name,
                'members_count': len(member_phones),
                'welcome_messages': welcome_results,
                'admin_setup': admin_result,
                'features': [
                    'Daily crop tips sharing',
                    'Weather alerts for group area',
                    'Market price discussions',
                    'Expert Q&A sessions',
                    'Success story sharing',
                    'Group farming activities coordination'
                ]
            }
            
        except Exception as e:
            logging.error(f"Group creation error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def send_group_broadcast(self, group_id: str, message_content: Dict[str, Any],
                           language: str = 'nepali') -> Dict[str, Any]:
        """Send broadcast message to farmer group"""
        
        try:
            group = self.farmer_groups.get(group_id)
            if not group:
                return {'status': 'error', 'message': 'Group not found'}
            
            message_type = message_content.get('type', 'text')
            
            broadcast_results = []
            
            for member_phone in group.members:
                try:
                    if message_type == 'text':
                        result = self._send_text_message(member_phone, message_content['text'])
                    elif message_type == 'image':
                        result = self._send_image_message(
                            member_phone, 
                            message_content['image_path'],
                            caption=message_content.get('caption', '')
                        )
                    elif message_type == 'video':
                        result = self._send_video_message(
                            member_phone,
                            message_content['video_path'],
                            caption=message_content.get('caption', '')
                        )
                    elif message_type == 'document':
                        result = self._send_document_message(
                            member_phone,
                            message_content['document_path'],
                            filename=message_content.get('filename', 'document.pdf')
                        )
                    
                    broadcast_results.append({'phone': member_phone, 'status': 'sent', 'result': result})
                    
                except Exception as member_error:
                    broadcast_results.append({'phone': member_phone, 'status': 'failed', 'error': str(member_error)})
            
            # Log group broadcast
            self._log_group_activity(group_id, 'broadcast', {
                'message_type': message_type,
                'members_targeted': len(group.members),
                'successful_sends': len([r for r in broadcast_results if r['status'] == 'sent'])
            })
            
            return {
                'status': 'success',
                'group_id': group_id,
                'group_name': group.group_name,
                'broadcast_results': broadcast_results,
                'summary': {
                    'total_members': len(group.members),
                    'successful_sends': len([r for r in broadcast_results if r['status'] == 'sent']),
                    'failed_sends': len([r for r in broadcast_results if r['status'] == 'failed'])
                }
            }
            
        except Exception as e:
            logging.error(f"Group broadcast error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def handle_incoming_voice_message(self, voice_message_data: Dict[str, Any]) -> Dict[str, Any]:
        """Handle and process incoming voice messages from farmers"""
        
        try:
            farmer_phone = voice_message_data['from']
            voice_url = voice_message_data['audio']['link']
            
            # Download voice message
            voice_file_path = self._download_voice_message(voice_url, farmer_phone)
            
            # Convert voice to text (would use speech recognition API)
            transcription = self._transcribe_voice_message(voice_file_path)
            
            # Analyze content for farming queries
            query_analysis = self._analyze_voice_query(transcription)
            
            # Generate response based on query
            if query_analysis['category'] == 'disease_inquiry':
                response = self._generate_disease_response(query_analysis, farmer_phone)
            elif query_analysis['category'] == 'weather_inquiry':
                response = self._generate_weather_response(query_analysis, farmer_phone)
            elif query_analysis['category'] == 'market_inquiry':
                response = self._generate_market_response(query_analysis, farmer_phone)
            elif query_analysis['category'] == 'general_farming':
                response = self._generate_general_farming_response(query_analysis, farmer_phone)
            else:
                response = self._generate_default_response(farmer_phone)
            
            # Send response (text + optional voice response)
            response_result = self._send_text_message(farmer_phone, response['text'])
            
            # Send voice response in farmer's language
            if response.get('voice_response_path'):
                voice_result = self._send_audio_message(farmer_phone, response['voice_response_path'])
            
            return {
                'status': 'success',
                'farmer_phone': farmer_phone,
                'transcription': transcription,
                'query_analysis': query_analysis,
                'response_sent': response_result,
                'voice_response': voice_result if response.get('voice_response_path') else None
            }
            
        except Exception as e:
            logging.error(f"Voice message handling error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def send_location_based_advisory(self, farmer_location: Dict[str, Any],
                                   weather_data: Dict[str, Any], language: str = 'nepali') -> Dict[str, Any]:
        """Send location-specific farming advisory based on GPS coordinates"""
        
        try:
            # Get farmers in the vicinity
            nearby_farmers = self._get_farmers_by_location(farmer_location, radius_km=10)
            
            # Generate location-specific advisory
            advisory_content = self._generate_location_advisory(farmer_location, weather_data, language)
            
            # Send to all nearby farmers
            broadcast_results = []
            for farmer_phone in nearby_farmers:
                try:
                    # Send main advisory
                    text_result = self._send_text_message(farmer_phone, advisory_content['main_message'])
                    
                    # Send location map if available
                    if advisory_content.get('location_map_path'):
                        map_result = self._send_location_message(
                            farmer_phone,
                            farmer_location['latitude'],
                            farmer_location['longitude'],
                            name=advisory_content.get('location_name', 'Advisory Area'),
                            address=advisory_content.get('location_address', '')
                        )
                    
                    broadcast_results.append({
                        'farmer_phone': farmer_phone,
                        'status': 'sent',
                        'components': ['text', 'location']
                    })
                    
                except Exception as farmer_error:
                    broadcast_results.append({
                        'farmer_phone': farmer_phone,
                        'status': 'failed',
                        'error': str(farmer_error)
                    })
            
            return {
                'status': 'success',
                'location': farmer_location,
                'farmers_reached': len([r for r in broadcast_results if r['status'] == 'sent']),
                'advisory_type': advisory_content['advisory_type'],
                'broadcast_results': broadcast_results
            }
            
        except Exception as e:
            logging.error(f"Location-based advisory error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    # Helper methods for message formatting and processing
    
    def _format_disease_alert_message(self, disease: str, confidence: float, severity: float,
                                    cost_benefit: Dict[str, Any], language: str) -> str:
        """Format comprehensive disease alert message"""
        
        templates = {
            'nepali': """
🚨 *बाली रोग पत्ता लाग्यो* 🚨

🔍 रोगको नाम: *{disease}*
📊 विश्वसनीयता: {confidence:.1%}
⚡ गम्भीरता: {severity:.0f}/100

💰 *आर्थिक प्रभाव:*
• उत्पादन हानि: {yield_loss}%
• सम्भावित नोक्सान: रु. {potential_loss:,.0f}
• उपचार लागत: रु. {treatment_cost:,.0f}

⚠️ *तुरुन्त गर्नुपर्ने कामहरू:*
1️⃣ बिरामी भागहरू हटाउनुहोस्
2️⃣ सिफारिस गरिएको दवाइ छर्कनुहोस्
3️⃣ अन्य बालीमा फैलिन नदिनुहोस्

📱 थप सहायताको लागि: *#help* टाइप गर्नुहोस्
🌾 AgriSathi - तपाईंको खेती साथी
            """,
            'english': """
🚨 *CROP DISEASE DETECTED* 🚨

🔍 Disease: *{disease}*
📊 Confidence: {confidence:.1%}
⚡ Severity: {severity:.0f}/100

💰 *Economic Impact:*
• Yield Loss: {yield_loss}%
• Potential Loss: NPR {potential_loss:,.0f}
• Treatment Cost: NPR {treatment_cost:,.0f}

⚠️ *Immediate Actions:*
1️⃣ Remove affected plant parts
2️⃣ Apply recommended treatment
3️⃣ Prevent spread to other crops

📱 For more help: Type *#help*
🌾 AgriSathi - Your Farming Companion
            """
        }
        
        template = templates.get(language, templates['nepali'])
        
        # Extract values from cost_benefit analysis
        yield_loss = cost_benefit.get('expected_loss_without_treatment', 20) if cost_benefit else 20
        potential_loss = cost_benefit.get('crop_value_per_hectare', 100000) * (yield_loss / 100) if cost_benefit else 20000
        treatment_cost = cost_benefit.get('recommended_treatment', {}).get('total_cost_per_hectare', 5000) if cost_benefit else 5000
        
        return template.format(
            disease=disease.replace('___', ' - ').replace('_', ' ').title(),
            confidence=confidence,
            severity=severity,
            yield_loss=yield_loss,
            potential_loss=potential_loss,
            treatment_cost=treatment_cost
        )
    
    def _format_crop_advisory(self, advisory_data: Dict[str, Any], language: str) -> str:
        """Format comprehensive crop advisory message"""
        
        crop_type = advisory_data.get('crop_type', 'सामान्य बाली')
        stage = advisory_data.get('crop_stage', 'unknown')
        activities = advisory_data.get('pending_activities', [])
        weather_info = advisory_data.get('weather_forecast', {})
        
        templates = {
            'nepali': """
🌾 *दैनिक कृषि सल्लाह* 🌾

📅 मिति: {date}
🌱 बाली: *{crop_type}*
📈 चरण: {stage}

⛅ *मौसम पूर्वानुमान:*
• तापक्रम: {temp_min}-{temp_max}°C
• वर्षाको सम्भावना: {rain_chance}%
• आर्द्रता: {humidity}%

📋 *आजका कामहरू:*
{activities_list}

💡 *सुझावहरू:*
{recommendations}

🌾 सफल खेतीको लागि AgriSathi सँग रहनुहोस्!
            """,
            'english': """
🌾 *Daily Crop Advisory* 🌾

📅 Date: {date}
🌱 Crop: *{crop_type}*
📈 Stage: {stage}

⛅ *Weather Forecast:*
• Temperature: {temp_min}-{temp_max}°C
• Rain Chance: {rain_chance}%
• Humidity: {humidity}%

📋 *Today's Activities:*
{activities_list}

💡 *Recommendations:*
{recommendations}

🌾 Stay with AgriSathi for successful farming!
            """
        }
        
        template = templates.get(language, templates['nepali'])
        
        # Format activities list
        activities_list = ""
        for i, activity in enumerate(activities[:5], 1):  # Top 5 activities
            activities_list += f"{i}. {activity.get('title', activity.get('activity_type', 'Unknown'))}\n"
        
        if not activities_list:
            activities_list = "कुनै विशेष काम छैन" if language == 'nepali' else "No specific activities today"
        
        # Format recommendations
        recommendations = advisory_data.get('recommendations', [])
        recommendations_text = ""
        for rec in recommendations[:3]:  # Top 3 recommendations
            recommendations_text += f"• {rec}\n"
        
        if not recommendations_text:
            recommendations_text = "नियमित हेरचाह जारी राख्नुहोस्" if language == 'nepali' else "Continue regular care"
        
        return template.format(
            date=datetime.now().strftime('%Y-%m-%d'),
            crop_type=crop_type.title(),
            stage=stage.replace('_', ' ').title(),
            temp_min=weather_info.get('temp_min', 20),
            temp_max=weather_info.get('temp_max', 30),
            rain_chance=weather_info.get('rain_probability', 30),
            humidity=weather_info.get('humidity', 70),
            activities_list=activities_list.strip(),
            recommendations=recommendations_text.strip()
        )
    
    def _format_market_prices(self, price_data: Dict[str, Any], language: str) -> str:
        """Format market price update message"""
        
        templates = {
            'nepali': """
💰 *बजार मूल्य अपडेट* 💰

📅 मिति: {date}
📍 स्थान: {location}

💵 *आजको मूल्य:*
{price_list}

📈 *मूल्य प्रवृत्ति:*
{trend_info}

🔮 *भविष्यको पूर्वानुमान:*
{forecast}

💡 *सिफारिस:*
{recommendation}

📱 बेच्न चाहनुहुन्छ? *#sell* टाइप गर्नुहोस्
            """,
            'english': """
💰 *Market Price Update* 💰

📅 Date: {date}
📍 Location: {location}

💵 *Today's Prices:*
{price_list}

📈 *Price Trend:*
{trend_info}

🔮 *Future Forecast:*
{forecast}

💡 *Recommendation:*
{recommendation}

📱 Want to sell? Type *#sell*
            """
        }
        
        template = templates.get(language, templates['nepali'])
        
        # Format price list
        prices = price_data.get('prices', {})
        price_list = ""
        for crop, price in prices.items():
            trend_icon = "📈" if price.get('trend', 'stable') == 'increasing' else "📉" if price.get('trend') == 'decreasing' else "➡️"
            price_list += f"{trend_icon} {crop.title()}: रु. {price.get('price', price if isinstance(price, (int, float)) else 0)}/क्विन्टल\n"
        
        # Format trend info
        trend_info = price_data.get('overall_trend', 'Stable market conditions')
        
        # Format forecast
        forecast = price_data.get('forecast_7_days', 'Prices expected to remain stable')
        
        # Format recommendation
        recommendation = price_data.get('selling_recommendation', 'Monitor market for best selling time')
        
        return template.format(
            date=datetime.now().strftime('%Y-%m-%d'),
            location=price_data.get('location', 'गण्डकी प्रदेश'),
            price_list=price_list.strip(),
            trend_info=trend_info,
            forecast=forecast,
            recommendation=recommendation
        )
    
    def _send_text_message(self, phone: str, message: str) -> Dict[str, Any]:
        """Send WhatsApp text message"""
        
        if not self.config.get('active', False):
            return {'status': 'error', 'message': 'WhatsApp not configured'}
        
        try:
            url = f"{self.config['base_url']}/{self.config['phone_number_id']}/messages"
            
            payload = {
                'messaging_product': 'whatsapp',
                'to': phone,
                'type': 'text',
                'text': {'body': message}
            }
            
            response = requests.post(url, json=payload, headers=self.headers)
            
            if response.status_code == 200:
                result = response.json()
                self._log_message(phone, 'text', {'message': message[:100] + '...' if len(message) > 100 else message})
                return {'status': 'sent', 'message_id': result.get('messages', [{}])[0].get('id')}
            else:
                raise Exception(f"WhatsApp API error: {response.status_code} - {response.text}")
                
        except Exception as e:
            logging.error(f"Text message error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def _send_image_message(self, phone: str, image_path: str, caption: str = "") -> Dict[str, Any]:
        """Send WhatsApp image message"""
        
        try:
            # Upload image first
            media_id = self._upload_media(image_path, 'image')
            
            if not media_id:
                return {'status': 'error', 'message': 'Failed to upload image'}
            
            url = f"{self.config['base_url']}/{self.config['phone_number_id']}/messages"
            
            payload = {
                'messaging_product': 'whatsapp',
                'to': phone,
                'type': 'image',
                'image': {
                    'id': media_id,
                    'caption': caption
                }
            }
            
            response = requests.post(url, json=payload, headers=self.headers)
            
            if response.status_code == 200:
                result = response.json()
                self._log_message(phone, 'image', {'image_path': image_path, 'caption': caption})
                return {'status': 'sent', 'message_id': result.get('messages', [{}])[0].get('id')}
            else:
                raise Exception(f"WhatsApp API error: {response.status_code} - {response.text}")
                
        except Exception as e:
            logging.error(f"Image message error: {e}")
            return {'status': 'error', 'message': str(e)}
    
    def _upload_media(self, file_path: str, media_type: str) -> Optional[str]:
        """Upload media file to WhatsApp"""
        
        try:
            url = f"{self.config['base_url']}/{self.config['phone_number_id']}/media"
            
            # Determine MIME type
            mime_type, _ = mimetypes.guess_type(file_path)
            if not mime_type:
                mime_type = f"{media_type}/*"
            
            # Upload file
            with open(file_path, 'rb') as file:
                files = {'file': (os.path.basename(file_path), file, mime_type)}
                data = {
                    'messaging_product': 'whatsapp',
                    'type': media_type
                }
                
                headers = {'Authorization': self.headers['Authorization']}
                response = requests.post(url, data=data, files=files, headers=headers)
            
            if response.status_code == 200:
                result = response.json()
                return result.get('id')
            else:
                logging.error(f"Media upload failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            logging.error(f"Media upload error: {e}")
            return None
    
    def _load_config(self) -> Dict[str, Any]:
        """Load WhatsApp configuration"""
        config_file = self.config_dir / 'whatsapp_config.json'
        
        if config_file.exists():
            with open(config_file, 'r') as f:
                return json.load(f)
        else:
            return {'active': False}
    
    def _save_config(self, config: Dict[str, Any]):
        """Save WhatsApp configuration"""
        config_file = self.config_dir / 'whatsapp_config.json'
        
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
    
    def _load_message_templates(self) -> Dict[str, Any]:
        """Load message templates"""
        templates_file = self.config_dir / 'message_templates.json'
        
        if templates_file.exists():
            with open(templates_file, 'r') as f:
                return json.load(f)
        else:
            # Create default templates
            default_templates = {
                'welcome': {
                    'nepali': 'AgriSathi मा स्वागत छ! 🌾\nतपाईंको खेती यात्रामा हामी सधैं साथमा छौं।',
                    'english': 'Welcome to AgriSathi! 🌾\nWe are always with you in your farming journey.'
                },
                'disease_alert': {
                    'nepali': '⚠️ बाली रोग पत्ता लाग्यो। तुरुन्त कारबाही गर्नुहोस्।',
                    'english': '⚠️ Crop disease detected. Take immediate action.'
                }
            }
            
            with open(templates_file, 'w') as f:
                json.dump(default_templates, f, indent=2)
            
            return default_templates
    
    def _load_farmer_groups(self) -> Dict[str, FarmerGroup]:
        """Load farmer groups database"""
        groups_file = self.config_dir / 'farmer_groups.json'
        
        if groups_file.exists():
            with open(groups_file, 'r') as f:
                groups_data = json.load(f)
                
                # Convert to FarmerGroup objects
                groups = {}
                for group_id, data in groups_data.items():
                    group = FarmerGroup(
                        group_id=data['group_id'],
                        group_name=data['group_name'],
                        district=data['district'],
                        crop_focus=data['crop_focus'],
                        members=data['members'],
                        admin_phone=data['admin_phone'],
                        created_date=datetime.fromisoformat(data['created_date']),
                        active=data['active']
                    )
                    groups[group_id] = group
                
                return groups
        else:
            return {}
    
    def _save_farmer_groups(self):
        """Save farmer groups database"""
        groups_file = self.config_dir / 'farmer_groups.json'
        
        # Convert FarmerGroup objects to dictionaries
        groups_data = {}
        for group_id, group in self.farmer_groups.items():
            groups_data[group_id] = {
                'group_id': group.group_id,
                'group_name': group.group_name,
                'district': group.district,
                'crop_focus': group.crop_focus,
                'members': group.members,
                'admin_phone': group.admin_phone,
                'created_date': group.created_date.isoformat(),
                'active': group.active
            }
        
        with open(groups_file, 'w') as f:
            json.dump(groups_data, f, indent=2)
    
    def _log_message(self, phone: str, message_type: str, content: Any):
        """Log message for tracking"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'phone': phone,
            'type': message_type,
            'content': content,
            'status': 'sent'
        }
        
        self.message_history.append(log_entry)
        logging.info(f"Message sent to {phone}: {message_type}")
    
    def _fallback_to_sms(self, farmer_phone: str, detection_result: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Fallback to SMS when WhatsApp fails"""
        
        if SMS_SERVICE_AVAILABLE:
            try:
                sms_service = SMSService()
                
                # Create simple SMS message
                disease = detection_result['disease']
                confidence = detection_result.get('confidence', 0.0)
                
                sms_message = f"AgriSathi: {disease.replace('___', ' ')} detected ({confidence:.1%}). Take immediate action. Call support for details."
                
                result = sms_service.send_sms(farmer_phone, sms_message)
                
                return {
                    'status': 'fallback_sms',
                    'message': 'WhatsApp failed, SMS sent as backup',
                    'sms_result': result
                }
                
            except Exception as sms_error:
                return {
                    'status': 'error',
                    'message': f'Both WhatsApp and SMS failed: {str(sms_error)}'
                }
        else:
            return {
                'status': 'error',
                'message': 'WhatsApp failed and SMS service not available'
            }

# Global instance
enhanced_whatsapp_service = EnhancedWhatsAppService()

# Export for use in other modules
__all__ = [
    'EnhancedWhatsAppService',
    'WhatsAppMessage',
    'FarmerGroup',
    'enhanced_whatsapp_service'
]

if __name__ == "__main__":
    print("📱 Enhanced WhatsApp Service for AgriSathi")
    print("✨ Features: Rich media, Voice messages, Farmer groups, Location-based alerts")
    print("🌾 Empowering farmers with comprehensive communication tools")
