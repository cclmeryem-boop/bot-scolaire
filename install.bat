@echo off
echo ========================================
echo    DISCORD BOT INSTALLER (Windows)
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

echo Python found! Running installer...
python install.py

echo.
echo Installation complete! Press any key to exit...
pause >nul
