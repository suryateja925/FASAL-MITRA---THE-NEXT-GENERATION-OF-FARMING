from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import MarketPrice
from datetime import datetime, timedelta
import random

bp = Blueprint('market', __name__, url_prefix='/api/market')

@bp.route('/prices', methods=['GET'])
def get_market_prices():
    district = request.args.get('district')
    crop = request.args.get('crop')
    
    query = MarketPrice.query
    
    if district:
        query = query.filter_by(district=district)
    if crop:
        query = query.filter_by(crop_name=crop)
    
    # Get latest prices (within last 24 hours)
    cutoff_time = datetime.utcnow() - timedelta(days=1)
    prices = query.filter(MarketPrice.date >= cutoff_time).all()
    
    # If no recent data, return mock data
    if not prices:
        prices = get_mock_prices(district)
        return jsonify({'prices': prices}), 200
    
    return jsonify({
        'prices': [price.to_dict() for price in prices]
    }), 200

@bp.route('/prices/<crop_name>', methods=['GET'])
def get_crop_price(crop_name):
    district = request.args.get('district', 'Krishna')
    
    price = MarketPrice.query.filter_by(
        crop_name=crop_name,
        district=district
    ).order_by(MarketPrice.date.desc()).first()
    
    if not price:
        # Return mock price
        mock_prices = {
            'Rice': 2450,
            'Corn': 1890,
            'Groundnut': 5200,
            'Cotton': 6800,
            'Sugarcane': 3200,
            'Wheat': 2100
        }
        
        return jsonify({
            'crop_name': crop_name,
            'price': mock_prices.get(crop_name, 2000),
            'unit': 'quintal',
            'market': 'Vijayawada Mandi',
            'district': district,
            'change_percent': random.uniform(-5, 5),
            'date': datetime.utcnow().isoformat()
        }), 200
    
    return jsonify(price.to_dict()), 200

@bp.route('/trending', methods=['GET'])
def get_trending_crops():
    """Get crops with highest price increases"""
    
    # Mock trending data
    trending = [
        {
            'crop_name': 'Groundnut',
            'current_price': 5200,
            'change_percent': 8.5,
            'trend': 'up'
        },
        {
            'crop_name': 'Cotton',
            'current_price': 6800,
            'change_percent': 5.2,
            'trend': 'up'
        },
        {
            'crop_name': 'Rice',
            'current_price': 2450,
            'change_percent': 3.1,
            'trend': 'up'
        }
    ]
    
    return jsonify({'trending': trending}), 200

@bp.route('/history/<crop_name>', methods=['GET'])
def get_price_history(crop_name):
    """Get price history for a crop"""
    days = int(request.args.get('days', 30))
    
    # Mock historical data
    history = []
    base_price = 2000
    
    for i in range(days):
        date = datetime.utcnow() - timedelta(days=days-i)
        price = base_price + random.randint(-200, 300)
        history.append({
            'date': date.strftime('%Y-%m-%d'),
            'price': price
        })
    
    return jsonify({
        'crop_name': crop_name,
        'history': history
    }), 200

def get_mock_prices(district=None):
    """Generate mock market prices"""
    crops = [
        {'name': 'Rice', 'emoji': '🌾', 'price': 2450, 'change': 3},
        {'name': 'Corn', 'emoji': '🌽', 'price': 1890, 'change': 0},
        {'name': 'Groundnut', 'emoji': '🥜', 'price': 5200, 'change': -2},
        {'name': 'Cotton', 'emoji': '🌿', 'price': 6800, 'change': 5},
        {'name': 'Sugarcane', 'emoji': '🎋', 'price': 3200, 'change': 2},
        {'name': 'Wheat', 'emoji': '🌾', 'price': 2100, 'change': 1}
    ]
    
    return [
        {
            'crop_name': crop['name'],
            'emoji': crop['emoji'],
            'price': crop['price'],
            'unit': 'quintal',
            'market': 'Vijayawada Mandi',
            'district': district or 'Krishna',
            'change_percent': crop['change'],
            'date': datetime.utcnow().isoformat()
        }
        for crop in crops
    ]
