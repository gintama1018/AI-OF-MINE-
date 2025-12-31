@echo off
echo ========================================
echo   JARVIS Arc Reactor - Build Script
echo ========================================
echo.

REM Step 1: Create icon
echo [1/3] Creating icon...
call create_icon.bat
if not exist jarvis_icon.ico (
    echo WARNING: Icon not created, using default
)
echo.

REM Step 2: Clean previous build
echo [2/3] Cleaning previous build...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
echo.

REM Step 3: Build with PyInstaller
echo [3/3] Building executable...
echo This may take 2-3 minutes...
pyinstaller jarvis_reactor.spec

if exist dist\JARVIS_ArcReactor.exe (
    echo.
    echo ========================================
    echo   BUILD SUCCESSFUL!
    echo ========================================
    echo.
    echo Your executable is ready:
    echo   dist\JARVIS_ArcReactor.exe
    echo.
    echo File size: 
    dir dist\JARVIS_ArcReactor.exe | find "JARVIS"
    echo.
    echo To test: dist\JARVIS_ArcReactor.exe
    echo.
) else (
    echo.
    echo BUILD FAILED!
    echo Check errors above.
)

pause
