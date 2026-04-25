import os
from dotenv import load_dotenv

load_dotenv()

class SMSAlertService:
    def __init__(self):
        self.twilio_sid = os.getenv('TWILIO_ACCOUNT_SID')
        self.twilio_token = os.getenv('TWILIO_AUTH_TOKEN')
        self.twilio_phone = os.getenv('TWILIO_PHONE_NUMBER')
        self.client = None
        
        if self.twilio_sid and self.twilio_token and self.twilio_phone:
            try:
                from twilio.rest import Client  # type: ignore
                self.client = Client(self.twilio_sid, self.twilio_token)
            except:
                pass
    
    def send_sms(self, to_phone, message):
        """Send SMS to farmer"""
        if not self.client:
            print(f"SMS (simulated) to {to_phone}: {message}")
            return {'success': False, 'message': 'Twilio not configured'}
        
        try:
            msg = self.client.messages.create(
                body=message,
                from_=self.twilio_phone,
                to=to_phone
            )
            return {'success': True, 'sid': msg.sid}
        except Exception as e:
            print(f"SMS Error: {e}")
            return {'success': False, 'message': str(e)}
    
    def send_weather_alert(self, phone, location, alert_type, details):
        """Send weather alert SMS"""
        messages = {
            'rain': f"⛈️ WEATHER ALERT: Heavy rain expected in {location}. {details}",
            'heat': f"🌡️ HEAT ALERT: High temperature expected in {location}. {details}",
            'wind': f"💨 WIND ALERT: Strong winds expected in {location}. {details}"
        }
        message = messages.get(alert_type, f"Weather alert for {location}: {details}")
        return self.send_sms(phone, message)
    
    def send_price_alert(self, phone, crop, price_change, current_price):
        """Send market price alert SMS"""
        if price_change > 0:
            message = f"📈 PRICE ALERT: {crop} price UP {price_change:.1f}% to ₹{current_price}/quintal. Good time to sell!"
        else:
            message = f"📉 PRICE ALERT: {crop} price DOWN {abs(price_change):.1f}% to ₹{current_price}/quintal."
        return self.send_sms(phone, message)
    
    def send_harvest_reminder(self, phone, crop, days):
        """Send harvest reminder SMS"""
        message = f"🌾 HARVEST REMINDER: Your {crop} crop is ready for harvest in {days} days. Prepare equipment and labor."
        return self.send_sms(phone, message)
    
    def send_pest_alert(self, phone, pest_name, location):
        """Send pest outbreak alert SMS"""
        message = f"🐛 PEST ALERT: {pest_name} outbreak reported in {location}. Take immediate preventive action. Check app for details."
        return self.send_sms(phone, message)
    
    def send_disease_alert(self, phone, disease, crop):
        """Send disease alert SMS"""
        message = f"🦠 DISEASE ALERT: {disease} detected in {crop}. Apply recommended treatment immediately. Check app for details."
        return self.send_sms(phone, message)
    
    def send_irrigation_reminder(self, phone, crop):
        """Send irrigation reminder SMS"""
        message = f"💧 IRRIGATION REMINDER: Time to water your {crop} crop. Optimal time: 6-8 AM or 4-6 PM."
        return self.send_sms(phone, message)
    
    def send_fertilizer_reminder(self, phone, crop, fertilizer_type):
        """Send fertilizer application reminder SMS"""
        message = f"🌿 FERTILIZER REMINDER: Apply {fertilizer_type} to your {crop} crop today for optimal growth."
        return self.send_sms(phone, message)
    
    def send_scheme_notification(self, phone, scheme_name):
        """Send government scheme notification SMS"""
        message = f"🏛️ NEW SCHEME: {scheme_name} is now available. Check app for eligibility and application details."
        return self.send_sms(phone, message)

def send_alert_sms(phone, alert_type, **kwargs):
    """Helper function to send SMS alerts"""
    service = SMSAlertService()
    
    if alert_type == 'weather':
        return service.send_weather_alert(phone, kwargs.get('location'), kwargs.get('type'), kwargs.get('details'))
    elif alert_type == 'price':
        return service.send_price_alert(phone, kwargs.get('crop'), kwargs.get('change'), kwargs.get('price'))
    elif alert_type == 'harvest':
        return service.send_harvest_reminder(phone, kwargs.get('crop'), kwargs.get('days'))
    elif alert_type == 'pest':
        return service.send_pest_alert(phone, kwargs.get('pest'), kwargs.get('location'))
    elif alert_type == 'disease':
        return service.send_disease_alert(phone, kwargs.get('disease'), kwargs.get('crop'))
    elif alert_type == 'irrigation':
        return service.send_irrigation_reminder(phone, kwargs.get('crop'))
    elif alert_type == 'fertilizer':
        return service.send_fertilizer_reminder(phone, kwargs.get('crop'), kwargs.get('fertilizer'))
    elif alert_type == 'scheme':
        return service.send_scheme_notification(phone, kwargs.get('scheme'))
    else:
        return service.send_sms(phone, kwargs.get('message', 'Alert from Smart Crop Advisory'))
