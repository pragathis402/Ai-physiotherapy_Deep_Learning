@echo off
echo ============================================================
echo   AI-Based Physiotherapy Using Deep Learning
echo   Clinical Rehabilitation Portal with Real-Time Pose Tracking
echo ============================================================
echo.

cd /d "%~dp0"

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.10+
    pause
    exit /b 1
)

echo.
echo Starting Flask application server...
echo URL: http://localhost:5000
echo Demo Account: patient@rehab.com / password123
echo Press Ctrl+C to stop
echo.

cd backend
python app.py
pause
