#!/bin/bash

echo "========================================"
echo "   DISCORD BOT INSTALLER (Linux/Mac)"
echo "========================================"
echo

echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python 3.8+ first"
    exit 1
fi

echo "Python3 found! Running installer..."
python3 install.py

echo
echo "Installation complete!"
