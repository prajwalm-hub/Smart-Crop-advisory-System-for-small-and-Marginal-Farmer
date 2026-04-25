from deep_translator import GoogleTranslator
from langdetect import detect

class TranslationService:
    def __init__(self):
        self.languages = {
            'en': 'English',
            'hi': 'Hindi',
            'kn': 'Kannada',
            'ta': 'Tamil',
            'te': 'Telugu'
        }
    
    def translate(self, text, target_lang='en'):
        """Translate text to target language"""
        if target_lang == 'en' or not text:
            return text
        try:
            translator = GoogleTranslator(source='auto', target=target_lang)
            return translator.translate(text)
        except:
            return text
    
    def detect_language(self, text):
        """Detect language of text"""
        try:
            return detect(text)
        except:
            return 'en'
