@echo off
REM Speed Typing Master Launcher for Windows

echo.
echo ⚡ Launching Speed Typing Master...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is not installed. Please install Python 3.7 or higher.
    pause
    exit /b 1
)

echo ✓ Python detected

REM Check if pygame is installed (optional)
python -c "import pygame" >nul 2>&1
if %errorlevel% equ 0 (
    echo ✓ pygame installed - Sound effects available
) else (
    echo ⚠ pygame not installed - Using basic system beeps
    echo   To install: pip install pygame numpy
)

echo.
echo Starting game...
echo.

REM Run the game
python typing_game.py

pause
