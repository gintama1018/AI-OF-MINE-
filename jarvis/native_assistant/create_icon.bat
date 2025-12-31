@echo off
REM Create a simple icon using PowerShell
powershell -Command "Add-Type -AssemblyName System.Drawing; $bmp = New-Object System.Drawing.Bitmap(256, 256); $g = [System.Drawing.Graphics]::FromImage($bmp); $g.FillEllipse([System.Drawing.Brushes]::Blue, 30, 30, 196, 196); $g.FillEllipse([System.Drawing.Brushes]::Cyan, 80, 80, 96, 96); $icon = [System.Drawing.Icon]::FromHandle($bmp.GetHicon()); $fs = [System.IO.File]::Create('jarvis_icon.ico'); $icon.Save($fs); $fs.Close()"

echo Icon created: jarvis_icon.ico
