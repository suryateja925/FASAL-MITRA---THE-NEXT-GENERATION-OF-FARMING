from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import WasteCollection, User

bp = Blueprint('waste', __name__, url_prefix='/api/waste')

@bp.route('/submit', methods=['POST'])
@jwt_required()
def submit_waste_collection():
    """Submit waste for collection"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # Calculate estimated earnings
    rates = {
        'crop_residue': 2,  # ₹2 per kg
        'animal_waste': 1.5,
        'organic_waste': 1
    }
    
    waste_type = data.get('waste_type', 'crop_residue')
    quantity = data.get('quantity', 0)
    rate = rates.get(waste_type, 1)
    estimated_earnings = quantity * rate
    
    collection = WasteCollection(
        user_id=user_id,
        waste_type=waste_type,
        quantity=quantity,
        unit=data.get('unit', 'kg'),
        estimated_earnings=estimated_earnings,
        status='pending'
    )
    
    db.session.add(collection)
    db.session.commit()
    
    return jsonify({
        'message': 'Waste collection request submitted',
        'collection': collection.to_dict()
    }), 201

@bp.route('/history', methods=['GET'])
@jwt_required()
def get_waste_history():
    """Get user's waste collection history"""
    user_id = get_jwt_identity()
    
    collections = WasteCollection.query.filter_by(user_id=user_id).all()
    
    return jsonify({
        'collections': [c.to_dict() for c in collections],
        'total_earnings': sum(c.estimated_earnings for c in collections if c.status == 'completed')
    }), 200

@bp.route('/rates', methods=['GET'])
def get_waste_rates():
    """Get current waste collection rates"""
    
    rates = [
        {
            'type': 'Crop Residue',
            'rate': 2.0,
            'unit': 'kg',
            'description': 'Rice straw, wheat stubble, etc.'
        },
        {
            'type': 'Animal Waste',
            'rate': 1.5,
            'unit': 'kg',
            'description': 'Cow dung, poultry litter'
        },
        {
            'type': 'Organic Waste',
            'rate': 1.0,
            'unit': 'kg',
            'description': 'Kitchen waste, garden waste'
        }
    ]
    
    return jsonify({'rates': rates}), 200
