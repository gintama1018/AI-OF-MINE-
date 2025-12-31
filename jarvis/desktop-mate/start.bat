@echo off
echo ========================================
echo   ANANYA Desktop Mate - Starting...
echo ========================================
echo.

echo [1/2] Starting Python Backend...
cd "%~dp0"
start "ANANYA Backend" cmd /k "python backend_server.py"
timeout /t 3 /nobreak > nul

echo [2/2] Starting Desktop Mate...
start "ANANYA Desktop Mate" cmd /k "npm start"

echo.
echo ✅ Desktop Mate is starting!
echo.
echo Press any key to exit this window...
pause > nul
