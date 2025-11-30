from twilio.rest import Client
import os
from typing import Dict, Any
import requests

class SMSService:
    """SMS and Voice service for farmer alerts"""
    
    def __init__(self):
        # Twilio configuration
        self.twilio_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.twilio_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')
        
        # Sparrow SMS configuration (Nepal-specific)
        self.sparrow_token = os.getenv('SPARROW_SMS_TOKEN')
        self.sparrow_from = os.getenv('SPARROW_SMS_FROM')
        
        # Initialize Twilio client
        if self.twilio_sid and self.twilio_token:
            self.twilio_client = Client(self.twilio_sid, self.twilio_token)
        else:
            self.twilio_client = None
            
        # Message templates in different languages
        self.templates = {
            'weather_alert': {
                'nepali': 'मौसम चेतावनी: {weather_info}। कृपया आवश्यक तयारी गर्नुहोस्।',
                'gurung': 'मौसम चेतावनी: {weather_info}',
                'magar': 'मौसम चेतावनी: {weather_info}'
            },
            'planting_reminder': {
                'nepali': 'रोप्ने समय: {crop} रोप्नको लागि उत्तम समय आएको छ। {calendar_info}',
                'gurung': 'रोप्ने समय: {crop} को लागि राम्रो समय',
                'magar': 'रोप्ने समय: {crop} रोप्ने समय'
            },
            'pest_alert': {
                'nepali': 'कीरा चेतावनी: {pest_info}। तुरुन्त उपचार गर्नुहोस्।',
                'gurung': 'कीरा चेतावनी: {pest_info}',
                'magar': 'कीरा चेतावनी: {pest_info}'
            },
            'irrigation_reminder': {
                'nepali': 'सिंचाइ सम्झना: आजको मौसम अनुसार {irrigation_advice}',
                'gurung': 'पानी दिने समय: {irrigation_advice}',
                'magar': 'सिंचाइ: {irrigation_advice}'
            }
        }
    
    def send_sms_twilio(self, phone_number: str, message: str) -> Dict[str, Any]:
        """Send SMS using Twilio service"""
        try:
            if not self.twilio_client:
                return {
                    'success': False,
                    'error': 'Twilio not configured',
                    'demo_mode': True
                }
            
            message = self.twilio_client.messages.create(
                body=message,
                from_=self.twilio_phone,
                to=phone_number
            )
            
            return {
                'success': True,
                'message_sid': message.sid,
                'status': message.status
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def send_sms_sparrow(self, phone_number: str, message: str) -> Dict[str, Any]:
        """Send SMS using Sparrow SMS (Nepal-specific service)"""
        try:
            if not self.sparrow_token:
                return {
                    'success': False,
                    'error': 'Sparrow SMS not configured',
                    'demo_mode': True
                }
            
            url = "http://api.sparrowsms.com/v2/sms/"
            headers = {
                'Authorization': f'Bearer {self.sparrow_token}',
                'Content-Type': 'application/json'
            }
            
            data = {
                'from': self.sparrow_from,
                'to': phone_number,
                'text': message
            }
            
            response = requests.post(url, json=data, headers=headers)
            
            if response.status_code == 200:
                return {
                    'success': True,
                    'response': response.json()
                }
            else:
                return {
                    'success': False,
                    'error': f'HTTP {response.status_code}: {response.text}'
                }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def send_voice_call(self, phone_number: str, message: str, language: str = 'nepali') -> Dict[str, Any]:
        """Send voice call using Twilio (Text-to-Speech)"""
        try:
            if not self.twilio_client:
                return {
                    'success': False,
                    'error': 'Voice service not configured',
                    'demo_mode': True
                }
            
            # TwiML for voice message
            twiml = f"""
            <Response>
                <Say voice="woman" language="ne-NP">{message}</Say>
            </Response>
            """
            
            call = self.twilio_client.calls.create(
                twiml=twiml,
                from_=self.twilio_phone,
                to=phone_number
            )
            
            return {
                'success': True,
                'call_sid': call.sid,
                'status': call.status
            }
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def format_message(self, template_type: str, language: str = 'nepali', **kwargs) -> str:
        """Format message template with provided data"""
        try:
            if template_type in self.templates:
                template = self.templates[template_type].get(language, 
                          self.templates[template_type].get('nepali', 'Message: {message}'))
                return template.format(**kwargs)
            
            return kwargs.get('message', 'AgriSathi सूचना')
        
        except Exception as e:
            return f"सूचना: {kwargs.get('message', 'जानकारी उपलब्ध छैन')}"
    
    def send_alert(self, phone_number: str, message: str, language: str = 'nepali', 
                   alert_type: str = 'general', use_voice: bool = False) -> Dict[str, Any]:
        """Main method to send alerts via SMS or voice"""
        try:
            # Format phone number (add country code if needed)
            if not phone_number.startswith('+'):
                phone_number = '+977' + phone_number  # Nepal country code
            
            # Choose service (prefer Sparrow SMS for Nepal, fallback to Twilio)
            if self.sparrow_token:
                result = self.send_sms_sparrow(phone_number, message)
            else:
                result = self.send_sms_twilio(phone_number, message)
            
            # If SMS fails and voice is requested, try voice call
            if not result['success'] and use_voice and self.twilio_client:
                voice_result = self.send_voice_call(phone_number, message, language)
                result.update({'voice_attempted': True, 'voice_result': voice_result})
            
            return result
        
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'demo_mode': True,
                'message': 'डेमो मोडमा SMS पठाइयो (वास्तवमा पठाइएको छैन)'
            }
    
    def send_bulk_alerts(self, farmer_list: list, message: str, 
                        language: str = 'nepali') -> Dict[str, Any]:
        """Send alerts to multiple farmers"""
        results = {
            'total': len(farmer_list),
            'success': 0,
            'failed': 0,
            'details': []
        }
        
        for farmer in farmer_list:
            phone = farmer.get('phone')
            farmer_lang = farmer.get('language', language)
            
            if phone:
                result = self.send_alert(phone, message, farmer_lang)
                
                if result['success']:
                    results['success'] += 1
                else:
                    results['failed'] += 1
                
                results['details'].append({
                    'farmer_id': farmer.get('id'),
                    'phone': phone,
                    'success': result['success'],
                    'error': result.get('error')
                })
        
        return results
    
    def create_weather_alert(self, weather_data: Dict, language: str = 'nepali') -> str:
        """Create weather alert message"""
        return self.format_message(
            'weather_alert',
            language,
            weather_info=weather_data.get('description', 'मौसम परिवर्तन')
        )
    
    def create_planting_alert(self, crop: str, calendar_info: str, 
                             language: str = 'nepali') -> str:
        """Create planting reminder message"""
        return self.format_message(
            'planting_reminder',
            language,
            crop=crop,
            calendar_info=calendar_info
        )
