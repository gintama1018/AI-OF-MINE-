@echo off
REM ========================================
REM  Clean Up Unnecessary Files
REM  Removes web app and Electron files
REM ========================================

echo.
echo ========================================
echo   🧹 JARVIS Cleanup Script
echo ========================================
echo.
echo This will remove unnecessary files:
echo   - Electron/desktop-mate files
echo   - React/web app files
echo   - Node.js dependencies
echo   - Old documentation
echo.
echo ⚠️  WARNING: This cannot be undone!
echo.

set /p confirm="Are you sure? (yes/no): "

if /i not "%confirm%"=="yes" (
    echo.
    echo ❌ Cleanup cancelled
    pause
    exit /b 0
)

echo.
echo 🧹 Starting cleanup...
echo.

cd ..

REM Remove Electron/Desktop Mate
if exist "desktop-mate" (
    echo Removing desktop-mate...
    rmdir /s /q "desktop-mate"
    echo ✅ desktop-mate removed
)

REM Remove React App
if exist "ananya-react" (
    echo Removing ananya-react...
    rmdir /s /q "ananya-react"
    echo ✅ ananya-react removed
)

REM Remove apps folder (web/desktop)
if exist "apps" (
    echo Removing apps folder...
    rmdir /s /q "apps"
    echo ✅ apps removed
)

REM Remove UI folder
if exist "ui" (
    echo Removing ui folder...
    rmdir /s /q "ui"
    echo ✅ ui removed
)

REM Remove Node.js files
if exist "node_modules" (
    echo Removing node_modules...
    rmdir /s /q "node_modules"
    echo ✅ node_modules removed
)

if exist "package.json" (
    echo Removing package.json...
    del /q "package.json"
    echo ✅ package.json removed
)

if exist "package-lock.json" (
    del /q "package-lock.json"
    echo ✅ package-lock.json removed
)

if exist "turbo.json" (
    del /q "turbo.json"
    echo ✅ turbo.json removed
)

REM Remove old documentation (keep important ones)
echo Removing old documentation...

for %%f in (
    PHASE_1_COMPLETE.md
    PHASE_2_COMPLETE.md
    MODERN_UI_REDESIGN.md
    UI_FEATURES_COMPLETE.md
    ULTIMATE_UI_GUIDE.md
    ADVANCED_FEATURES_COMPLETE.md
    AUTOMATION_COMPLETE.md
    NEW_FEATURES_COMPLETE.md
    RESPONSE_CARDS_COMPLETE.md
    INTEGRATION_COMPLETE.md
    FIX_REDIRECT_URI.md
    LOADING_FREEZE_FIX.md
    REACTOR_FIX.md
    SPOTIFY_PORT_8080_FIX.md
) do (
    if exist "%%f" (
        del /q "%%f"
        echo   ✅ %%f
    )
)

REM Remove Docker files (if not using)
if exist "docker-compose.yml" (
    echo Removing docker-compose.yml...
    del /q "docker-compose.yml"
    echo ✅ docker-compose.yml removed
)

echo.
echo ========================================
echo   ✅ Cleanup Complete!
echo ========================================
echo.
echo 📊 Removed:
echo   - Electron/desktop-mate
echo   - React/web apps
echo   - Node.js dependencies
echo   - Old documentation
echo.
echo 📁 Kept:
echo   - native_assistant/ (NEW!)
echo   - services/ (core functionality)
echo   - .env (configuration)
echo   - Core documentation
echo.
echo 🚀 Your JARVIS is now leaner and faster!
echo.

pause
