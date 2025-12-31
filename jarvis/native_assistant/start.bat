@echo off
REM Quick Start Script for JARVIS Native Assistant

echo ====================================
echo   🤖 JARVIS Native Assistant
echo ====================================
echo.

REM Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found! Please install Python 3.10+
    pause
    exit /b 1
)

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ====================================
echo   ✅ Setup Complete!
echo ====================================
echo.
echo Starting JARVIS...
echo Say "Hey Jarvis" to activate
echo Press Ctrl+C to stop
echo.

REM Start JARVIS
python jarvis_main.py

pause
