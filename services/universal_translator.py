from deep_translator import GoogleTranslator
from langdetect import detect
from flask import session

class UniversalTranslator:
    """Translates everything - text, lists, dictionaries"""
    
    def __init__(self):
        self.cache = {}
    
    def translate_text(self, text, target_lang='en'):
        """Translate any text"""
        if not text or target_lang == 'en':
            return text
        
        # Check cache
        cache_key = f"{text}_{target_lang}"
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        try:
            translator = GoogleTranslator(source='auto', target=target_lang)
            result = translator.translate(str(text))
            self.cache[cache_key] = result
            return result
        except:
            return text
    
    def translate_list(self, items, target_lang='en'):
        """Translate a list of items"""
        if target_lang == 'en':
            return items
        return [self.translate_text(item, target_lang) for item in items]
    
    def translate_dict(self, data, target_lang='en', keys_to_translate=None):
        """Translate dictionary values"""
        if target_lang == 'en':
            return data
        
        translated = {}
        for key, value in data.items():
            if keys_to_translate and key not in keys_to_translate:
                translated[key] = value
            elif isinstance(value, str):
                translated[key] = self.translate_text(value, target_lang)
            elif isinstance(value, list):
                translated[key] = self.translate_list(value, target_lang)
            elif isinstance(value, dict):
                translated[key] = self.translate_dict(value, target_lang)
            else:
                translated[key] = value
        return translated
    
    def get_current_language(self):
        """Get current language from session"""
        return session.get('language', 'en')
    
    def auto_translate(self, content):
        """Auto-translate based on current language"""
        lang = self.get_current_language()
        if lang == 'en':
            return content
        
        if isinstance(content, str):
            return self.translate_text(content, lang)
        elif isinstance(content, list):
            return self.translate_list(content, lang)
        elif isinstance(content, dict):
            return self.translate_dict(content, lang)
        return content

# Global translator instance
universal_translator = UniversalTranslator()
