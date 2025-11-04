#!/bin/bash
# Speed Typing Master Launcher

echo "🎮 Launching Speed Typing Master..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "✓ Python $PYTHON_VERSION detected"

# Check if pygame is installed (optional)
if python3 -c "import pygame" &> /dev/null; then
    echo "✓ pygame installed - Sound effects available"
else
    echo "⚠ pygame not installed - Using basic system beeps"
    echo "  To install: pip install pygame numpy"
fi

echo ""
echo "Starting game..."
echo ""

# Run the game
python3 typing_game.py
