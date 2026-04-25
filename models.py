from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='farmer')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class FarmerProfile(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, index=True)
    full_name = db.Column(db.String(100))
    phone = db.Column(db.String(15))
    location = db.Column(db.String(100))
    state = db.Column(db.String(50))
    district = db.Column(db.String(50))
    land_size = db.Column(db.Float)
    soil_type = db.Column(db.String(50))
    irrigation = db.Column(db.String(200))  # comma-separated e.g. "Drip,Borewell"
    language_preference = db.Column(db.String(20), default='en')

class Crop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer_profile.id'), index=True)
    crop_name = db.Column(db.String(100))
    season = db.Column(db.String(50))
    area = db.Column(db.Float)
    sowing_date = db.Column(db.Date)
    expected_harvest = db.Column(db.Date, nullable=True)  # calculated from sowing_date + crop duration
    health_status = db.Column(db.String(20), default='Good')  # Good, Fair, Poor
    status = db.Column(db.String(20), default='active')

class Advisory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    content = db.Column(db.Text)
    category = db.Column(db.String(50))
    crop_type = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class MarketPrice(db.Model):
    id          = db.Column(db.Integer, primary_key=True)
    crop        = db.Column(db.String(100))
    variety     = db.Column(db.String(100))
    grade       = db.Column(db.String(50))
    state       = db.Column(db.String(50), index=True)
    district    = db.Column(db.String(50))
    market      = db.Column(db.String(100))
    min_price   = db.Column(db.Float)
    max_price   = db.Column(db.Float)
    modal_price = db.Column(db.Float)
    unit        = db.Column(db.String(20), default='Quintal')
    date        = db.Column(db.String(20))          # date string from API
    data_source = db.Column(db.String(200))
    is_live     = db.Column(db.Boolean, default=False)
    fetched_at  = db.Column(db.DateTime, default=datetime.utcnow)


class MarketFetchLog(db.Model):
    """Tracks when each state's market data was last fetched from the API/simulation."""
    id           = db.Column(db.Integer, primary_key=True)
    state        = db.Column(db.String(50), unique=True, nullable=False)
    last_fetched = db.Column(db.DateTime, nullable=False)
    record_count = db.Column(db.Integer, default=0)
    source       = db.Column(db.String(20), default='simulated')  # 'live' or 'simulated'

class DiseaseDetection(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer_profile.id'), index=True)
    image_path = db.Column(db.String(200))
    disease_name = db.Column(db.String(100))
    confidence = db.Column(db.Float)
    detected_at = db.Column(db.DateTime, default=datetime.utcnow)

class ChatMessage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer_profile.id'), index=True)
    message = db.Column(db.Text)
    response = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer_profile.id'), nullable=False, index=True)
    category = db.Column(db.String(50), nullable=False)  # Seeds, Fertilizer, Labor, Equipment, etc.
    description = db.Column(db.String(200))
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, nullable=False)
    crop_id = db.Column(db.Integer, db.ForeignKey('crop.id'))
    payment_method = db.Column(db.String(50))  # Cash, Bank Transfer, UPI, etc.
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Income(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    farmer_id = db.Column(db.Integer, db.ForeignKey('farmer_profile.id'), nullable=False, index=True)
    source = db.Column(db.String(100), nullable=False)  # Crop Sale, Subsidy, etc.
    description = db.Column(db.String(200))
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, nullable=False)
    crop_id = db.Column(db.Integer, db.ForeignKey('crop.id'))
    payment_method = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

