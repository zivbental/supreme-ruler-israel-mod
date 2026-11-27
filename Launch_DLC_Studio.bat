@echo off
title Israel 1948 DLC Studio & Launcher
cd /d "%~dp0"
echo Starting Israel 1948 DLC Studio on http://127.0.0.1:8748/ ...
python studio/server.py
if errorlevel 1 (
    echo.
    echo Failed to start DLC Studio. Ensure Python 3.10+ and Pillow are installed.
    pause
)
