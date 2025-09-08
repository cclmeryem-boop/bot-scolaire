#!/bin/bash

echo "========================================"
echo "   STARTING DISCORD BOT"
echo "========================================"
echo

echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    echo "Please install Python 3.8+ first"
    exit 1
fi

echo "Python3 found! Starting bot..."
echo
echo "Press Ctrl+C to stop the bot"
echo "========================================"
echo

python3 main.py

echo
echo "Bot stopped."
