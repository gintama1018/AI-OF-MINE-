@echo off
REM JARVIS Native Assistant - Build Script
REM Creates standalone Windows executable

echo ====================================
echo   JARVIS - Building Executable
echo ====================================
echo.

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing PyInstaller...
    pip install pyinstaller
)

echo.
echo Building JARVIS.exe...
echo.

REM Build with PyInstaller
pyinstaller jarvis.spec --clean

echo.
echo ====================================
if exist "dist\JARVIS.exe" (
    echo   ✅ Build Successful!
    echo   📦 Executable: dist\JARVIS.exe
    echo.
    echo   To run JARVIS:
    echo   1. Double-click dist\JARVIS.exe
    echo   2. Say "Hey Jarvis" to activate
) else (
    echo   ❌ Build Failed
    echo   Check the output above for errors
)
echo ====================================

pause
