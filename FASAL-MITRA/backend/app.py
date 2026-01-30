from flask import Flask, jsonify
from flask_cors import CORS
from datetime import timedelta
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import extensions
from extensions import db, bcrypt, jwt

# Create Flask app
app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///fasal_mitra.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=7)

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)

# Import models (after db is defined)
with app.app_context():
    import models
    
    # Import and register routes
    from routes import auth, weather, market, soil, crops, disease, community, rental, waste
    
    app.register_blueprint(auth.bp)
    app.register_blueprint(weather.bp)
    app.register_blueprint(market.bp)
    app.register_blueprint(soil.bp)
    app.register_blueprint(crops.bp)
    app.register_blueprint(disease.bp)
    app.register_blueprint(community.bp)
    app.register_blueprint(rental.bp)
    app.register_blueprint(waste.bp)

@app.route('/')
def index():
    return jsonify({
        'message': 'FASAL MITRA API',
        'version': '1.0.0',
        'status': 'running'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
