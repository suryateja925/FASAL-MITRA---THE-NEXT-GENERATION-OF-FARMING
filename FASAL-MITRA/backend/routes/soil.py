from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import SoilPassport, User
from datetime import datetime

bp = Blueprint('soil', __name__, url_prefix='/api/soil')

@bp.route('/passport', methods=['GET'])
@jwt_required()
def get_soil_passport():
    user_id = get_jwt_identity()
    
    passport = SoilPassport.query.filter_by(user_id=user_id).first()
    
    if not passport:
        # Return default/mock data if no passport exists
        return jsonify({
            'message': 'No soil passport found',
            'has_passport': False,
            'mock_data': get_mock_soil_data()
        }), 200
    
    return jsonify({
        'has_passport': True,
        'passport': passport.to_dict()
    }), 200

@bp.route('/passport', methods=['POST'])
@jwt_required()
def create_soil_passport():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Check if passport already exists
    existing = SoilPassport.query.filter_by(user_id=user_id).first()
    if existing:
        return jsonify({'error': 'Soil passport already exists. Use PUT to update.'}), 400
    
    # Calculate health score based on parameters
    health_score = calculate_soil_health(data)
    
    # Get recommended crops
    recommended_crops = get_recommended_crops(data)
    
    passport = SoilPassport(
        user_id=user_id,
        land_area=data.get('land_area'),
        soil_type=data.get('soil_type'),
        ph_level=data.get('ph_level'),
        nitrogen=data.get('nitrogen'),
        phosphorus=data.get('phosphorus'),
        potassium=data.get('potassium'),
        organic_carbon=data.get('organic_carbon'),
        health_score=health_score,
        recommended_crops=recommended_crops
    )
    
    db.session.add(passport)
    db.session.commit()
    
    return jsonify({
        'message': 'Soil passport created successfully',
        'passport': passport.to_dict()
    }), 201

@bp.route('/passport', methods=['PUT'])
@jwt_required()
def update_soil_passport():
    user_id = get_jwt_identity()
    data = request.get_json()
    
    passport = SoilPassport.query.filter_by(user_id=user_id).first()
    
    if not passport:
        return jsonify({'error': 'Soil passport not found'}), 404
    
    # Update fields
    if 'land_area' in data:
        passport.land_area = data['land_area']
    if 'soil_type' in data:
        passport.soil_type = data['soil_type']
    if 'ph_level' in data:
        passport.ph_level = data['ph_level']
    if 'nitrogen' in data:
        passport.nitrogen = data['nitrogen']
    if 'phosphorus' in data:
        passport.phosphorus = data['phosphorus']
    if 'potassium' in data:
        passport.potassium = data['potassium']
    if 'organic_carbon' in data:
        passport.organic_carbon = data['organic_carbon']
    
    # Recalculate health score
    passport.health_score = calculate_soil_health(data)
    passport.recommended_crops = get_recommended_crops(data)
    passport.last_tested = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify({
        'message': 'Soil passport updated successfully',
        'passport': passport.to_dict()
    }), 200

def calculate_soil_health(data):
    """Calculate soil health score (0-100) based on parameters"""
    score = 50  # Base score
    
    # pH level (optimal: 6.0-7.5)
    ph = data.get('ph_level', 7.0)
    if 6.0 <= ph <= 7.5:
        score += 15
    elif 5.5 <= ph < 6.0 or 7.5 < ph <= 8.0:
        score += 10
    else:
        score += 5
    
    # NPK levels (simplified scoring)
    if data.get('nitrogen', 0) > 200:
        score += 10
    if data.get('phosphorus', 0) > 15:
        score += 10
    if data.get('potassium', 0) > 150:
        score += 10
    
    # Organic carbon
    if data.get('organic_carbon', 0) > 0.5:
        score += 15
    
    return min(score, 100)

def get_recommended_crops(data):
    """Get recommended crops based on soil parameters"""
    soil_type = data.get('soil_type', '').lower()
    ph = data.get('ph_level', 7.0)
    
    crops = []
    
    # Rice - prefers slightly acidic to neutral, clayey soil
    if 5.5 <= ph <= 7.0 and 'clay' in soil_type:
        crops.append({'name': 'Rice', 'emoji': '🌾', 'suitability': 'Best'})
    
    # Cotton - prefers slightly alkaline, well-drained soil
    if 6.5 <= ph <= 8.0:
        crops.append({'name': 'Cotton', 'emoji': '🌿', 'suitability': 'Good'})
    
    # Sugarcane - prefers slightly acidic to neutral
    if 6.0 <= ph <= 7.5:
        crops.append({'name': 'Sugarcane', 'emoji': '🎋', 'suitability': 'Good'})
    
    # Default crops if none match
    if not crops:
        crops = [
            {'name': 'Rice', 'emoji': '🌾', 'suitability': 'Moderate'},
            {'name': 'Wheat', 'emoji': '🌾', 'suitability': 'Moderate'}
        ]
    
    return crops

def get_mock_soil_data():
    """Return mock soil passport data"""
    return {
        'land_area': 5.0,
        'soil_type': 'Clay Loam',
        'ph_level': 6.8,
        'nitrogen': 250,
        'phosphorus': 18,
        'potassium': 180,
        'organic_carbon': 0.65,
        'health_score': 82,
        'recommended_crops': [
            {'name': 'Rice', 'emoji': '🌾', 'suitability': 'Best'},
            {'name': 'Cotton', 'emoji': '🌿', 'suitability': 'Good'},
            {'name': 'Sugarcane', 'emoji': '🎋', 'suitability': 'Good'}
        ],
        'last_tested': datetime.utcnow().isoformat()
    }
