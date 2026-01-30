@echo off
echo ====================================
echo FASAL MITRA - Starting Frontend
echo ====================================
echo.

cd /d "%~dp0"

echo Starting HTTP server...
echo Frontend will run on http://localhost:8000
echo.
echo Open your browser and go to:
echo http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo ====================================
echo.

python -m http.server 8000
