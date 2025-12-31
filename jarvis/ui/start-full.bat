@echo off
title ANANYA - Full System Startup
color 0B

echo.
echo ╔════════════════════════════════════════════╗
echo ║                                            ║
echo ║        ANANYA AI ASSISTANT SYSTEM          ║
echo ║              Starting Up...                ║
echo ║                                            ║
echo ╚════════════════════════════════════════════╝
echo.

REM Navigate to jarvis directory
cd /d "%~dp0"
cd ..

echo [1/3] Starting Backend Server...
echo ────────────────────────────────────────────
start "ANANYA Backend" cmd /k "color 0A && echo ANANYA Backend Server && echo ======================== && python backend_server.py"
timeout /t 3 /nobreak >nul

echo.
echo [2/3] Starting UI Server...
echo ────────────────────────────────────────────
cd ui
start "ANANYA UI Server" cmd /k "color 0C && echo ANANYA UI Server && echo ======================== && python server.py"
timeout /t 2 /nobreak >nul

echo.
echo [3/3] Opening Browser...
echo ────────────────────────────────────────────
timeout /t 3 /nobreak >nul
start http://localhost:8080

echo.
echo ╔════════════════════════════════════════════╗
echo ║                                            ║
echo ║     ✓ ANANYA System Started Successfully   ║
echo ║                                            ║
echo ║  Backend:  http://127.0.0.1:5000          ║
echo ║  UI:       http://localhost:8080          ║
echo ║                                            ║
echo ║  Close this window to keep servers running ║
echo ║                                            ║
echo ╚════════════════════════════════════════════╝
echo.
echo Press any key to exit (servers will continue running)...
pause >nul
