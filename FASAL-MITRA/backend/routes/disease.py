from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
import base64
import random

bp = Blueprint('disease', __name__, url_prefix='/api/disease')

@bp.route('/detect', methods=['POST'])
@jwt_required()
def detect_disease():
    """Detect plant disease from uploaded image"""
    
    # In production, this would use a ML model (TensorFlow/PyTorch)
    # For now, returning mock detection results
    
    data = request.get_json()
    image_data = data.get('image')  # Base64 encoded image
    crop_type = data.get('crop_type', 'unknown')
    
    # Mock disease detection
    diseases = [
        {
            'name': 'Leaf Blight',
            'confidence': 87.5,
            'severity': 'moderate',
            'description': 'Fungal disease affecting leaves',
            'symptoms': [
                'Brown spots on leaves',
                'Yellowing of leaf margins',
                'Premature leaf drop'
            ],
            'treatment': [
                'Remove affected leaves',
                'Apply fungicide (Mancozeb 75% WP)',
                'Improve air circulation',
                'Avoid overhead watering'
            ],
            'prevention': [
                'Use disease-resistant varieties',
                'Proper spacing between plants',
                'Regular field inspection',
                'Crop rotation'
            ]
        },
        {
            'name': 'Healthy',
            'confidence': 12.5,
            'severity': 'none',
            'description': 'Plant appears healthy'
        }
    ]
    
    # Select primary detection
    primary_detection = diseases[0]
    
    return jsonify({
        'detected': True,
        'primary_disease': primary_detection,
        'all_detections': diseases,
        'recommendations': get_treatment_recommendations(primary_detection['name'])
    }), 200

@bp.route('/common-diseases', methods=['GET'])
def get_common_diseases():
    """Get list of common diseases for a crop"""
    crop = request.args.get('crop', 'Rice')
    
    disease_database = {
        'Rice': [
            {
                'name': 'Blast Disease',
                'pathogen': 'Pyricularia oryzae',
                'symptoms': 'Diamond-shaped lesions on leaves',
                'treatment': 'Tricyclazole fungicide'
            },
            {
                'name': 'Brown Spot',
                'pathogen': 'Bipolaris oryzae',
                'symptoms': 'Brown spots with yellow halo',
                'treatment': 'Mancozeb or Copper oxychloride'
            },
            {
                'name': 'Bacterial Leaf Blight',
                'pathogen': 'Xanthomonas oryzae',
                'symptoms': 'Water-soaked lesions on leaves',
                'treatment': 'Copper-based bactericides'
            }
        ],
        'Cotton': [
            {
                'name': 'Wilt',
                'pathogen': 'Fusarium oxysporum',
                'symptoms': 'Yellowing and wilting of leaves',
                'treatment': 'Use resistant varieties, soil treatment'
            },
            {
                'name': 'Leaf Curl',
                'pathogen': 'Cotton leaf curl virus',
                'symptoms': 'Upward curling of leaves',
                'treatment': 'Control whitefly vectors'
            }
        ]
    }
    
    diseases = disease_database.get(crop, [])
    
    return jsonify({
        'crop': crop,
        'diseases': diseases
    }), 200

@bp.route('/treatment/<disease_name>', methods=['GET'])
def get_treatment_details(disease_name):
    """Get detailed treatment information for a disease"""
    
    treatments = get_treatment_recommendations(disease_name)
    
    return jsonify({
        'disease': disease_name,
        'treatment': treatments
    }), 200

def get_treatment_recommendations(disease_name):
    """Get treatment recommendations for a disease"""
    
    treatment_db = {
        'Leaf Blight': {
            'chemical_control': [
                {
                    'product': 'Mancozeb 75% WP',
                    'dosage': '2.5 g/liter',
                    'frequency': 'Every 10-15 days',
                    'precautions': 'Wear protective gear'
                },
                {
                    'product': 'Copper Oxychloride',
                    'dosage': '3 g/liter',
                    'frequency': 'Every 2 weeks',
                    'precautions': 'Do not spray during flowering'
                }
            ],
            'organic_control': [
                'Neem oil spray (5ml/liter)',
                'Trichoderma application',
                'Bordeaux mixture (1%)'
            ],
            'cultural_practices': [
                'Remove and destroy infected plant parts',
                'Improve drainage',
                'Avoid overcrowding',
                'Maintain field hygiene'
            ],
            'cost_estimate': '₹500-1000 per acre'
        }
    }
    
    return treatment_db.get(disease_name, {
        'message': 'Consult local agricultural extension officer',
        'general_tips': [
            'Identify the disease correctly',
            'Use recommended pesticides',
            'Follow safety precautions',
            'Monitor regularly'
        ]
    })

@bp.route('/upload-history', methods=['GET'])
@jwt_required()
def get_upload_history():
    """Get user's disease detection history"""
    
    # Mock history data
    history = [
        {
            'id': 1,
            'date': '2024-01-25',
            'crop': 'Rice',
            'disease_detected': 'Leaf Blight',
            'confidence': 87.5,
            'status': 'treated'
        },
        {
            'id': 2,
            'date': '2024-01-20',
            'crop': 'Cotton',
            'disease_detected': 'Healthy',
            'confidence': 95.0,
            'status': 'healthy'
        }
    ]
    
    return jsonify({'history': history}), 200
