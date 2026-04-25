"""
Gemini AI Service for dynamic crop disease treatment recommendations.
Uses Google Gemini API (free tier: 1500 requests/day).
Falls back to hardcoded data if API is unavailable or rate-limited.
"""

from google import genai
from config import Config

# Configure Gemini client once at module load
try:
    _client = genai.Client(api_key=Config.GEMINI_API_KEY)
    GEMINI_AVAILABLE = True
except Exception:
    GEMINI_AVAILABLE = False
    _client = None

# Use gemini-2.5-flash — free tier, fast, up-to-date model
_MODEL = 'gemini-2.5-flash'

_LANG_NAMES = {
    'en': 'English',
    'hi': 'Hindi (Devanagari script)',
    'kn': 'Kannada (ಕನ್ನಡ script)',
    'ta': 'Tamil (தமிழ் script)',
    'te': 'Telugu (తెలుగు script)',
}


def get_ai_treatment(disease_name: str, confidence: float = 0.0, language: str = 'en') -> dict:
    """
    Get AI-generated treatment advice from Gemini for a detected disease.
    When language != 'en', the treatment and disease name are returned in that language.

    Returns:
        {
            'treatment': str,              # Treatment text (in requested language)
            'disease_translated': str,     # Disease name in requested language
            'source': 'ai' | 'db',
            'success': bool
        }
    """
    if not GEMINI_AVAILABLE or _client is None:
        return {'treatment': None, 'source': 'db', 'success': False, 'disease_translated': disease_name}

    lang_name = _LANG_NAMES.get(language, 'English')

    try:
        if language == 'en':
            lang_instruction = "Respond only in English."
            disease_line_part = ""
        else:
            lang_instruction = (
                f"IMPORTANT: Respond COMPLETELY in {lang_name}.\n"
                f"Every word must be in {lang_name} including:\n"
                f"- Medicine names: Write both English name AND {lang_name} common name if available\n"
                f"  Example: 'Mancozeb (ಮ್ಯಾಂಕೋಜೆಬ್)' or 'Copper Oxychloride (ತಾಮ್ರದ ಆಕ್ಸಿಕ್ಲೋರೈಡ್)'\n"
                f"- Dosage instructions completely in {lang_name}\n"
                f"- All advice and explanations in {lang_name}\n"
            )
            disease_line_part = (
                f"\n\nFirst line ONLY — translate the disease name to {lang_name} using this exact format:\n"
                f"DISEASE_NAME: <{lang_name} name for '{disease_name}'>\n"
                f"Then write the complete treatment advice in {lang_name}."
            )

        prompt = (
            f"You are an expert agricultural doctor for Indian farmers.\n"
            f"Disease detected: {disease_name}\n"
            f"Confidence: {confidence:.0f}%\n\n"
            f"{lang_instruction}{disease_line_part}\n\n"
            f"Provide treatment in plain text format:\n"
            f"- Medicine/Chemical: Write the English name followed by {lang_name} transliteration in parentheses\n"
            f"- Dosage: Complete instructions in {lang_name} (e.g., '2 ಗ್ರಾಂ ಪ್ರತಿ ಲೀಟರ್ ನೀರಿನಲ್ಲಿ')\n"
            f"- Application method in {lang_name}\n"
            f"- Cultural practices in {lang_name}\n"
            f"- Prevention tips in {lang_name}\n\n"
            f"Keep under 120 words. Use chemicals commonly available in Indian agricultural shops.\n"
            f"Remember: Write EVERYTHING in {lang_name}, including medicine transliterations."
        )

        response = _client.models.generate_content(model=_MODEL, contents=prompt)
        raw = response.text.strip() if response.text else ''

        disease_translated = disease_name
        treatment_text = raw

        # Parse out the translated disease name if present
        if language != 'en' and raw.upper().startswith('DISEASE_NAME:'):
            parts = raw.split('\n', 2)
            disease_translated = parts[0].split(':', 1)[1].strip()
            treatment_text = '\n'.join(parts[1:]).strip()

        if treatment_text:
            return {
                'treatment': treatment_text,
                'disease_translated': disease_translated,
                'source': 'ai',
                'success': True,
            }
        else:
            return {'treatment': None, 'source': 'db', 'success': False, 'disease_translated': disease_name}

    except Exception as e:
        print(f"[Gemini] API call failed ({type(e).__name__}): {e}")
        return {'treatment': None, 'source': 'db', 'success': False, 'disease_translated': disease_name}
