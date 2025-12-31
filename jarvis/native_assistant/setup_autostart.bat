@echo off
echo ========================================
echo   JARVIS - Auto-Start Setup
echo ========================================
echo.

set EXE_PATH=%~dp0dist\JARVIS_ArcReactor.exe

REM Check if exe exists
if not exist "%EXE_PATH%" (
    echo ERROR: JARVIS_ArcReactor.exe not found!
    echo Please run build_jarvis.bat first.
    pause
    exit /b 1
)

echo Found: %EXE_PATH%
echo.
echo Choose auto-start method:
echo.
echo 1. Startup Folder (Recommended - Easy to disable)
echo 2. Registry Run Key (Persistent)
echo 3. Task Scheduler (Advanced - Run with privileges)
echo 4. Remove auto-start
echo.

choice /c 1234 /n /m "Enter your choice (1-4): "

if errorlevel 4 goto :remove
if errorlevel 3 goto :task_scheduler
if errorlevel 2 goto :registry
if errorlevel 1 goto :startup_folder

:startup_folder
echo.
echo [Method 1] Adding to Startup Folder...

REM Get startup folder
set STARTUP=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup

REM Create shortcut
powershell -Command "$WS = New-Object -ComObject WScript.Shell; $SC = $WS.CreateShortcut('%STARTUP%\JARVIS_ArcReactor.lnk'); $SC.TargetPath = '%EXE_PATH%'; $SC.Description = 'JARVIS Arc Reactor UI'; $SC.Save()"

if exist "%STARTUP%\JARVIS_ArcReactor.lnk" (
    echo SUCCESS! JARVIS will now start on boot.
    echo Location: %STARTUP%\JARVIS_ArcReactor.lnk
) else (
    echo FAILED to create shortcut.
)
goto :end

:registry
echo.
echo [Method 2] Adding to Registry...

REM Add to HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Run
reg add "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "JARVIS_ArcReactor" /t REG_SZ /d "%EXE_PATH%" /f

if %errorlevel% == 0 (
    echo SUCCESS! JARVIS will now start on boot.
    echo Registry: HKCU\...\Run\JARVIS_ArcReactor
) else (
    echo FAILED to add registry key.
)
goto :end

:task_scheduler
echo.
echo [Method 3] Creating Scheduled Task...

schtasks /create /tn "JARVIS_ArcReactor" /tr "%EXE_PATH%" /sc onlogon /rl highest /f

if %errorlevel% == 0 (
    echo SUCCESS! JARVIS will now start on boot with elevated privileges.
    echo Task: JARVIS_ArcReactor
) else (
    echo FAILED to create scheduled task.
)
goto :end

:remove
echo.
echo [Remove] Removing auto-start...

REM Remove from startup folder
if exist "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\JARVIS_ArcReactor.lnk" (
    del "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\JARVIS_ArcReactor.lnk"
    echo Removed from Startup folder
)

REM Remove from registry
reg delete "HKCU\Software\Microsoft\Windows\CurrentVersion\Run" /v "JARVIS_ArcReactor" /f 2>nul
if %errorlevel% == 0 (
    echo Removed from Registry
)

REM Remove scheduled task
schtasks /delete /tn "JARVIS_ArcReactor" /f 2>nul
if %errorlevel% == 0 (
    echo Removed scheduled task
)

echo.
echo Auto-start has been removed.
goto :end

:end
echo.
echo ========================================
pause
