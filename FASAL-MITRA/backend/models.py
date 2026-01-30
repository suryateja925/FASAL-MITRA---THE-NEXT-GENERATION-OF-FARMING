from extensions import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mobile = db.Column(db.String(10), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    district = db.Column(db.String(50))
    language = db.Column(db.String(5), default='te')
    farmer_id = db.Column(db.String(20), unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    soil_passports = db.relationship('SoilPassport', backref='user', lazy=True)
    posts = db.relationship('CommunityPost', backref='author', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'mobile': self.mobile,
            'district': self.district,
            'language': self.language,
            'farmer_id': self.farmer_id,
            'created_at': self.created_at.isoformat()
        }

class SoilPassport(db.Model):
    __tablename__ = 'soil_passports'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    land_area = db.Column(db.Float)
    soil_type = db.Column(db.String(50))
    ph_level = db.Column(db.Float)
    nitrogen = db.Column(db.Float)
    phosphorus = db.Column(db.Float)
    potassium = db.Column(db.Float)
    organic_carbon = db.Column(db.Float)
    health_score = db.Column(db.Integer)
    recommended_crops = db.Column(db.JSON)
    last_tested = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'land_area': self.land_area,
            'soil_type': self.soil_type,
            'ph_level': self.ph_level,
            'nitrogen': self.nitrogen,
            'phosphorus': self.phosphorus,
            'potassium': self.potassium,
            'organic_carbon': self.organic_carbon,
            'health_score': self.health_score,
            'recommended_crops': self.recommended_crops,
            'last_tested': self.last_tested.isoformat()
        }

class MarketPrice(db.Model):
    __tablename__ = 'market_prices'
    
    id = db.Column(db.Integer, primary_key=True)
    crop_name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(20), default='quintal')
    market = db.Column(db.String(100))
    district = db.Column(db.String(50))
    change_percent = db.Column(db.Float, default=0)
    date = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'crop_name': self.crop_name,
            'price': self.price,
            'unit': self.unit,
            'market': self.market,
            'district': self.district,
            'change_percent': self.change_percent,
            'date': self.date.isoformat()
        }

class CommunityPost(db.Model):
    __tablename__ = 'community_posts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    image_url = db.Column(db.String(255))
    likes = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    comments = db.relationship('Comment', backref='post', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'author_name': self.author.name,
            'content': self.content,
            'image_url': self.image_url,
            'likes': self.likes,
            'comments_count': len(self.comments),
            'created_at': self.created_at.isoformat()
        }

class Comment(db.Model):
    __tablename__ = 'comments'
    
    id = db.Column(db.Integer, primary_key=True)
    post_id = db.Column(db.Integer, db.ForeignKey('community_posts.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='comments')
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_name': self.user.name,
            'content': self.content,
            'created_at': self.created_at.isoformat()
        }

class Equipment(db.Model):
    __tablename__ = 'equipment'
    
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50))
    description = db.Column(db.Text)
    price_per_day = db.Column(db.Float)
    available = db.Column(db.Boolean, default=True)
    location = db.Column(db.String(100))
    image_url = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    owner = db.relationship('User', backref='equipment')
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'type': self.type,
            'description': self.description,
            'price_per_day': self.price_per_day,
            'available': self.available,
            'location': self.location,
            'image_url': self.image_url,
            'owner_name': self.owner.name,
            'owner_mobile': self.owner.mobile
        }

class WasteCollection(db.Model):
    __tablename__ = 'waste_collections'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    waste_type = db.Column(db.String(50))
    quantity = db.Column(db.Float)
    unit = db.Column(db.String(20))
    estimated_earnings = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')
    collection_date = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    user = db.relationship('User', backref='waste_collections')
    
    def to_dict(self):
        return {
            'id': self.id,
            'waste_type': self.waste_type,
            'quantity': self.quantity,
            'unit': self.unit,
            'estimated_earnings': self.estimated_earnings,
            'status': self.status,
            'collection_date': self.collection_date.isoformat() if self.collection_date else None,
            'created_at': self.created_at.isoformat()
        }

class Feedback(db.Model):
    __tablename__ = 'feedback'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'content': self.content,
            'created_at': self.created_at.isoformat()
        }
