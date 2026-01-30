@echo off
echo ====================================
echo FASAL MITRA - Starting Backend
echo ====================================
echo.

cd /d "%~dp0backend"

echo Starting Flask server...
echo Backend will run on http://localhost:5000
echo.
echo Press Ctrl+C to stop the server
echo ====================================
echo.

python app.py

pause
