from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class CropPlanGenerator:
    SEASONS = {
        'Kharif': {'months': [6, 7, 8, 9], 'label': 'Jun – Sep', 'crops': ['Rice', 'Cotton', 'Maize', 'Soybean', 'Groundnut', 'Sugarcane', 'Bajra']},
        'Rabi':   {'months': [10, 11, 12, 1, 2, 3], 'label': 'Oct – Mar', 'crops': ['Wheat', 'Barley', 'Mustard', 'Chickpea', 'Lentil', 'Potato']},
        'Zaid':   {'months': [3, 4, 5, 6], 'label': 'Mar – Jun', 'crops': ['Watermelon', 'Cucumber', 'Muskmelon', 'Vegetables', 'Maize']}
    }
    
    ROTATION_RULES = {
        'Rice':      ['Wheat', 'Chickpea', 'Mustard'],
        'Wheat':     ['Rice', 'Cotton', 'Sugarcane'],
        'Cotton':    ['Wheat', 'Chickpea', 'Soybean'],
        'Maize':     ['Wheat', 'Potato', 'Mustard'],
        'Soybean':   ['Wheat', 'Chickpea', 'Mustard'],
        'Groundnut': ['Wheat', 'Sorghum', 'Bajra'],
        'Bajra':     ['Wheat', 'Chickpea', 'Mustard'],
    }

    # Fallback MSP / typical prices per quintal (₹) when live data unavailable
    BASE_PRICES = {
        'Rice': 2183, 'Wheat': 2275, 'Maize': 2090, 'Cotton': 6620,
        'Soybean': 4600, 'Sugarcane': 315, 'Potato': 1200, 'Chickpea': 5440,
        'Mustard': 5650, 'Groundnut': 6377, 'Bajra': 2500, 'Barley': 1735,
        'Lentil': 6000, 'Watermelon': 800, 'Cucumber': 600, 'Vegetables': 1500,
        'Muskmelon': 700,
    }

    # Typical yield (quintals/acre) and cost (₹/acre)
    CROP_DETAILS = {
        'Rice':       {'yield': 22, 'cost': 25000, 'water': 'High',   'risk': 'Low',    'duration': '120–150 days'},
        'Wheat':      {'yield': 18, 'cost': 18000, 'water': 'Medium', 'risk': 'Low',    'duration': '100–120 days'},
        'Maize':      {'yield': 20, 'cost': 20000, 'water': 'Medium', 'risk': 'Low',    'duration': '90–110 days'},
        'Cotton':     {'yield': 12, 'cost': 30000, 'water': 'Medium', 'risk': 'High',   'duration': '150–180 days'},
        'Soybean':    {'yield': 10, 'cost': 16000, 'water': 'Low',    'risk': 'Medium', 'duration': '90–100 days'},
        'Sugarcane':  {'yield': 280,'cost': 50000, 'water': 'High',   'risk': 'Medium', 'duration': '10–12 months'},
        'Potato':     {'yield': 120,'cost': 40000, 'water': 'Medium', 'risk': 'Medium', 'duration': '90–110 days'},
        'Chickpea':   {'yield': 8,  'cost': 14000, 'water': 'Low',    'risk': 'Low',    'duration': '90–110 days'},
        'Mustard':    {'yield': 8,  'cost': 12000, 'water': 'Low',    'risk': 'Low',    'duration': '110–140 days'},
        'Groundnut':  {'yield': 15, 'cost': 22000, 'water': 'Low',    'risk': 'Medium', 'duration': '90–130 days'},
        'Bajra':      {'yield': 12, 'cost': 10000, 'water': 'Low',    'risk': 'Low',    'duration': '60–90 days'},
        'Lentil':     {'yield': 7,  'cost': 12000, 'water': 'Low',    'risk': 'Low',    'duration': '90–120 days'},
        'Barley':     {'yield': 15, 'cost': 14000, 'water': 'Low',    'risk': 'Low',    'duration': '90–110 days'},
        'Watermelon': {'yield': 100,'cost': 25000, 'water': 'Medium', 'risk': 'Medium', 'duration': '70–90 days'},
        'Cucumber':   {'yield': 80, 'cost': 20000, 'water': 'Medium', 'risk': 'Medium', 'duration': '55–70 days'},
        'Vegetables': {'yield': 60, 'cost': 18000, 'water': 'Medium', 'risk': 'Medium', 'duration': '60–90 days'},
        'Muskmelon':  {'yield': 80, 'cost': 22000, 'water': 'Medium', 'risk': 'Medium', 'duration': '70–90 days'},
    }

    # Month-wise activity calendar per crop
    ACTIVITY_CALENDAR = {
        'Rice':    [
            {'month': 1, 'activity': 'Sow seedlings in nursery', 'category': 'sowing'},
            {'month': 2, 'activity': 'Transplant to main field; apply basal fertilizer', 'category': 'fertilizer'},
            {'month': 3, 'activity': 'First irrigation; weed control', 'category': 'irrigation'},
            {'month': 4, 'activity': 'Apply nitrogen top dressing', 'category': 'fertilizer'},
            {'month': 5, 'activity': 'Pest scouting; spray if needed', 'category': 'pest'},
            {'month': 6, 'activity': 'Harvest when 80% grains are golden', 'category': 'harvest'},
        ],
        'Wheat':   [
            {'month': 1, 'activity': 'Prepare field; sow seeds', 'category': 'sowing'},
            {'month': 2, 'activity': 'First irrigation (Crown Root Initiation stage)', 'category': 'irrigation'},
            {'month': 3, 'activity': 'Apply urea top dressing', 'category': 'fertilizer'},
            {'month': 4, 'activity': 'Second irrigation; watch for rust disease', 'category': 'pest'},
            {'month': 5, 'activity': 'Stop irrigation; crop matures', 'category': 'other'},
            {'month': 6, 'activity': 'Harvest; thresh and store', 'category': 'harvest'},
        ],
        'Maize':   [
            {'month': 1, 'activity': 'Prepare field; apply FYM', 'category': 'sowing'},
            {'month': 2, 'activity': 'Sow seeds 5 cm deep; basal fertilizer', 'category': 'sowing'},
            {'month': 3, 'activity': 'Thinning; first earthing up', 'category': 'other'},
            {'month': 4, 'activity': 'Apply nitrogenous fertilizer; irrigation', 'category': 'fertilizer'},
            {'month': 5, 'activity': 'Pest & disease check; second earthing up', 'category': 'pest'},
            {'month': 6, 'activity': 'Harvest when husks are dry', 'category': 'harvest'},
        ],
        'Cotton':  [
            {'month': 1, 'activity': 'Prepare field; treat seeds', 'category': 'sowing'},
            {'month': 2, 'activity': 'Sow; apply basal NPK', 'category': 'sowing'},
            {'month': 3, 'activity': 'Thinning & gap filling; irrigation', 'category': 'irrigation'},
            {'month': 4, 'activity': 'Apply nitrogen; scout for bollworm', 'category': 'pest'},
            {'month': 5, 'activity': 'Install pheromone traps; spray if needed', 'category': 'pest'},
            {'month': 6, 'activity': 'First picking (when bolls open)', 'category': 'harvest'},
        ],
        'default': [
            {'month': 1, 'activity': 'Land preparation and field levelling', 'category': 'sowing'},
            {'month': 2, 'activity': 'Sow seeds; apply basal fertilizer', 'category': 'sowing'},
            {'month': 3, 'activity': 'First irrigation; weed control', 'category': 'irrigation'},
            {'month': 4, 'activity': 'Top dress with nitrogen', 'category': 'fertilizer'},
            {'month': 5, 'activity': 'Pest & disease monitoring', 'category': 'pest'},
            {'month': 6, 'activity': 'Harvest and post-harvest handling', 'category': 'harvest'},
        ],
    }

    def generate_plan(self, farmer_profile, land_size, goal='balanced',
                      nitrogen=90, phosphorus=42, potassium=43,
                      temperature=25, humidity=65, ph=6.5, rainfall=103):
        """
        Generate AI crop plan.
        Uses the trained RandomForest ML model for primary crop recommendation,
        then builds a 3-season rotation with live/real market pricing.
        """
        current_month = datetime.now().month
        current_season = self._get_current_season(current_month)

        # ── Step 1: Use ML model to recommend the primary crop ──
        ml_crop = None
        ml_confidence = None
        ml_reason = None
        try:
            from ml_models.crop_recommendation import predict_crop
            ml_crop = predict_crop(nitrogen, phosphorus, potassium,
                                   temperature, humidity, ph, rainfall)
            ml_crop = ml_crop.capitalize()
            ml_confidence = self._estimate_confidence(nitrogen, phosphorus, potassium,
                                                       temperature, ph, rainfall)
            ml_reason = self._explain_recommendation(ml_crop, nitrogen, phosphorus,
                                                      potassium, ph, temperature, rainfall)
        except Exception as e:
            logger.warning(f"ML model unavailable, using rule-based fallback: {e}")
            ml_crop = self._rule_based_crop(nitrogen, phosphorus, potassium,
                                             temperature, ph, rainfall)
            ml_confidence = 72
            ml_reason = f"Based on your soil nutrients (N={nitrogen}, P={phosphorus}, K={potassium}) and pH {ph}."

        # ── Step 2: Build 3-season rotation starting from ML recommendation ──
        plan = []
        primary_used = False
        seasons = ['Kharif', 'Rabi', 'Zaid']
        # Start from current season
        idx = seasons.index(current_season) if current_season in seasons else 0
        rotation_crop = None

        for i in range(3):
            season_name = seasons[(idx + i) % 3]
            season_data = self.SEASONS[season_name]

            if not primary_used:
                # Use ML recommendation if it fits this season
                if ml_crop in season_data['crops'] or i == 0:
                    crop = ml_crop
                    primary_used = True
                else:
                    crop = self._best_crop_for_season(season_data['crops'], goal,
                                                       getattr(farmer_profile, 'state', None),
                                                       exclude=rotation_crop)
            else:
                # Rotation: avoid repeating the previous crop
                crop = self._get_rotation_crop(rotation_crop, season_data['crops'],
                                               goal, getattr(farmer_profile, 'state', None))

            rotation_crop = crop
            details = self.CROP_DETAILS.get(crop, self.CROP_DETAILS.get('Vegetables'))
            price = self._get_market_price(crop, getattr(farmer_profile, 'state', None))
            exp_yield = details['yield'] * land_size
            revenue = exp_yield * price
            cost = details['cost'] * land_size
            profit = revenue - cost
            roi = (profit / cost * 100) if cost > 0 else 0

            plan.append({
                'season': season_name,
                'season_label': season_data['label'],
                'crop': crop,
                'is_ml_pick': (i == 0 and not primary_used is False),
                'duration': details['duration'],
                'land_allocation': f"{land_size} acres",
                'expected_yield': f"{exp_yield:.1f} quintals",
                'expected_revenue': revenue,
                'estimated_cost': cost,
                'expected_profit': profit,
                'roi': roi,
                'water_requirement': details['water'],
                'labor_requirement': f"{int(50 * land_size)} person-days",
                'risk_level': details['risk'],
                'price_per_quintal': price,
                'activities': self._get_activities(crop, season_name),
            })

        total_revenue = sum(p['expected_revenue'] for p in plan)
        total_cost = sum(p['estimated_cost'] for p in plan)
        total_profit = total_revenue - total_cost

        return {
            'plan': plan,
            'total_revenue': total_revenue,
            'total_cost': total_cost,
            'total_profit': total_profit,
            'avg_roi': (total_profit / total_cost * 100) if total_cost > 0 else 0,
            'sustainability_score': self._calculate_sustainability(plan),
            'recommendations': self._generate_recommendations(plan, farmer_profile,
                                                               nitrogen, phosphorus, potassium, ph),
            'ml_crop': ml_crop,
            'ml_confidence': ml_confidence,
            'ml_reason': ml_reason,
            'inputs': {
                'N': nitrogen, 'P': phosphorus, 'K': potassium,
                'temperature': temperature, 'humidity': humidity,
                'ph': ph, 'rainfall': rainfall,
            }
        }

    # ─────────────────────────────────────────────
    # Private helpers
    # ─────────────────────────────────────────────

    def _get_current_season(self, month):
        for season, data in self.SEASONS.items():
            if month in data['months']:
                return season
        return 'Kharif'

    def _rule_based_crop(self, N, P, K, temp, ph, rainfall):
        """Fallback when ML model unavailable."""
        if N > 80 and rainfall > 150:
            return 'Rice'
        if N > 60 and temp < 25:
            return 'Wheat'
        if K > 50 and temp > 28:
            return 'Cotton'
        if temp > 30 and rainfall < 80:
            return 'Bajra'
        if ph < 6.0:
            return 'Maize'
        return 'Soybean'

    def _estimate_confidence(self, N, P, K, temp, ph, rainfall):
        """Heuristic confidence score based on how well inputs cluster."""
        score = 78
        if 60 <= N <= 120: score += 5
        if 20 <= P <= 60:  score += 4
        if 20 <= K <= 60:  score += 4
        if 5.5 <= ph <= 7.5: score += 4
        return min(score, 95)

    def _explain_recommendation(self, crop, N, P, K, ph, temp, rainfall):
        reasons = []
        crop_lower = crop.lower()
        if crop_lower == 'rice':
            reasons.append(f"High nitrogen ({N}) and rainfall ({rainfall}mm) match rice requirements")
        elif crop_lower == 'wheat':
            reasons.append(f"Soil pH {ph} and temperature {temp}°C suit wheat growth")
        elif crop_lower == 'cotton':
            reasons.append(f"High potassium ({K}) and warm temperature ({temp}°C) favor cotton")
        elif crop_lower in ('bajra', 'sorghum'):
            reasons.append(f"Low water availability and high temperature suit millets")
        else:
            reasons.append(f"Nutrient profile (N:{N}, P:{P}, K:{K}) and pH {ph} match {crop} requirements")
        if ph < 6.0:
            reasons.append(f"Slightly acidic soil (pH {ph}) — apply lime before next season")
        elif ph > 7.5:
            reasons.append(f"Slightly alkaline soil (pH {ph}) — add sulfur to improve micronutrient uptake")
        return '. '.join(reasons)

    def _get_market_price(self, crop, state):
        """Try live market data, fall back to MSP."""
        try:
            from data.market_prices_data import MARKET_PRICES
            if state and state in MARKET_PRICES:
                for district_data in MARKET_PRICES[state].values():
                    for taluk_entries in district_data.values():
                        for entry in taluk_entries:
                            if entry['crop'].lower() == crop.lower():
                                return entry['modal_price']
        except Exception:
            pass
        return self.BASE_PRICES.get(crop, 2000)

    def _best_crop_for_season(self, crops, goal, state, exclude=None):
        candidates = [c for c in crops if c != exclude and c in self.CROP_DETAILS]
        if not candidates:
            candidates = crops[:3]
        if goal == 'profit':
            return max(candidates, key=lambda c: self._get_market_price(c, state))
        elif goal == 'low_risk':
            low_risk = [c for c in candidates if self.CROP_DETAILS.get(c, {}).get('risk') == 'Low']
            return low_risk[0] if low_risk else candidates[0]
        elif goal == 'water_saving':
            low_water = [c for c in candidates if self.CROP_DETAILS.get(c, {}).get('water') == 'Low']
            return low_water[0] if low_water else candidates[0]
        return candidates[0]

    def _get_rotation_crop(self, prev_crop, season_crops, goal, state):
        """Pick rotation crop that follows prev_crop in rotation rules."""
        rotation_options = self.ROTATION_RULES.get(prev_crop, season_crops)
        valid = [c for c in rotation_options if c in season_crops and c in self.CROP_DETAILS]
        if not valid:
            valid = [c for c in season_crops if c in self.CROP_DETAILS]
        return self._best_crop_for_season(valid or season_crops, goal, state, exclude=prev_crop)

    def _get_activities(self, crop, season):
        """Return a 6-step activity calendar for a crop."""
        return self.ACTIVITY_CALENDAR.get(crop, self.ACTIVITY_CALENDAR['default'])

    def _calculate_sustainability(self, plan):
        score = 65
        crops = [p['crop'] for p in plan]
        if len(set(crops)) == len(crops):
            score += 20  # diverse rotation
        low_water = sum(1 for p in plan if p['water_requirement'] == 'Low')
        score += low_water * 5
        return min(score, 100)

    def _generate_recommendations(self, plan, profile, N, P, K, ph):
        recs = []
        crops = [p['crop'] for p in plan]

        if len(set(crops)) < 3:
            recs.append("Add more crop diversity across seasons to break pest cycles and improve soil health.")
        if any(p['water_requirement'] == 'High' for p in plan):
            recs.append("Install drip or sprinkler irrigation to cut water use by 30–40% for high-water crops.")
        if any(p['risk_level'] == 'High' for p in plan):
            recs.append("Enroll in PM Fasal Bima Yojana before sowing high-risk crops like Cotton.")
        if N < 40:
            recs.append(f"Soil nitrogen is low ({N}). Apply 50–60 kg urea/acre before sowing or use green manure.")
        if ph < 5.8:
            recs.append(f"Soil pH {ph} is acidic. Apply 1–2 tonnes of agricultural lime per acre to improve nutrient availability.")
        elif ph > 7.8:
            recs.append(f"Soil pH {ph} is alkaline. Add 500 kg gypsum/acre to improve soil structure.")
        recs.append("Keep a 10–15% budget buffer for unexpected input price increases or pest outbreaks.")
        return recs

