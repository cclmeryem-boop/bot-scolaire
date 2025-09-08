#!/usr/bin/env python3
"""
Discord Bot Startup Script
This script will start your Discord bot with proper error handling
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def check_requirements():
    """Check if all requirements are met"""
    print("🔍 Checking requirements...")
    
    # Check if .env exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("   Please run the installer first: python install.py")
        return False
    
    # Check if main.py exists
    if not os.path.exists('main.py'):
        print("❌ main.py not found!")
        return False
    
    # Check if requirements are installed
    try:
        import discord
        import dotenv
        print("✅ All requirements met")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("   Please run: pip install -r requirements.txt")
        return False

def start_bot():
    """Start the Discord bot"""
    print("🚀 Starting Discord Bot...")
    print("=" * 50)
    
    try:
        # Start the bot
        subprocess.run([sys.executable, "main.py"], check=True)
    except KeyboardInterrupt:
        print("\n⏹️  Bot stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Bot crashed with error: {e}")
        print("   Check your configuration and try again")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")

def main():
    print("🤖 Discord Bot Startup Script")
    print("=" * 50)
    
    if not check_requirements():
        print("\n❌ Requirements not met. Please fix the issues above.")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print("\n✅ Ready to start bot!")
    print("   Press Ctrl+C to stop the bot")
    print("=" * 50)
    
    start_bot()

if __name__ == "__main__":
    main()
