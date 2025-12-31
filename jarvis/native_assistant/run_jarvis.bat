@echo off
REM Quick launcher for JARVIS Native Assistant
REM This sets up the environment and runs JARVIS

echo.
echo ╔══════════════════════════════════════════════════════════╗
echo ║                                                          ║
echo ║         🤖 JARVIS Native Assistant - Starting...        ║
echo ║                                                          ║
echo ╚══════════════════════════════════════════════════════════╝
echo.

REM Check if running in virtual environment
if defined VIRTUAL_ENV (
    echo ✅ Virtual environment detected: %VIRTUAL_ENV%
) else (
    echo ℹ️  No virtual environment detected - using system Python
)

echo.
echo Starting JARVIS...
echo.

REM Run JARVIS
python jarvis_main.py

REM If JARVIS exits, pause to see any error messages
if %errorlevel% neq 0 (
    echo.
    echo ❌ JARVIS exited with an error
    echo.
    pause
)
