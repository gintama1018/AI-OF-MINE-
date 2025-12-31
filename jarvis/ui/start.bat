@echo off
echo ========================================
echo   ANANYA UI - Quick Start
echo ========================================
echo.

REM Check if backend is running
echo [1/2] Checking backend server...
curl -s http://127.0.0.1:5000/api/stats >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ Backend is running
) else (
    echo × Backend not running
    echo.
    echo Starting backend server...
    cd ..
    start "ANANYA Backend" cmd /k "python backend_server.py"
    echo Waiting for backend to start...
    timeout /t 5 /nobreak >nul
)

echo.
echo [2/2] Opening UI...
start index.html

echo.
echo ========================================
echo   ANANYA UI Started!
echo ========================================
echo.
echo Backend: http://127.0.0.1:5000
echo UI:      Opening in browser...
echo.
echo Press any key to exit...
pause >nul
