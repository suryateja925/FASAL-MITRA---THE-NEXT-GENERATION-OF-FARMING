from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User, SoilPassport
import random

bp = Blueprint('crops', __name__, url_prefix='/api/crops')

@bp.route('/recommend', methods=['POST'])
@jwt_required()
def recommend_crops():
    """AI-powered crop recommendation based on various factors"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    district = data.get('district')
    season = data.get('season', 'kharif')
    land_size = data.get('land_size', 5)
    
    # Get user's soil data if available
    soil_passport = SoilPassport.query.filter_by(user_id=user_id).first()
    
    # Generate recommendations
    recommendations = generate_crop_recommendations(
        district=district,
        season=season,
        land_size=land_size,
        soil_data=soil_passport.to_dict() if soil_passport else None
    )
    
    return jsonify({
        'recommendations': recommendations,
        'factors_considered': {
            'district': district,
            'season': season,
            'land_size': land_size,
            'soil_health': soil_passport.health_score if soil_passport else 'Not available'
        }
    }), 200

@bp.route('/calendar', methods=['GET'])
def get_crop_calendar():
    """Get crop calendar for different seasons"""
    crop = request.args.get('crop')
    
    calendars = {
        'Rice': {
            'kharif': {
                'sowing': 'June-July',
                'harvesting': 'November-December',
                'duration': '120-150 days'
            },
            'rabi': {
                'sowing': 'November-December',
                'harvesting': 'March-April',
                'duration': '120-140 days'
            }
        },
        'Cotton': {
            'kharif': {
                'sowing': 'May-June',
                'harvesting': 'November-January',
                'duration': '150-180 days'
            }
        },
        'Sugarcane': {
            'year_round': {
                'sowing': 'October-November or February-March',
                'harvesting': '12-18 months after planting',
                'duration': '365-540 days'
            }
        }
    }
    
    if crop and crop in calendars:
        return jsonify({
            'crop': crop,
            'calendar': calendars[crop]
        }), 200
    
    return jsonify({'calendars': calendars}), 200

@bp.route('/tips/<crop_name>', methods=['GET'])
def get_crop_tips(crop_name):
    """Get farming tips for specific crop"""
    
    tips_database = {
        'Rice': {
            'watering': 'Maintain 2-3 inches of standing water during growing season',
            'fertilizer': 'Apply NPK in ratio 120:60:40 kg/hectare',
            'pest_control': 'Watch for stem borers and leaf folders',
            'best_practices': [
                'Use certified seeds',
                'Maintain proper spacing (20x15 cm)',
                'Apply organic manure before sowing',
                'Monitor water levels regularly'
            ]
        },
        'Cotton': {
            'watering': 'Requires 700-1300mm water throughout season',
            'fertilizer': 'Apply NPK in ratio 120:60:60 kg/hectare',
            'pest_control': 'Regular monitoring for bollworms and whiteflies',
            'best_practices': [
                'Use Bt cotton varieties',
                'Maintain 90x60 cm spacing',
                'Deep plowing before sowing',
                'Intercropping with pulses recommended'
            ]
        }
    }
    
    if crop_name in tips_database:
        return jsonify({
            'crop': crop_name,
            'tips': tips_database[crop_name]
        }), 200
    
    return jsonify({
        'crop': crop_name,
        'tips': {
            'message': 'Tips for this crop will be available soon',
            'best_practices': [
                'Use quality seeds',
                'Maintain proper spacing',
                'Regular monitoring',
                'Timely irrigation'
            ]
        }
    }), 200

def generate_crop_recommendations(district, season, land_size, soil_data):
    """Generate AI-based crop recommendations"""
    
    # Mock AI recommendations based on district and season
    recommendations = []
    
    if season == 'kharif':
        recommendations.append({
            'crop': 'Rice',
            'emoji': '🌾',
            'confidence': 92,
            'expected_yield': f'{land_size * 4.5:.1f} tonnes',
            'expected_profit': f'₹{land_size * 45000:.0f}',
            'water_requirement': 'High',
            'duration': '120-150 days',
            'reasons': [
                'Suitable for monsoon season',
                'High market demand',
                'Good soil compatibility'
            ]
        })
        
        recommendations.append({
            'crop': 'Cotton',
            'emoji': '🌿',
            'confidence': 85,
            'expected_yield': f'{land_size * 2.5:.1f} tonnes',
            'expected_profit': f'₹{land_size * 65000:.0f}',
            'water_requirement': 'Medium',
            'duration': '150-180 days',
            'reasons': [
                'High profit margins',
                'Suitable climate',
                'Good market price'
            ]
        })
    
    elif season == 'rabi':
        recommendations.append({
            'crop': 'Wheat',
            'emoji': '🌾',
            'confidence': 88,
            'expected_yield': f'{land_size * 3.5:.1f} tonnes',
            'expected_profit': f'₹{land_size * 35000:.0f}',
            'water_requirement': 'Medium',
            'duration': '120-140 days',
            'reasons': [
                'Suitable for winter season',
                'Stable market demand',
                'Lower water requirement'
            ]
        })
    
    # Add soil-based recommendation if soil data available
    if soil_data and soil_data.get('health_score', 0) > 75:
        recommendations.append({
            'crop': 'Groundnut',
            'emoji': '🥜',
            'confidence': 80,
            'expected_yield': f'{land_size * 2.0:.1f} tonnes',
            'expected_profit': f'₹{land_size * 55000:.0f}',
            'water_requirement': 'Low',
            'duration': '100-120 days',
            'reasons': [
                'Excellent soil health',
                'High market value',
                'Nitrogen fixing crop'
            ]
        })
    
    return recommendations
