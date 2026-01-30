@echo off
echo ====================================
echo FASAL MITRA Backend Setup
echo ====================================
echo.

echo Creating virtual environment...
python -m venv venv

echo.
echo Activating virtual environment...
call venv\Scripts\activate

echo.
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo Creating .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created. Please edit it with your configuration.
) else (
    echo .env file already exists.
)

echo.
echo Initializing database...
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('Database initialized successfully!')"

echo.
echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To run the server:
echo 1. Activate virtual environment: venv\Scripts\activate
echo 2. Run: python app.py
echo.
echo The API will be available at http://localhost:5000
echo.
pause
