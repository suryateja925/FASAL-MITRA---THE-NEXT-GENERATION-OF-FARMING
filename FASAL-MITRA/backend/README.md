# FASAL MITRA Backend API

A comprehensive Python Flask backend for the FASAL MITRA farmer application.

## Features

- 🔐 **Authentication** - JWT-based user authentication
- 🌤️ **Weather Integration** - Real-time weather data and forecasts
- 💰 **Market Prices** - Live crop market prices
- 🌱 **Soil Passport** - Soil health tracking and analysis
- 🤖 **AI Crop Recommendations** - Smart crop suggestions
- 🔬 **Disease Detection** - Plant disease identification
- 👥 **Community Features** - Farmer social network
- 🚜 **Equipment Rental** - Agricultural equipment marketplace
- ♻️ **Waste to Energy** - Waste collection and earnings tracking

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. **Clone or navigate to the backend directory**
```bash
cd backend
```

2. **Create virtual environment**
```bash
python -m venv venv
```

3. **Activate virtual environment**
- Windows:
```bash
venv\Scripts\activate
```
- Linux/Mac:
```bash
source venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

5. **Configure environment variables**
```bash
copy .env.example .env
```
Edit `.env` file with your configuration.

6. **Initialize database**
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

7. **Run the application**
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile (requires JWT)
- `PUT /api/auth/profile` - Update profile (requires JWT)

### Weather
- `GET /api/weather/current?city=Vijayawada` - Get current weather
- `GET /api/weather/forecast?city=Vijayawada` - Get 7-day forecast
- `GET /api/weather/alerts?district=Krishna` - Get weather alerts

### Market Prices
- `GET /api/market/prices` - Get all market prices
- `GET /api/market/prices/<crop_name>` - Get specific crop price
- `GET /api/market/trending` - Get trending crops
- `GET /api/market/history/<crop_name>` - Get price history

### Soil Passport
- `GET /api/soil/passport` - Get soil passport (requires JWT)
- `POST /api/soil/passport` - Create soil passport (requires JWT)
- `PUT /api/soil/passport` - Update soil passport (requires JWT)

### Crop Recommendations
- `POST /api/crops/recommend` - Get AI crop recommendations (requires JWT)
- `GET /api/crops/calendar?crop=Rice` - Get crop calendar
- `GET /api/crops/tips/<crop_name>` - Get farming tips

### Disease Detection
- `POST /api/disease/detect` - Detect plant disease (requires JWT)
- `GET /api/disease/common-diseases?crop=Rice` - Get common diseases
- `GET /api/disease/treatment/<disease_name>` - Get treatment details

### Community
- `GET /api/community/posts` - Get all posts
- `POST /api/community/posts` - Create post (requires JWT)
- `POST /api/community/posts/<id>/like` - Like post (requires JWT)
- `POST /api/community/posts/<id>/comments` - Add comment (requires JWT)

### Equipment Rental
- `GET /api/rental/equipment` - Get available equipment
- `POST /api/rental/equipment` - Add equipment (requires JWT)
- `POST /api/rental/equipment/<id>/book` - Book equipment (requires JWT)

### Waste to Energy
- `POST /api/waste/submit` - Submit waste collection (requires JWT)
- `GET /api/waste/history` - Get collection history (requires JWT)
- `GET /api/waste/rates` - Get current rates

## Project Structure

```
backend/
├── app.py                 # Main application file
├── models.py              # Database models
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── routes/
│   ├── auth.py           # Authentication routes
│   ├── weather.py        # Weather API routes
│   ├── market.py         # Market prices routes
│   ├── soil.py           # Soil passport routes
│   ├── crops.py          # Crop recommendations
│   ├── disease.py        # Disease detection
│   ├── community.py      # Community features
│   ├── rental.py         # Equipment rental
│   └── waste.py          # Waste management
└── README.md             # This file
```

## Testing the API

### Using curl

**Register a user:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d "{\"name\":\"Ramaiah\",\"mobile\":\"9876543210\",\"password\":\"password123\",\"district\":\"Krishna\"}"
```

**Login:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"mobile\":\"9876543210\",\"password\":\"password123\"}"
```

**Get weather:**
```bash
curl http://localhost:5000/api/weather/current?city=Vijayawada
```

## Database

The application uses SQLite by default. To use PostgreSQL or MySQL, update the `DATABASE_URL` in `.env`:

**PostgreSQL:**
```
DATABASE_URL=postgresql://username:password@localhost/fasal_mitra
```

**MySQL:**
```
DATABASE_URL=mysql://username:password@localhost/fasal_mitra
```

## Production Deployment

1. Set `FLASK_ENV=production` in `.env`
2. Change `JWT_SECRET_KEY` to a secure random string
3. Use a production database (PostgreSQL/MySQL)
4. Use a production WSGI server like Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## License

MIT License

## Support

For issues and questions, please contact the development team.
