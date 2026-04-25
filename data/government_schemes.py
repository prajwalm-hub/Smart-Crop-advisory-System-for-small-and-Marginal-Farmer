# Government Schemes Data for Indian Farmers

GOVERNMENT_SCHEMES = [
    {
        'id': 1,
        'name': 'PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)',
        'category': 'Financial Assistance',
        'description': 'Direct income support of ₹6,000 per year to all farmer families in three equal installments.',
        'benefits': '₹6,000 per year (₹2,000 per installment)',
        'eligibility': ['All landholding farmers', 'Family owns cultivable land', 'No income limit'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://pmkisan.gov.in/',
        'documents': ['Aadhaar Card', 'Bank Account', 'Land Records'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 2,
        'name': 'Pradhan Mantri Fasal Bima Yojana (PMFBY)',
        'category': 'Crop Insurance',
        'description': 'Comprehensive crop insurance scheme covering yield losses due to natural calamities, pests & diseases.',
        'benefits': 'Up to 90% premium subsidy, full sum insured on crop loss',
        'eligibility': ['All farmers growing notified crops', 'Loanee and non-loanee farmers'],
        'states': 'All',
        'crops': ['Rice', 'Wheat', 'Cotton', 'Sugarcane', 'Maize', 'Groundnut', 'Soybean'],
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://pmfby.gov.in/',
        'documents': ['Aadhaar Card', 'Bank Account', 'Land Records', 'Sowing Certificate'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 3,
        'name': 'Kisan Credit Card (KCC)',
        'category': 'Credit/Loan',
        'description': 'Provides adequate and timely credit for agriculture and allied activities at concessional interest rates.',
        'benefits': 'Credit up to ₹3 lakh at 7% interest (4% with prompt repayment)',
        'eligibility': ['Farmers owning cultivable land', 'Tenant farmers, oral lessees, sharecroppers'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://www.nabard.org/kcc.aspx',
        'documents': ['Aadhaar Card', 'Land Records', 'Bank Account', 'Passport Photo'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 4,
        'name': 'Soil Health Card Scheme',
        'category': 'Soil Testing',
        'description': 'Free soil testing and health card to promote balanced use of fertilizers and improve soil health.',
        'benefits': 'Free soil testing, customized fertilizer recommendations',
        'eligibility': ['All farmers'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://soilhealth.dac.gov.in/',
        'documents': ['Aadhaar Card', 'Land Records'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 5,
        'name': 'Pradhan Mantri Krishi Sinchai Yojana (PMKSY)',
        'category': 'Irrigation',
        'description': 'Provides financial assistance for irrigation infrastructure including drip and sprinkler systems.',
        'benefits': 'Up to 90% subsidy on micro-irrigation systems',
        'eligibility': ['All farmers', 'Priority to small and marginal farmers'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0.5,
        'land_size_max': 1000,
        'application_link': 'https://pmksy.gov.in/',
        'documents': ['Aadhaar Card', 'Land Records', 'Bank Account'],
        'ministry': 'Ministry of Jal Shakti',
        'status': 'Active'
    },
    {
        'id': 6,
        'name': 'National Agriculture Market (e-NAM)',
        'category': 'Market Access',
        'description': 'Online trading platform for agricultural commodities across India.',
        'benefits': 'Better price discovery, transparent auction, online payment',
        'eligibility': ['All farmers', 'Traders', 'Commission agents'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://www.enam.gov.in/',
        'documents': ['Aadhaar Card', 'Bank Account', 'Mobile Number'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 7,
        'name': 'Paramparagat Krishi Vikas Yojana (PKVY)',
        'category': 'Organic Farming',
        'description': 'Promotes organic farming through cluster approach and certification support.',
        'benefits': '₹50,000 per hectare over 3 years for organic farming',
        'eligibility': ['Farmers interested in organic farming', 'Cluster of 50 farmers minimum'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0.5,
        'land_size_max': 1000,
        'application_link': 'https://pgsindia-ncof.gov.in/',
        'documents': ['Aadhaar Card', 'Land Records', 'Group Formation Certificate'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 8,
        'name': 'Sub-Mission on Agricultural Mechanization (SMAM)',
        'category': 'Equipment Subsidy',
        'description': 'Financial assistance for purchase of agricultural machinery and equipment.',
        'benefits': '40-50% subsidy on tractors, harvesters, and other equipment',
        'eligibility': ['All farmers', 'Higher subsidy for SC/ST/Women farmers'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 1,
        'land_size_max': 1000,
        'application_link': 'https://agrimachinery.nic.in/',
        'documents': ['Aadhaar Card', 'Land Records', 'Bank Account', 'Caste Certificate (if applicable)'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 9,
        'name': 'National Horticulture Mission',
        'category': 'Horticulture',
        'description': 'Promotes holistic growth of horticulture sector including fruits, vegetables, flowers.',
        'benefits': 'Subsidy for planting material, irrigation, post-harvest infrastructure',
        'eligibility': ['Farmers growing horticultural crops'],
        'states': 'All',
        'crops': ['Banana', 'Mango', 'Grapes', 'Pomegranate', 'Papaya', 'Tomato', 'Onion', 'Potato'],
        'land_size_min': 0.5,
        'land_size_max': 1000,
        'application_link': 'https://midh.gov.in/',
        'documents': ['Aadhaar Card', 'Land Records', 'Bank Account'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 10,
        'name': 'Rashtriya Krishi Vikas Yojana (RKVY)',
        'category': 'Agricultural Development',
        'description': 'State-specific schemes for agricultural development and infrastructure.',
        'benefits': 'Varies by state - infrastructure, training, technology adoption',
        'eligibility': ['Varies by state scheme'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://rkvy.nic.in/',
        'documents': ['Aadhaar Card', 'Land Records'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 11,
        'name': 'Interest Subvention Scheme',
        'category': 'Credit/Loan',
        'description': 'Interest subsidy on short-term crop loans up to ₹3 lakh.',
        'benefits': '2% interest subvention + 3% prompt repayment incentive',
        'eligibility': ['Farmers with crop loans up to ₹3 lakh'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'Contact your bank',
        'documents': ['Aadhaar Card', 'Loan Documents', 'Bank Account'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    },
    {
        'id': 12,
        'name': 'National Beekeeping & Honey Mission',
        'category': 'Allied Activities',
        'description': 'Promotes beekeeping and honey production with financial assistance.',
        'benefits': 'Subsidy for beehives, training, honey processing units',
        'eligibility': ['Farmers interested in beekeeping'],
        'states': 'All',
        'crops': 'All',
        'land_size_min': 0,
        'land_size_max': 1000,
        'application_link': 'https://nbhm.gov.in/',
        'documents': ['Aadhaar Card', 'Bank Account', 'Training Certificate'],
        'ministry': 'Ministry of Agriculture & Farmers Welfare',
        'status': 'Active'
    }
]

def get_eligible_schemes(state=None, crops=None, land_size=None):
    """Filter schemes based on farmer profile"""
    eligible = []
    for scheme in GOVERNMENT_SCHEMES:
        # Check state eligibility
        if state and scheme['states'] != 'All' and state not in scheme['states']:
            continue
        
        # Check crop eligibility
        if crops and scheme['crops'] != 'All':
            crop_match = any(crop in scheme['crops'] for crop in crops)
            if not crop_match:
                continue
        
        # Check land size eligibility
        if land_size:
            if land_size < scheme['land_size_min'] or land_size > scheme['land_size_max']:
                continue
        
        eligible.append(scheme)
    
    return eligible

def get_scheme_by_id(scheme_id):
    """Get scheme details by ID"""
    for scheme in GOVERNMENT_SCHEMES:
        if scheme['id'] == scheme_id:
            return scheme
    return None

def get_schemes_by_category(category):
    """Get schemes by category"""
    return [s for s in GOVERNMENT_SCHEMES if s['category'] == category]

def get_all_categories():
    """Get all unique categories"""
    return list(set(s['category'] for s in GOVERNMENT_SCHEMES))
