# Comprehensive Market Price Data for Indian States, Districts, and Taluks

LOCATION_DATA = {
    'Andhra Pradesh': {
        'Visakhapatnam': ['Visakhapatnam', 'Anakapalle', 'Bheemunipatnam', 'Narsipatnam', 'Paderu'],
        'Vijayawada': ['Vijayawada', 'Gannavaram', 'Jaggayyapeta', 'Kanchikacherla', 'Nandigama'],
        'Guntur': ['Guntur', 'Bapatla', 'Mangalagiri', 'Narasaraopet', 'Tenali'],
        'Nellore': ['Nellore', 'Atmakur', 'Gudur', 'Kavali', 'Naidupet'],
        'Kurnool': ['Kurnool', 'Adoni', 'Alur', 'Dhone', 'Nandikotkur'],
        'Kadapa': ['Kadapa', 'Badvel', 'Jammalamadugu', 'Proddatur', 'Pulivendula'],
        'Anantapur': ['Anantapur', 'Dharmavaram', 'Guntakal', 'Hindupur', 'Kadiri'],
        'Chittoor': ['Chittoor', 'Madanapalle', 'Palamaner', 'Punganur', 'Tirupati'],
    },
    'Arunachal Pradesh': {
        'Itanagar': ['Itanagar', 'Naharlagun', 'Banderdewa'],
        'Tawang': ['Tawang', 'Lumla', 'Jang'],
    },
    'Assam': {
        'Guwahati': ['Guwahati', 'Dispur', 'Kamrup'],
        'Dibrugarh': ['Dibrugarh', 'Chabua', 'Naharkatia'],
    },
    'Bihar': {
        'Patna': ['Patna', 'Danapur', 'Phulwari'],
        'Gaya': ['Gaya', 'Bodh Gaya', 'Manpur'],
    },
    'Chhattisgarh': {
        'Raipur': ['Raipur', 'Durg', 'Bhilai'],
        'Bilaspur': ['Bilaspur', 'Korba', 'Mungeli'],
    },
    'Goa': {
        'North Goa': ['Panaji', 'Mapusa', 'Ponda'],
        'South Goa': ['Margao', 'Vasco', 'Quepem'],
    },
    'Gujarat': {
        'Ahmedabad': ['Ahmedabad', 'Gandhinagar', 'Sanand'],
        'Surat': ['Surat', 'Bardoli', 'Kamrej'],
        'Vadodara': ['Vadodara', 'Anand', 'Karjan'],
    },
    'Haryana': {
        'Faridabad': ['Faridabad', 'Ballabgarh', 'Palwal'],
        'Gurgaon': ['Gurgaon', 'Manesar', 'Pataudi'],
        'Hisar': ['Hisar', 'Adampur', 'Barwala'],
    },
    'Himachal Pradesh': {
        'Shimla': ['Shimla', 'Solan', 'Kasauli'],
        'Dharamshala': ['Dharamshala', 'Kangra', 'Palampur'],
    },
    'Jharkhand': {
        'Ranchi': ['Ranchi', 'Khunti', 'Bundu'],
        'Jamshedpur': ['Jamshedpur', 'Seraikela', 'Chaibasa'],
    },
    'Karnataka': {
        'Bangalore Urban':   ['Bangalore North', 'Bangalore South', 'Anekal', 'Devanahalli', 'Doddaballapur'],
        'Bangalore Rural':   ['Devanahalli', 'Doddaballapur', 'Hosakote', 'Nelamangala'],
        'Mysore':            ['Mysore', 'Hunsur', 'K.R. Nagar', 'Periyapatna', 'T. Narasipura'],
        'Mandya':            ['Mandya', 'Maddur', 'Malavalli', 'Pandavapura', 'Srirangapatna'],
        'Hassan':            ['Hassan', 'Alur', 'Arkalgud', 'Belur', 'Channarayapatna'],
        'Tumkur':            ['Tumkur', 'Gubbi', 'Kunigal', 'Tiptur', 'Turuvekere'],
        'Belagavi':          ['Belagavi', 'Bailhongal', 'Chikodi', 'Gokak', 'Hukkeri', 'Raibag'],
        'Dharwad':           ['Dharwad', 'Hubli', 'Kalghatgi', 'Kundgol', 'Navalgund'],
        'Shivamogga':        ['Shivamogga', 'Bhadravathi', 'Hosanagara', 'Sagara', 'Soraba'],
        'Dakshina Kannada':  ['Mangalore', 'Bantwal', 'Belthangady', 'Puttur', 'Sullia'],
        'Udupi':             ['Udupi', 'Kundapur', 'Karkala', 'Brahmavara'],
        'Uttara Kannada':    ['Karwar', 'Ankola', 'Kumta', 'Sirsi', 'Yellapur'],
        'Davanagere':        ['Davanagere', 'Channagiri', 'Harihara', 'Honnali', 'Jagalur'],
        'Chikkamagaluru':    ['Chikkamagaluru', 'Kadur', 'Mudigere', 'Tarikere', 'Sringeri'],
        'Kodagu':            ['Madikeri', 'Somwarpet', 'Virajpet'],
        'Chitradurga':       ['Chitradurga', 'Challakere', 'Hiriyur', 'Holalkere', 'Hosadurga'],
        'Bagalkot':          ['Bagalkot', 'Badami', 'Bilgi', 'Hungund', 'Jamkhandi', 'Mudhol'],
        'Gadag':             ['Gadag', 'Mundargi', 'Nargund', 'Ron', 'Shirahatti'],
        'Haveri':            ['Haveri', 'Byadgi', 'Hirekerur', 'Ranebennur', 'Savanur'],
        'Kalaburagi':        ['Kalaburagi', 'Afzalpur', 'Aland', 'Chittapur', 'Jewargi', 'Sedam'],
        'Bidar':             ['Bidar', 'Aurad', 'Basavakalyan', 'Bhalki', 'Humnabad'],
        'Vijayapura':        ['Vijayapura', 'Basavana Bagewadi', 'Muddebihal', 'Sindhagi', 'Talikot'],
        'Raichur':           ['Raichur', 'Devadurga', 'Lingsugur', 'Manvi', 'Sindhanur'],
        'Koppal':            ['Koppal', 'Gangavathi', 'Kustagi', 'Yelburga'],
        'Ballari':           ['Ballari', 'Hospet', 'Hagaribommanahalli', 'Sandur', 'Siruguppa'],
        'Ramanagara':        ['Ramanagara', 'Channapatna', 'Kanakapura', 'Magadi'],
        'Chamarajanagar':    ['Chamarajanagar', 'Gundlupet', 'Kollegal', 'Yelandur'],
        'Chikkaballapur':    ['Chikkaballapur', 'Bagepalli', 'Chintamani', 'Gauribidanur', 'Gudibande'],
        'Kolar':             ['Kolar', 'Bangarpet', 'KGF', 'Malur', 'Mulbagal', 'Srinivaspur'],
        'Yadgir':            ['Yadgir', 'Gurmitkal', 'Raichur', 'Shorapur', 'Surapura'],
    },

    'Kerala': {
        'Thiruvananthapuram': ['Thiruvananthapuram', 'Neyyattinkara', 'Varkala'],
        'Kochi': ['Kochi', 'Ernakulam', 'Aluva'],
        'Kozhikode': ['Kozhikode', 'Vadakara', 'Koyilandy'],
    },
    'Madhya Pradesh': {
        'Bhopal': ['Bhopal', 'Berasia', 'Huzur'],
        'Indore': ['Indore', 'Mhow', 'Depalpur'],
        'Jabalpur': ['Jabalpur', 'Sihora', 'Patan'],
    },
    'Maharashtra': {
        'Mumbai': ['Mumbai City', 'Mumbai Suburban', 'Andheri', 'Borivali'],
        'Pune': ['Pune City', 'Haveli', 'Mulshi', 'Maval', 'Bhor'],
        'Nagpur': ['Nagpur', 'Kamptee', 'Hingna', 'Katol', 'Narkhed'],
        'Nashik': ['Nashik', 'Igatpuri', 'Dindori', 'Sinnar', 'Niphad'],
        'Aurangabad': ['Aurangabad', 'Gangapur', 'Kannad', 'Khuldabad', 'Paithan'],
        'Solapur': ['Solapur', 'Akkalkot', 'Barshi', 'Karmala', 'Madha'],
        'Kolhapur': ['Kolhapur', 'Hatkanangle', 'Kagal', 'Panhala', 'Shahuwadi'],
    },
    'Manipur': {
        'Imphal': ['Imphal West', 'Imphal East', 'Bishnupur'],
    },
    'Meghalaya': {
        'Shillong': ['East Khasi Hills', 'West Khasi Hills', 'Ri Bhoi'],
    },
    'Mizoram': {
        'Aizawl': ['Aizawl', 'Darlawn', 'Thingsulthliah'],
    },
    'Nagaland': {
        'Kohima': ['Kohima', 'Dimapur', 'Mokokchung'],
    },
    'Odisha': {
        'Bhubaneswar': ['Bhubaneswar', 'Khordha', 'Jatni'],
        'Cuttack': ['Cuttack', 'Banki', 'Athagarh'],
    },
    'Punjab': {
        'Ludhiana': ['Ludhiana', 'Jagraon', 'Khanna'],
        'Amritsar': ['Amritsar', 'Ajnala', 'Majitha'],
        'Jalandhar': ['Jalandhar', 'Nakodar', 'Phillaur'],
    },
    'Rajasthan': {
        'Jaipur': ['Jaipur', 'Amber', 'Sanganer'],
        'Jodhpur': ['Jodhpur', 'Bilara', 'Phalodi'],
        'Udaipur': ['Udaipur', 'Mavli', 'Kherwara'],
    },
    'Sikkim': {
        'Gangtok': ['Gangtok', 'Pakyong', 'Rongli'],
    },
    'Tamil Nadu': {
        'Chennai': ['Chennai North', 'Chennai South', 'Ambattur', 'Alandur'],
        'Coimbatore': ['Coimbatore', 'Anaimalai', 'Mettupalayam', 'Pollachi', 'Sulur'],
        'Madurai': ['Madurai', 'Melur', 'Peraiyur', 'Thirumangalam', 'Usilampatti'],
        'Salem': ['Salem', 'Attur', 'Edappadi', 'Mettur', 'Omalur'],
        'Erode': ['Erode', 'Anthiyur', 'Bhavani', 'Gobichettipalayam', 'Perundurai'],
        'Tirunelveli': ['Tirunelveli', 'Ambasamudram', 'Cheranmahadevi', 'Nanguneri'],
    },
    'Telangana': {
        'Hyderabad': ['Hyderabad', 'Secunderabad', 'Charminar'],
        'Warangal': ['Warangal', 'Bhupalpally', 'Jangaon'],
    },
    'Tripura': {
        'Agartala': ['Agartala', 'Udaipur', 'Dharmanagar'],
    },
    'Uttar Pradesh': {
        'Lucknow': ['Lucknow', 'Bakshi Ka Talab', 'Malihabad', 'Mohanlalganj'],
        'Kanpur': ['Kanpur', 'Akbarpur', 'Bilhaur', 'Ghatampur', 'Kalyanpur'],
        'Agra': ['Agra', 'Etmadpur', 'Fatehabad', 'Kheragarh', 'Kiraoli'],
        'Varanasi': ['Varanasi', 'Cholapur', 'Pindra', 'Sewapuri'],
        'Meerut': ['Meerut', 'Daurala', 'Mawana', 'Sardhana', 'Sarurpur'],
        'Allahabad': ['Allahabad', 'Bara', 'Handia', 'Karchhana', 'Meja'],
        'Bareilly': ['Bareilly', 'Aonla', 'Baheri', 'Faridpur', 'Nawabganj'],
    },
    'Uttarakhand': {
        'Dehradun': ['Dehradun', 'Mussoorie', 'Rishikesh'],
        'Haridwar': ['Haridwar', 'Roorkee', 'Laksar'],
    },
    'West Bengal': {
        'Kolkata': ['Kolkata', 'Howrah', 'Barrackpore'],
        'Darjeeling': ['Darjeeling', 'Kalimpong', 'Kurseong'],
    }
}

# Sample crop prices (₹ per Quintal)
CROP_PRICES = {
    'Rice': {'min': 1800, 'max': 2500, 'modal': 2100, 'varieties': ['Basmati', 'Sona Masuri', 'IR-64', 'Swarna']},
    'Wheat': {'min': 2000, 'max': 2600, 'modal': 2300, 'varieties': ['HD-2967', 'PBW-343', 'Lok-1', 'Sharbati']},
    'Maize': {'min': 1500, 'max': 2000, 'modal': 1750, 'varieties': ['Sweet Corn', 'Baby Corn', 'Yellow Maize', 'White Maize']},
    'Cotton': {'min': 5500, 'max': 7000, 'modal': 6200, 'varieties': ['BT Cotton', 'Hybrid', 'Desi', 'American']},
    'Sugarcane': {'min': 280, 'max': 350, 'modal': 310, 'varieties': ['Co-86032', 'Co-0238', 'Co-94012', 'Co-0118']},
    'Groundnut': {'min': 5000, 'max': 6500, 'modal': 5700, 'varieties': ['Bold', 'Java', 'Red Natal', 'Spanish']},
    'Soybean': {'min': 3800, 'max': 4800, 'modal': 4300, 'varieties': ['JS-335', 'JS-95-60', 'MAUS-71', 'NRC-37']},
    'Chickpea': {'min': 4500, 'max': 5800, 'modal': 5100, 'varieties': ['Kabuli', 'Desi', 'Bengal Gram', 'Chana']},
    'Pigeon Pea': {'min': 5500, 'max': 7000, 'modal': 6200, 'varieties': ['Tur', 'Arhar', 'Red Gram', 'Toor']},
    'Onion': {'min': 800, 'max': 2500, 'modal': 1500, 'varieties': ['Red', 'White', 'Nashik', 'Bangalore Rose']},
    'Potato': {'min': 600, 'max': 1500, 'modal': 1000, 'varieties': ['Kufri Jyoti', 'Kufri Pukhraj', 'Kufri Bahar', 'Kufri Chandramukhi']},
    'Tomato': {'min': 500, 'max': 2000, 'modal': 1200, 'varieties': ['Hybrid', 'Desi', 'Cherry', 'Roma']},
    'Cabbage': {'min': 400, 'max': 1200, 'modal': 800, 'varieties': ['Green', 'Red', 'Savoy', 'Chinese']},
    'Cauliflower': {'min': 600, 'max': 1800, 'modal': 1200, 'varieties': ['Snowball', 'Early Kunwari', 'Pusa Snowball', 'Improved Japanese']},
    'Brinjal': {'min': 800, 'max': 2000, 'modal': 1400, 'varieties': ['Long Purple', 'Round Purple', 'Green', 'Hybrid']},
    'Chilli': {'min': 8000, 'max': 15000, 'modal': 11000, 'varieties': ['Green', 'Red Dry', 'Guntur', 'Byadgi']},
    'Turmeric': {'min': 7000, 'max': 10000, 'modal': 8500, 'varieties': ['Finger', 'Bulb', 'Erode', 'Rajapuri']},
    'Coriander': {'min': 6000, 'max': 9000, 'modal': 7500, 'varieties': ['Seed', 'Split', 'Eagle', 'Scooter']},
    'Cumin': {'min': 15000, 'max': 25000, 'modal': 20000, 'varieties': ['Jeera', 'Black Cumin', 'White Cumin']},
    'Banana': {'min': 1000, 'max': 2500, 'modal': 1800, 'varieties': ['Robusta', 'Nendran', 'Red Banana', 'Poovan']},
    'Mango': {'min': 2000, 'max': 5000, 'modal': 3500, 'varieties': ['Alphonso', 'Kesar', 'Dasheri', 'Langra']},
    'Grapes': {'min': 3000, 'max': 8000, 'modal': 5000, 'varieties': ['Thompson Seedless', 'Bangalore Blue', 'Anab-e-Shahi', 'Perlette']},
    'Pomegranate': {'min': 4000, 'max': 10000, 'modal': 7000, 'varieties': ['Bhagwa', 'Ganesh', 'Arakta', 'Ruby']},
    'Papaya': {'min': 800, 'max': 2000, 'modal': 1400, 'varieties': ['Red Lady', 'Taiwan', 'Coorg Honey Dew', 'Pusa Dwarf']},
    'Coconut': {'min': 8000, 'max': 15000, 'modal': 11500, 'varieties': ['Tall', 'Dwarf', 'Hybrid', 'Tender']},
    'Arecanut': {'min': 25000, 'max': 40000, 'modal': 32000, 'varieties': ['Mangala', 'Sumangala', 'Sreemangala', 'Mohitnagar']},
}

def get_states():
    """Get list of all states"""
    return list(LOCATION_DATA.keys())

def get_districts(state):
    """Get list of districts for a state"""
    return list(LOCATION_DATA.get(state, {}).keys())

def get_taluks(state, district):
    """Get list of taluks for a district"""
    return LOCATION_DATA.get(state, {}).get(district, [])

def get_all_crops():
    """Get list of all crops"""
    return list(CROP_PRICES.keys())
