@echo off
echo ====================================
echo FASAL MITRA - Quick Setup
echo ====================================
echo.

cd /d "%~dp0backend"

echo Installing Python dependencies...
echo This may take a few minutes...
echo.

pip install Flask Flask-CORS Flask-SQLAlchemy Flask-Bcrypt Flask-JWT-Extended python-dotenv requests Pillow

echo.
echo Creating .env file...
if not exist .env (
    copy .env.example .env
    echo .env file created!
) else (
    echo .env file already exists.
)

echo.
echo Initializing database...
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('Database initialized!')"

echo.
echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To start the backend, run: start-backend.bat
echo.
pause
