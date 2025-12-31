@echo off
echo ================================================================
echo   🤖 STARTING JARVIS WITH UI OVERLAY
echo ================================================================
echo.
echo   💡 What you should see:
echo      ✓ UI overlay appears (bottom-right corner)
echo      ✓ Stays on top of ALL windows
echo      ✓ Animated pulsing orb
echo.
echo   🎤 How to use:
echo      1. Say "Hey Jarvis" to activate
echo      2. Speak your command
echo      3. UI changes color (green → orange → blue)
echo      4. JARVIS responds and executes
echo.
echo   🖱️ UI Controls:
echo      - Drag anywhere to reposition
echo      - Stays on top automatically (PIP mode)
echo      - Close window to stop JARVIS
echo.
echo   Press Ctrl+C to stop JARVIS
echo.
echo ================================================================
echo.

cd "%~dp0native_assistant"
python jarvis_main.py
