import os
from dotenv import load_dotenv  # type: ignore

load_dotenv()

# Maps lang code → full language name for Gemini prompt instruction
LANG_NAMES = {
    'en': 'English',
    'hi': 'Hindi',
    'kn': 'Kannada',
    'ta': 'Tamil',
    'te': 'Telugu',
}

class FarmingChatbot:
    def __init__(self):
        # ── 1st priority: OpenAI ────────────────────────────────────────────
        self.api_key = os.getenv('OPENAI_API_KEY')
        self.client  = None
        if self.api_key:
            try:
                import httpx  # type: ignore
                from openai import OpenAI  # type: ignore
                # Pass explicit httpx.Client() to bypass the 'proxies' argument
                # crash that occurs when openai and httpx versions are mismatched
                self.client = OpenAI(
                    api_key=self.api_key,
                    http_client=httpx.Client()
                )
                print("[Chatbot] OpenAI client ready [OK]")
            except Exception as e:
                print(f"[Chatbot] OpenAI init failed: {e}")
                self.client = None

        # ── 2nd priority: Gemini ────────────────────────────────────────────
        self.gemini_client = None
        try:
            from config import Config
            from google import genai
            self.gemini_client = genai.Client(api_key=Config.GEMINI_API_KEY)
            print("[Chatbot] Gemini client ready [OK]")
        except Exception as e:
            print(f"[Chatbot] Gemini init failed: {e}")
    
    def get_response(self, question, language='en', history=None):
        lang_name = LANG_NAMES.get(language, 'English')

        if not question or len(question.strip()) < 2:
            return self._ai_or_fallback(
                {'answer': 'Please ask a farming question — I\'m here to help!', 'suggestions': ['How to grow rice?', 'Tomato disease cure', 'Best fertilizer']},
                language, lang_name
            )

        q = question.lower()

        # Greeting check — works for both English and native-script greetings
        greeting_words = ['hello', 'hi', 'hey', 'namaste', 'ನಮಸ್ಕಾರ', 'నమస్కారం', 'வணக்கம்', 'नमस्ते', 'हेलो']
        if any(word in q for word in greeting_words) and len(q.split()) <= 3:
            return self._ai_or_fallback(
                {'answer': 'Namaste! I\'m your KrishiMitra farming advisor. Ask me anything — crops, diseases, pests, fertilisers, irrigation, soil health, market prices, government schemes, or weather advice.', 'suggestions': ['How to grow rice?', 'Tomato blight treatment', 'PM-KISAN scheme']},
                language, lang_name
            )
        
        lang_instruction = (
            f"IMPORTANT: You MUST respond entirely in {lang_name}. "
            if language != 'en' else ""
        )

        # ── 1st: OpenAI GPT ────────────────────────────────────────────────
        if self.client:
            try:
                system_msg = (
                    f"You are KrishiMitra, an experienced Indian agricultural advisor who talks "
                    f"like a knowledgeable friend, not a textbook. Give practical, specific advice "
                    f"suited to Indian farming conditions — real quantities, timings, local variety "
                    f"names, and actionable steps. Keep answers focused and conversational. "
                    f"Do not use excessive bullet points for simple questions. "
                    f"Keep answers under 200 words. {lang_instruction}"
                )
                messages = [{"role": "system", "content": system_msg}]
                if history:
                    messages.extend(history[-6:])
                messages.append({"role": "user", "content": question})

                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=messages,
                    temperature=0.65,
                    max_tokens=600
                )
                answer_text = (response.choices[0].message.content or '').strip()
                if answer_text:
                    print("[Chatbot] Response from OpenAI [OK]")
                    return {'answer': answer_text, 'suggestions': self._generate_suggestions(q)}
            except Exception as e:
                print("[Chatbot] OpenAI failed: " + str(e)[:100] + " -- trying Gemini...")

        # ── 2nd: Gemini (fallback) ─────────────────────────────────────────
        if self.gemini_client:
            system_prompt = (
                f"You are KrishiMitra, an experienced Indian agricultural advisor who talks like a "
                f"knowledgeable friend, not a textbook. Give practical, specific advice suited to "
                f"Indian farming conditions — real quantities, timings, local variety names, and "
                f"actionable steps. Keep answers focused and conversational. Keep answers under 150 words. "
                f"{lang_instruction}"
            )
            history_text = ""
            if history:
                for turn in history[-4:]:
                    role = "Farmer" if turn.get("role") == "user" else "KrishiMitra"
                    history_text += f"{role}: {turn.get('content', '')}\n"
            full_prompt = f"{system_prompt}\n\n{history_text}Farmer: {question}\nKrishiMitra:"

            import time
            gemini_models = [
                'gemini-2.0-flash-lite',
                'gemini-flash-lite-latest',
                'gemini-2.0-flash',
                'gemini-2.5-flash',
            ]
            for i, model_name in enumerate(gemini_models):
                try:
                    response = self.gemini_client.models.generate_content(
                        model=model_name,
                        contents=full_prompt
                    )
                    answer_text = (response.text or '').strip()
                    if answer_text:
                        print("[Chatbot] Response from Gemini (" + model_name + ") [OK]")
                        return {'answer': answer_text, 'suggestions': self._generate_suggestions(q)}
                except Exception as e:
                    print(f"[Chatbot] {model_name} failed ({str(e)[:80]}), trying next...")
                    if i < len(gemini_models) - 1:
                        time.sleep(1)
                    continue

        # ── 3rd: Static keyword fallback (always works, translated) ────────
        print("[Chatbot] Both AI services failed -- using static fallback")
        return self._translate_response(self._get_fallback_answer(q), language)
    
    def _generate_suggestions(self, question):
        q = question.lower()
        if any(word in q for word in ['rice', 'paddy']):
            return ['Rice diseases', 'Rice varieties', 'Rice fertilizer schedule']
        elif any(word in q for word in ['wheat', 'gehu']):
            return ['Wheat rust control', 'Wheat irrigation', 'Best wheat varieties']
        elif any(word in q for word in ['tomato', 'tamatar']):
            return ['Tomato blight cure', 'Tomato staking', 'Hybrid varieties']
        elif any(word in q for word in ['potato', 'aloo']):
            return ['Potato late blight', 'Potato storage', 'Seed treatment']
        elif any(word in q for word in ['cotton', 'kapas']):
            return ['Bollworm control', 'Bt cotton benefits', 'Cotton picking']
        elif any(word in q for word in ['disease', 'infection', 'blight', 'wilt']):
            return ['Organic treatment', 'Prevention tips', 'Fungicide spray']
        elif any(word in q for word in ['pest', 'insect', 'aphid', 'whitefly']):
            return ['Organic pest control', 'Natural predators', 'Pesticide options']
        elif any(word in q for word in ['fertilizer', 'urea', 'dap', 'npk']):
            return ['Organic fertilizers', 'Soil testing', 'Application method']
        elif any(word in q for word in ['price', 'market', 'msp']):
            return ['MSP rates 2024', 'e-NAM portal', 'Selling tips']
        elif any(word in q for word in ['scheme', 'subsidy', 'pm-kisan']):
            return ['PM-KISAN registration', 'Crop insurance', 'KCC loan']
        else:
            return ['More details', 'Related info', 'Ask another question']
    
    def _translate_response(self, response, language):
        """Translate a static fallback response — only used when AI is unavailable."""
        if language == 'en' or not language:
            return response

        lang_codes = {'hi': 'hi', 'kn': 'kn', 'ta': 'ta', 'te': 'te'}
        target_lang = lang_codes.get(language, 'en')
        if target_lang == 'en':
            return response

        try:
            from deep_translator import GoogleTranslator  # type: ignore
            answer = response.get('answer', '')
            emoji = ''
            if answer and answer[0] in ['🌾', '🐛', '🦠', '💧', '🌿', '💰', '☁️', '🏛️', '🙏', '❌', '🌞', '❄️', '🌧️']:
                emoji = answer[0] + ' '
                answer = answer[2:].strip()

            translator = GoogleTranslator(source='auto', target=target_lang)
            translated = translator.translate(answer)
            if not translated:          # GoogleTranslator can return None
                return response
            return {
                'answer': emoji + translated,
                'suggestions': response.get('suggestions', [])
            }
        except Exception as e:
            print(f"[Chatbot] Translation error: {e}")
            return response

    def _ai_or_fallback(self, static_response, language, lang_name):
        """For simple canned responses (greetings, short errors) — translate if needed."""
        return self._translate_response(static_response, language)
    
    def _get_fallback_answer(self, q):
        # ── Keyword sets covering English + Kannada + Hindi + Tamil + Telugu ──
        summer_kw   = ['summer','zaid','hot','april','may','june','march',
                       'ಬೇಸಿಗೆ','ಗ್ರೀಷ್ಮ',           # Kannada
                       'गर्मी','गर्म','ग्रीष्म',        # Hindi
                       'கோடை',                          # Tamil
                       'వేసవి','వేడి']                  # Telugu
        winter_kw   = ['winter','rabi','cold','november','december','january',
                       'ಚಳಿ','ಚಳಿಗಾಲ','ರಬಿ',
                       'सर्दी','रबी','ठंड',
                       'குளிர்','ரபி',
                       'చలి','రబీ']
        kharif_kw   = ['kharif','monsoon','rainy','july','august','september',
                       'ಮುಂಗಾರು','ಖರೀಫ್',
                       'मानसून','खरीफ',
                       'கரீஃப்','பருவமழை',
                       'ఖరీఫ్','వర్షాకాలం']
        rice_kw     = ['rice','paddy','ಭತ್ತ','ಅಕ್ಕಿ','चावल','धान','அரிசி','நெல்','వరి','ధాన్యం']
        wheat_kw    = ['wheat','ಗೋಧಿ','गेहूं','கோதுமை','గోధుమ']
        tomato_kw   = ['tomato','ಟೊಮೆಟೊ','टमाटर','தக்காளி','టమోటా']
        disease_kw  = ['disease','blight','ರೋಗ','ಕಾಯಿಲೆ','रोग','बीमारी','நோய்','వ్యాధి']
        pest_kw     = ['pest','insect','aphid','ಕೀಟ','कीट','பூச்சி','పురుగు']
        fert_kw     = ['fertilizer','urea','dap','npk','ಗೊಬ್ಬರ','खाद','उर्वरक','உரம்','ఎరువు']
        crop_kw     = ['crop','grow','plant','season','cultivat','sow','what',
                       'ಬೆಳೆ','ಬೆಳೆಯಲು','ಏನು',
                       'फसल','उगाना','क्या',
                       'பயிர்','வளர்','என்ன',
                       'పంట','పెంచడం','ఏమి']

        if any(w in q for w in rice_kw):
            return {'answer': '🌾 Rice: Plant June-July (Kharif). Transplant 20-25 day seedlings at 20x15cm. Apply 100kg urea + 50kg DAP + 30kg MOP/acre in 3 splits. Maintain 2-3\" water. Harvest 120-150 days. Yield: 25-30 quintals/acre. Varieties: Swarna, IR64, Samba Mahsuri.', 'suggestions': ['Rice diseases', 'Rice pests', 'Fertilizer schedule']}
        elif any(w in q for w in wheat_kw):
            return {'answer': '🌾 Wheat: Plant Nov-Dec. Sow 100kg seeds/acre at 20cm spacing. Apply 130kg urea + 60kg DAP + 30kg MOP/acre. Irrigate 5-6 times. Harvest 120-150 days. Yield: 20-25 quintals/acre. Varieties: HD2967, PBW343.', 'suggestions': ['Wheat rust', 'Irrigation', 'Varieties']}
        elif any(w in q for w in tomato_kw):
            return {'answer': '🍅 Tomato: Plant Oct-Nov. Transplant at 60x45cm. Apply 80kg urea + 100kg DAP + 50kg MOP/acre. Stake plants. Drip irrigation ideal. Harvest 60-80 days. Yield: 200-300 quintals/acre. Varieties: Pusa Ruby, Arka Vikas.', 'suggestions': ['Blight control', 'Staking', 'Varieties']}
        elif any(w in q for w in disease_kw):
            return {'answer': '🦠 Common Diseases: Spray Mancozeb (2.5g/L) or Copper Oxychloride (3g/L) for blight. Use resistant varieties. Crop rotation. Remove infected plants. Spray at first sign. Repeat every 10 days.', 'suggestions': ['Fungicides', 'Prevention', 'Organic treatment']}
        elif any(w in q for w in pest_kw):
            return {'answer': '🐛 Pest Control: Spray Neem oil (5ml/L) or Imidacloprid (0.3ml/L). Use sticky traps. Hand picking. Introduce natural predators. Check plants daily. Spray early morning.', 'suggestions': ['Organic control', 'Pesticides', 'Prevention']}
        elif any(w in q for w in fert_kw):
            return {'answer': '🌿 Fertilizers: Urea (46% N) for leaf growth. DAP (18-46-0) for roots. NPK for balanced nutrition. Apply in splits. Mix with soil. Water after application. Dose: 100-130kg urea/acre for cereals.', 'suggestions': ['Application method', 'Timing', 'Organic options']}
        elif any(w in q for w in summer_kw):
            return {'answer': '🌞 Summer (Zaid) Crops: Watermelon, Muskmelon, Cucumber, Bitter gourd, Bottle gourd, Moong dal, Urad, Sesame, Sunflower, Maize. Sow Feb-March. Use drip irrigation, mulching to retain moisture. Short-duration varieties preferred. Harvest May-June.', 'suggestions': ['Watermelon farming', 'Moong cultivation', 'Irrigation tips']}
        elif any(w in q for w in winter_kw):
            return {'answer': '❄️ Winter (Rabi) Crops: Wheat, Mustard, Gram/Chickpea, Lentil, Peas, Potato, Onion, Garlic, Barley. Sow Oct-Nov. Cool climate needed. Irrigate 4-6 times. Harvest Feb-April.', 'suggestions': ['Wheat growing', 'Mustard cultivation', 'Potato farming']}
        elif any(w in q for w in kharif_kw):
            return {'answer': '🌧️ Kharif (Monsoon) Crops: Rice, Maize, Cotton, Sugarcane, Soybean, Groundnut, Jowar, Bajra, Turmeric, Ginger. Sow June-July with onset of monsoon. Harvest Sep-Oct.', 'suggestions': ['Rice cultivation', 'Cotton growing', 'Soybean tips']}
        elif any(w in q for w in crop_kw):
            return {'answer': '🌾 India has 3 main crop seasons:\n• Kharif (Monsoon, Jun-Sep): Rice, Maize, Cotton, Soybean\n• Rabi (Winter, Oct-Mar): Wheat, Mustard, Gram, Potato\n• Zaid (Summer, Mar-Jun): Watermelon, Cucumber, Moong\nTell me your season or month for specific advice!', 'suggestions': ['Summer crops', 'Winter crops', 'Monsoon crops']}
        else:
            return {'answer': '🌾 I can help with crops, diseases, pests, fertilizers, irrigation, market prices, and government schemes. Try asking: "What crops grow in summer?" or "How to grow tomatoes?"', 'suggestions': ['Summer crops', 'How to grow rice?', 'Disease treatment']}


def get_chatbot_response(message, language='en', history=None):
    if not message or not message.strip():
        return {'answer': 'Please ask a farming question!', 'suggestions': ['How to grow rice?', 'Disease treatment', 'Fertilizer guide']}
    
    chatbot = FarmingChatbot()
    return chatbot.get_response(message, language, history=history)
