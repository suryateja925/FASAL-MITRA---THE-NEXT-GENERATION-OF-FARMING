from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import Equipment, User

bp = Blueprint('rental', __name__, url_prefix='/api/rental')

@bp.route('/equipment', methods=['GET'])
def get_equipment():
    """Get available equipment for rent"""
    location = request.args.get('location')
    equipment_type = request.args.get('type')
    
    query = Equipment.query.filter_by(available=True)
    
    if location:
        query = query.filter_by(location=location)
    if equipment_type:
        query = query.filter_by(type=equipment_type)
    
    equipment_list = query.all()
    
    return jsonify({
        'equipment': [eq.to_dict() for eq in equipment_list]
    }), 200

@bp.route('/equipment', methods=['POST'])
@jwt_required()
def add_equipment():
    """Add equipment for rent"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    equipment = Equipment(
        owner_id=user_id,
        name=data['name'],
        type=data.get('type'),
        description=data.get('description'),
        price_per_day=data['price_per_day'],
        location=data.get('location'),
        image_url=data.get('image_url')
    )
    
    db.session.add(equipment)
    db.session.commit()
    
    return jsonify({
        'message': 'Equipment added successfully',
        'equipment': equipment.to_dict()
    }), 201

@bp.route('/equipment/<int:equipment_id>', methods=['GET'])
def get_equipment_details(equipment_id):
    """Get equipment details"""
    equipment = Equipment.query.get_or_404(equipment_id)
    
    return jsonify(equipment.to_dict()), 200

@bp.route('/equipment/<int:equipment_id>/book', methods=['POST'])
@jwt_required()
def book_equipment(equipment_id):
    """Book equipment"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    equipment = Equipment.query.get_or_404(equipment_id)
    
    if not equipment.available:
        return jsonify({'error': 'Equipment not available'}), 400
    
    # In production, create a booking record
    # For now, just mark as unavailable
    equipment.available = False
    db.session.commit()
    
    return jsonify({
        'message': 'Equipment booked successfully',
        'booking_details': {
            'equipment_id': equipment_id,
            'equipment_name': equipment.name,
            'start_date': data.get('start_date'),
            'end_date': data.get('end_date'),
            'total_cost': equipment.price_per_day * data.get('days', 1)
        }
    }), 200

@bp.route('/categories', methods=['GET'])
def get_equipment_categories():
    """Get equipment categories"""
    
    categories = [
        {
            'name': 'Tractors',
            'icon': '🚜',
            'count': 25,
            'avg_price': 1500
        },
        {
            'name': 'Harvesters',
            'icon': '🌾',
            'count': 15,
            'avg_price': 2000
        },
        {
            'name': 'Sprayers',
            'icon': '💦',
            'count': 30,
            'avg_price': 500
        },
        {
            'name': 'Tillers',
            'icon': '⚙️',
            'count': 20,
            'avg_price': 800
        }
    ]
    
    return jsonify({'categories': categories}), 200
