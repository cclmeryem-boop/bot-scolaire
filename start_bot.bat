@echo off
title Discord Bot
echo ========================================
echo    STARTING DISCORD BOT
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo Python found! Starting bot...
echo.
echo Press Ctrl+C to stop the bot
echo ========================================
echo.

python main.py

echo.
echo Bot stopped. Press any key to exit...
pause >nul