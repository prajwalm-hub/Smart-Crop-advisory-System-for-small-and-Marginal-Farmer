"""
Comprehensive Market Price Data for Indian Crops
Organized by State -> District -> Taluk
"""

MARKET_PRICES = {
    "Karnataka": {
        "Bangalore Urban": {
            "Bangalore North": [
                {"crop": "Rice", "variety": "Basmati", "min_price": 2800, "max_price": 3200, "modal_price": 3000, "unit": "quintal"},
                {"crop": "Rice", "variety": "Sona Masuri", "min_price": 2400, "max_price": 2800, "modal_price": 2600, "unit": "quintal"},
                {"crop": "Wheat", "variety": "Lokwan", "min_price": 2200, "max_price": 2500, "modal_price": 2350, "unit": "quintal"},
                {"crop": "Maize", "variety": "Hybrid", "min_price": 1800, "max_price": 2100, "modal_price": 1950, "unit": "quintal"},
                {"crop": "Cotton", "variety": "Medium Staple", "min_price": 5500, "max_price": 6200, "modal_price": 5850, "unit": "quintal"},
                {"crop": "Sugarcane", "variety": "Co 86032", "min_price": 280, "max_price": 320, "modal_price": 300, "unit": "quintal"},
                {"crop": "Tomato", "variety": "Hybrid", "min_price": 800, "max_price": 1500, "modal_price": 1150, "unit": "quintal"},
                {"crop": "Onion", "variety": "Red", "min_price": 1200, "max_price": 1800, "modal_price": 1500, "unit": "quintal"},
                {"crop": "Potato", "variety": "Local", "min_price": 1000, "max_price": 1400, "modal_price": 1200, "unit": "quintal"},
            ],
            "Bangalore South": [
                {"crop": "Rice", "variety": "Basmati", "min_price": 2750, "max_price": 3150, "modal_price": 2950, "unit": "quintal"},
                {"crop": "Wheat", "variety": "Lokwan", "min_price": 2150, "max_price": 2450, "modal_price": 2300, "unit": "quintal"},
                {"crop": "Maize", "variety": "Hybrid", "min_price": 1750, "max_price": 2050, "modal_price": 1900, "unit": "quintal"},
                {"crop": "Ragi", "variety": "Local", "min_price": 3200, "max_price": 3600, "modal_price": 3400, "unit": "quintal"},
                {"crop": "Groundnut", "variety": "Bold", "min_price": 5200, "max_price": 5800, "modal_price": 5500, "unit": "quintal"},
            ]
        },
        "Mysore": {
            "Mysore": [
                {"crop": "Rice", "variety": "Sona Masuri", "min_price": 2350, "max_price": 2750, "modal_price": 2550, "unit": "quintal"},
                {"crop": "Sugarcane", "variety": "Co 86032", "min_price": 270, "max_price": 310, "modal_price": 290, "unit": "quintal"},
                {"crop": "Ragi", "variety": "Local", "min_price": 3100, "max_price": 3500, "modal_price": 3300, "unit": "quintal"},
                {"crop": "Turmeric", "variety": "Salem", "min_price": 7500, "max_price": 8500, "modal_price": 8000, "unit": "quintal"},
            ],
            "Hunsur": [
                {"crop": "Rice", "variety": "BPT 5204", "min_price": 2300, "max_price": 2700, "modal_price": 2500, "unit": "quintal"},
                {"crop": "Maize", "variety": "Hybrid", "min_price": 1700, "max_price": 2000, "modal_price": 1850, "unit": "quintal"},
            ]
        }
    },
    "Maharashtra": {
        "Pune": {
            "Pune City": [
                {"crop": "Rice", "variety": "Basmati", "min_price": 2900, "max_price": 3300, "modal_price": 3100, "unit": "quintal"},
                {"crop": "Wheat", "variety": "Sharbati", "min_price": 2300, "max_price": 2600, "modal_price": 2450, "unit": "quintal"},
                {"crop": "Cotton", "variety": "Long Staple", "min_price": 5800, "max_price": 6500, "modal_price": 6150, "unit": "quintal"},
                {"crop": "Sugarcane", "variety": "Co 86032", "min_price": 290, "max_price": 330, "modal_price": 310, "unit": "quintal"},
                {"crop": "Onion", "variety": "Red", "min_price": 1300, "max_price": 1900, "modal_price": 1600, "unit": "quintal"},
                {"crop": "Soybean", "variety": "JS 335", "min_price": 3800, "max_price": 4200, "modal_price": 4000, "unit": "quintal"},
            ],
            "Baramati": [
                {"crop": "Sugarcane", "variety": "Co 86032", "min_price": 285, "max_price": 325, "modal_price": 305, "unit": "quintal"},
                {"crop": "Wheat", "variety": "Lokwan", "min_price": 2250, "max_price": 2550, "modal_price": 2400, "unit": "quintal"},
                {"crop": "Soybean", "variety": "JS 335", "min_price": 3750, "max_price": 4150, "modal_price": 3950, "unit": "quintal"},
            ]
        },
        "Nashik": {
            "Nashik": [
                {"crop": "Onion", "variety": "Red", "min_price": 1400, "max_price": 2000, "modal_price": 1700, "unit": "quintal"},
                {"crop": "Grapes", "variety": "Thompson Seedless", "min_price": 3500, "max_price": 5000, "modal_price": 4250, "unit": "quintal"},
                {"crop": "Tomato", "variety": "Hybrid", "min_price": 900, "max_price": 1600, "modal_price": 1250, "unit": "quintal"},
            ],
            "Malegaon": [
                {"crop": "Cotton", "variety": "Medium Staple", "min_price": 5600, "max_price": 6300, "modal_price": 5950, "unit": "quintal"},
                {"crop": "Wheat", "variety": "Lokwan", "min_price": 2200, "max_price": 2500, "modal_price": 2350, "unit": "quintal"},
            ]
        }
    },
    "Punjab": {
        "Ludhiana": {
            "Ludhiana": [
                {"crop": "Wheat", "variety": "PBW 343", "min_price": 2400, "max_price": 2700, "modal_price": 2550, "unit": "quintal"},
                {"crop": "Rice", "variety": "Basmati 1121", "min_price": 3500, "max_price": 4000, "modal_price": 3750, "unit": "quintal"},
                {"crop": "Maize", "variety": "Hybrid", "min_price": 1900, "max_price": 2200, "modal_price": 2050, "unit": "quintal"},
                {"crop": "Cotton", "variety": "Bt Cotton", "min_price": 6000, "max_price": 6700, "modal_price": 6350, "unit": "quintal"},
            ],
            "Jagraon": [
                {"crop": "Wheat", "variety": "PBW 343", "min_price": 2350, "max_price": 2650, "modal_price": 2500, "unit": "quintal"},
                {"crop": "Rice", "variety": "PR 126", "min_price": 2600, "max_price": 3000, "modal_price": 2800, "unit": "quintal"},
            ]
        },
        "Amritsar": {
            "Amritsar": [
                {"crop": "Wheat", "variety": "PBW 550", "min_price": 2450, "max_price": 2750, "modal_price": 2600, "unit": "quintal"},
                {"crop": "Rice", "variety": "Basmati 1121", "min_price": 3600, "max_price": 4100, "modal_price": 3850, "unit": "quintal"},
            ],
            "Ajnala": [
                {"crop": "Rice", "variety": "Pusa Basmati", "min_price": 3400, "max_price": 3900, "modal_price": 3650, "unit": "quintal"},
                {"crop": "Wheat", "variety": "HD 2967", "min_price": 2300, "max_price": 2600, "modal_price": 2450, "unit": "quintal"},
            ]
        }
    },
    "Tamil Nadu": {
        "Chennai": {
            "Chennai": [
                {"crop": "Rice", "variety": "Ponni", "min_price": 2500, "max_price": 2900, "modal_price": 2700, "unit": "quintal"},
                {"crop": "Groundnut", "variety": "TMV 7", "min_price": 5400, "max_price": 6000, "modal_price": 5700, "unit": "quintal"},
                {"crop": "Tomato", "variety": "Hybrid", "min_price": 850, "max_price": 1550, "modal_price": 1200, "unit": "quintal"},
            ]
        },
        "Coimbatore": {
            "Coimbatore": [
                {"crop": "Cotton", "variety": "MCU 5", "min_price": 5700, "max_price": 6400, "modal_price": 6050, "unit": "quintal"},
                {"crop": "Turmeric", "variety": "Salem", "min_price": 7800, "max_price": 8800, "modal_price": 8300, "unit": "quintal"},
                {"crop": "Coconut", "variety": "Hybrid", "min_price": 8000, "max_price": 12000, "modal_price": 10000, "unit": "1000 nuts"},
            ],
            "Pollachi": [
                {"crop": "Coconut", "variety": "Tall", "min_price": 7500, "max_price": 11000, "modal_price": 9250, "unit": "1000 nuts"},
                {"crop": "Turmeric", "variety": "Erode", "min_price": 7600, "max_price": 8600, "modal_price": 8100, "unit": "quintal"},
            ]
        }
    },
    "Uttar Pradesh": {
        "Lucknow": {
            "Lucknow": [
                {"crop": "Wheat", "variety": "HD 2967", "min_price": 2250, "max_price": 2550, "modal_price": 2400, "unit": "quintal"},
                {"crop": "Rice", "variety": "Pusa Basmati", "min_price": 3200, "max_price": 3700, "modal_price": 3450, "unit": "quintal"},
                {"crop": "Sugarcane", "variety": "Co 0238", "min_price": 275, "max_price": 315, "modal_price": 295, "unit": "quintal"},
                {"crop": "Potato", "variety": "Kufri Jyoti", "min_price": 1100, "max_price": 1500, "modal_price": 1300, "unit": "quintal"},
            ],
            "Mohanlalganj": [
                {"crop": "Wheat", "variety": "PBW 343", "min_price": 2200, "max_price": 2500, "modal_price": 2350, "unit": "quintal"},
                {"crop": "Mustard", "variety": "Pusa Bold", "min_price": 4500, "max_price": 5000, "modal_price": 4750, "unit": "quintal"},
            ]
        },
        "Varanasi": {
            "Varanasi": [
                {"crop": "Rice", "variety": "Swarna", "min_price": 2400, "max_price": 2800, "modal_price": 2600, "unit": "quintal"},
                {"crop": "Wheat", "variety": "Lokwan", "min_price": 2150, "max_price": 2450, "modal_price": 2300, "unit": "quintal"},
            ]
        }
    },
    "Gujarat": {
        "Ahmedabad": {
            "Ahmedabad City": [
                {"crop": "Cotton", "variety": "Bt Cotton", "min_price": 5900, "max_price": 6600, "modal_price": 6250, "unit": "quintal"},
                {"crop": "Wheat", "variety": "GW 322", "min_price": 2300, "max_price": 2600, "modal_price": 2450, "unit": "quintal"},
                {"crop": "Groundnut", "variety": "GG 20", "min_price": 5300, "max_price": 5900, "modal_price": 5600, "unit": "quintal"},
            ],
            "Daskroi": [
                {"crop": "Cotton", "variety": "Hybrid", "min_price": 5800, "max_price": 6500, "modal_price": 6150, "unit": "quintal"},
                {"crop": "Cumin", "variety": "Gujarat Cumin 4", "min_price": 15000, "max_price": 18000, "modal_price": 16500, "unit": "quintal"},
            ]
        },
        "Surat": {
            "Surat": [
                {"crop": "Sugarcane", "variety": "Co 86032", "min_price": 285, "max_price": 325, "modal_price": 305, "unit": "quintal"},
                {"crop": "Cotton", "variety": "Hybrid", "min_price": 5750, "max_price": 6450, "modal_price": 6100, "unit": "quintal"},
            ]
        }
    },
    "Rajasthan": {
        "Jaipur": {
            "Jaipur": [
                {"crop": "Wheat", "variety": "Raj 3765", "min_price": 2200, "max_price": 2500, "modal_price": 2350, "unit": "quintal"},
                {"crop": "Mustard", "variety": "Pusa Bold", "min_price": 4600, "max_price": 5100, "modal_price": 4850, "unit": "quintal"},
                {"crop": "Bajra", "variety": "Hybrid", "min_price": 1800, "max_price": 2100, "modal_price": 1950, "unit": "quintal"},
                {"crop": "Gram", "variety": "Desi", "min_price": 4800, "max_price": 5300, "modal_price": 5050, "unit": "quintal"},
            ],
            "Sanganer": [
                {"crop": "Wheat", "variety": "HD 2967", "min_price": 2150, "max_price": 2450, "modal_price": 2300, "unit": "quintal"},
                {"crop": "Mustard", "variety": "RH 30", "min_price": 4550, "max_price": 5050, "modal_price": 4800, "unit": "quintal"},
            ]
        }
    },
    "Haryana": {
        "Karnal": {
            "Karnal": [
                {"crop": "Rice", "variety": "Basmati 1121", "min_price": 3550, "max_price": 4050, "modal_price": 3800, "unit": "quintal"},
                {"crop": "Wheat", "variety": "WH 1105", "min_price": 2350, "max_price": 2650, "modal_price": 2500, "unit": "quintal"},
            ],
            "Assandh": [
                {"crop": "Rice", "variety": "Pusa Basmati", "min_price": 3300, "max_price": 3800, "modal_price": 3550, "unit": "quintal"},
                {"crop": "Wheat", "variety": "HD 2967", "min_price": 2250, "max_price": 2550, "modal_price": 2400, "unit": "quintal"},
            ]
        }
    },
    "Madhya Pradesh": {
        "Indore": {
            "Indore": [
                {"crop": "Wheat", "variety": "Lokwan", "min_price": 2200, "max_price": 2500, "modal_price": 2350, "unit": "quintal"},
                {"crop": "Soybean", "variety": "JS 335", "min_price": 3850, "max_price": 4250, "modal_price": 4050, "unit": "quintal"},
                {"crop": "Cotton", "variety": "Hybrid", "min_price": 5650, "max_price": 6350, "modal_price": 6000, "unit": "quintal"},
            ],
            "Mhow": [
                {"crop": "Wheat", "variety": "MP 3288", "min_price": 2150, "max_price": 2450, "modal_price": 2300, "unit": "quintal"},
                {"crop": "Gram", "variety": "JG 11", "min_price": 4700, "max_price": 5200, "modal_price": 4950, "unit": "quintal"},
            ]
        }
    },
    "West Bengal": {
        "Kolkata": {
            "Kolkata": [
                {"crop": "Rice", "variety": "Swarna", "min_price": 2450, "max_price": 2850, "modal_price": 2650, "unit": "quintal"},
                {"crop": "Jute", "variety": "JRO 524", "min_price": 4200, "max_price": 4800, "modal_price": 4500, "unit": "quintal"},
                {"crop": "Potato", "variety": "Kufri Jyoti", "min_price": 1050, "max_price": 1450, "modal_price": 1250, "unit": "quintal"},
            ]
        }
    },
    "Andhra Pradesh": {
        "Visakhapatnam": {
            "Visakhapatnam": [
                {"crop": "Rice", "variety": "BPT 5204", "min_price": 2400, "max_price": 2800, "modal_price": 2600, "unit": "quintal"},
                {"crop": "Groundnut", "variety": "Kadiri 9", "min_price": 5350, "max_price": 5950, "modal_price": 5650, "unit": "quintal"},
                {"crop": "Turmeric", "variety": "Duggirala", "min_price": 7700, "max_price": 8700, "modal_price": 8200, "unit": "quintal"},
            ]
        }
    },
    "Telangana": {
        "Hyderabad": {
            "Hyderabad": [
                {"crop": "Rice", "variety": "Sona Masuri", "min_price": 2450, "max_price": 2850, "modal_price": 2650, "unit": "quintal"},
                {"crop": "Cotton", "variety": "Bt Cotton", "min_price": 5850, "max_price": 6550, "modal_price": 6200, "unit": "quintal"},
                {"crop": "Maize", "variety": "Hybrid", "min_price": 1850, "max_price": 2150, "modal_price": 2000, "unit": "quintal"},
            ]
        }
    }
}

def get_all_states():
    """Get list of all states"""
    return list(MARKET_PRICES.keys())

def get_districts_by_state(state):
    """Get districts for a given state"""
    return list(MARKET_PRICES.get(state, {}).keys())

def get_taluks_by_district(state, district):
    """Get taluks for a given district"""
    return list(MARKET_PRICES.get(state, {}).get(district, {}).keys())

def get_prices_by_location(state, district, taluk):
    """Get all crop prices for a specific location"""
    return MARKET_PRICES.get(state, {}).get(district, {}).get(taluk, [])

def get_price_by_crop(state, district, taluk, crop_name):
    """Get prices for a specific crop at a location"""
    prices = get_prices_by_location(state, district, taluk)
    return [p for p in prices if p['crop'].lower() == crop_name.lower()]

def search_crop_prices(crop_name):
    """Search for a crop across all locations"""
    results = []
    for state, districts in MARKET_PRICES.items():
        for district, taluks in districts.items():
            for taluk, prices in taluks.items():
                for price in prices:
                    if crop_name.lower() in price['crop'].lower():
                        results.append({
                            'state': state,
                            'district': district,
                            'taluk': taluk,
                            **price
                        })
    return results
