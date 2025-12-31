@echo off
echo.
echo ========================================
echo  🧹 CLEANING BUILD
echo ========================================
echo.

cd "C:\Users\hp\ONE LAST TIME\jarvis\native_assistant"

if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo ✅ Clean complete
echo.
echo ========================================
echo  🔨 BUILDING JARVIS WITH WORKING AUTOMATION
echo ========================================
echo.

"C:\Users\hp\ONE LAST TIME\.venv\Scripts\pyinstaller.exe" jarvis_reactor.spec --noconfirm

echo.
echo ========================================
echo  ✅ BUILD COMPLETE
echo ========================================
echo.

dir dist\JARVIS_ArcReactor.exe

pause
