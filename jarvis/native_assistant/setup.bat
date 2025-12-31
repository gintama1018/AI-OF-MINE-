@echo off
REM ========================================
REM  JARVIS Native Assistant - Setup
REM  Complete installation and testing
REM ========================================

echo.
echo ========================================
echo   🤖 JARVIS Native Assistant Setup
echo ========================================
echo.

REM Check Python
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python not found!
    echo Please install Python 3.10 or higher from python.org
    pause
    exit /b 1
)
python --version
echo ✅ Python found
echo.

REM Check pip
echo [2/5] Checking pip...
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip not found!
    pause
    exit /b 1
)
echo ✅ pip found
echo.

REM Install dependencies
echo [3/5] Installing dependencies...
echo This may take a few minutes...
echo.
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo ❌ Failed to install some dependencies
    echo.
    echo Common issues:
    echo - PyAudio: Try: pip install pipwin ^&^& pipwin install pyaudio
    echo - Visual C++: Download from Microsoft
    echo.
    pause
    exit /b 1
)
echo.
echo ✅ All dependencies installed
echo.

REM Check .env file
echo [4/5] Checking configuration...
if not exist "..\\.env" (
    echo ⚠️ .env file not found in parent directory
    echo Please create .env with GEMINI_API_KEY
    echo.
    pause
    exit /b 1
)
echo ✅ .env file found
echo.

REM Download wake word models
echo [5/5] Downloading wake word models...
echo This happens automatically on first run
echo.

echo ========================================
echo   ✅ Setup Complete!
echo ========================================
echo.
echo 📋 Next Steps:
echo.
echo 1. Quick Test:
echo    python test_components.py
echo.
echo 2. Start JARVIS:
echo    python jarvis_main.py
echo    (or double-click start.bat)
echo.
echo 3. Say "Hey Jarvis" to activate!
echo.
echo ========================================
echo.

pause
