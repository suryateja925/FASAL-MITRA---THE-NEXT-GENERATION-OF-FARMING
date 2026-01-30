from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models import CommunityPost, Comment, User
from datetime import datetime

bp = Blueprint('community', __name__, url_prefix='/api/community')

@bp.route('/posts', methods=['GET'])
def get_posts():
    """Get all community posts"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    posts = CommunityPost.query.order_by(
        CommunityPost.created_at.desc()
    ).paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'posts': [post.to_dict() for post in posts.items],
        'total': posts.total,
        'pages': posts.pages,
        'current_page': page
    }), 200

@bp.route('/posts', methods=['POST'])
@jwt_required()
def create_post():
    """Create a new community post"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if not data.get('content'):
        return jsonify({'error': 'Content is required'}), 400
    
    post = CommunityPost(
        user_id=user_id,
        content=data['content'],
        image_url=data.get('image_url')
    )
    
    db.session.add(post)
    db.session.commit()
    
    return jsonify({
        'message': 'Post created successfully',
        'post': post.to_dict()
    }), 201

@bp.route('/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    """Get a specific post with comments"""
    post = CommunityPost.query.get_or_404(post_id)
    
    return jsonify({
        'post': post.to_dict(),
        'comments': [comment.to_dict() for comment in post.comments]
    }), 200

@bp.route('/posts/<int:post_id>', methods=['DELETE'])
@jwt_required()
def delete_post(post_id):
    """Delete a post"""
    user_id = get_jwt_identity()
    post = CommunityPost.query.get_or_404(post_id)
    
    if post.user_id != user_id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    db.session.delete(post)
    db.session.commit()
    
    return jsonify({'message': 'Post deleted successfully'}), 200

@bp.route('/posts/<int:post_id>/like', methods=['POST'])
@jwt_required()
def like_post(post_id):
    """Like a post"""
    post = CommunityPost.query.get_or_404(post_id)
    post.likes += 1
    db.session.commit()
    
    return jsonify({
        'message': 'Post liked',
        'likes': post.likes
    }), 200

@bp.route('/posts/<int:post_id>/comments', methods=['POST'])
@jwt_required()
def add_comment(post_id):
    """Add a comment to a post"""
    user_id = get_jwt_identity()
    data = request.get_json()
    
    if not data.get('content'):
        return jsonify({'error': 'Content is required'}), 400
    
    post = CommunityPost.query.get_or_404(post_id)
    
    comment = Comment(
        post_id=post_id,
        user_id=user_id,
        content=data['content']
    )
    
    db.session.add(comment)
    db.session.commit()
    
    return jsonify({
        'message': 'Comment added successfully',
        'comment': comment.to_dict()
    }), 201

@bp.route('/trending', methods=['GET'])
def get_trending_topics():
    """Get trending topics in the community"""
    
    # Mock trending topics
    trending = [
        {
            'topic': 'Organic Farming',
            'posts_count': 45,
            'icon': '🌱'
        },
        {
            'topic': 'Pest Control',
            'posts_count': 38,
            'icon': '🐛'
        },
        {
            'topic': 'Market Prices',
            'posts_count': 32,
            'icon': '💰'
        },
        {
            'topic': 'Weather Updates',
            'posts_count': 28,
            'icon': '🌤️'
        }
    ]
    
    return jsonify({'trending': trending}), 200

@bp.route('/experts', methods=['GET'])
def get_expert_farmers():
    """Get list of expert farmers"""
    
    # Mock expert farmers
    experts = [
        {
            'id': 1,
            'name': 'Ramesh Kumar',
            'expertise': 'Organic Farming',
            'district': 'Krishna',
            'posts': 125,
            'followers': 450
        },
        {
            'id': 2,
            'name': 'Lakshmi Devi',
            'expertise': 'Crop Rotation',
            'district': 'Guntur',
            'posts': 98,
            'followers': 380
        }
    ]
    
    return jsonify({'experts': experts}), 200
