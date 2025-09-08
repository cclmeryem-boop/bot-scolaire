#!/usr/bin/env python3
"""
One-click Discord Bot Installation Script
This script will install all dependencies and set up your Discord bot
"""

import os
import sys
import subprocess
import platform

def print_banner():
    print("=" * 60)
    print("🤖 DISCORD BOT INSTALLER")
    print("=" * 60)
    print("This script will install all dependencies for your Discord bot")
    print("=" * 60)

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False
    except FileNotFoundError:
        print("❌ requirements.txt not found!")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = ".env"
    if os.path.exists(env_file):
        print("✅ .env file already exists")
        return True
    
    print("\n🔧 Creating .env file...")
    env_content = """# Discord Bot Configuration
DISCORD_BOT_TOKEN=your_bot_token_here
BOT_PREFIX=!
GREET_CHANNEL_ID=0

# Instructions:
# 1. Replace 'your_bot_token_here' with your actual Discord bot token
# 2. Get your bot token from: https://discord.com/developers/applications
# 3. Set GREET_CHANNEL_ID to a specific channel ID (or leave as 0 for auto-detection)
"""
    
    try:
        with open(env_file, "w", encoding="utf-8") as f:
            f.write(env_content)
        print("✅ .env file created successfully!")
        print("⚠️  IMPORTANT: Edit .env file and add your Discord bot token!")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def create_startup_script():
    """Create startup script for easy bot launching"""
    print("\n🚀 Creating startup script...")
    
    if platform.system() == "Windows":
        script_name = "start_bot.bat"
        script_content = """@echo off
echo Starting Discord Bot...
python main.py
pause
"""
    else:
        script_name = "start_bot.sh"
        script_content = """#!/bin/bash
echo "Starting Discord Bot..."
python3 main.py
"""
    
    try:
        with open(script_name, "w", encoding="utf-8") as f:
            f.write(script_content)
        
        if platform.system() != "Windows":
            os.chmod(script_name, 0o755)
        
        print(f"✅ Startup script created: {script_name}")
        return True
    except Exception as e:
        print(f"❌ Failed to create startup script: {e}")
        return False

def create_systemd_service():
    """Create systemd service file for Linux servers"""
    if platform.system() != "Linux":
        return True
    
    print("\n🔧 Creating systemd service file...")
    service_content = """[Unit]
Description=Discord Bot
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/schoolaris
ExecStart=/usr/bin/python3 /root/schoolaris/main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
"""
    
    try:
        with open("discord-bot.service", "w", encoding="utf-8") as f:
            f.write(service_content)
        print("✅ Systemd service file created: discord-bot.service")
        print("📝 To install the service:")
        print("   sudo cp discord-bot.service /etc/systemd/system/")
        print("   sudo systemctl daemon-reload")
        print("   sudo systemctl enable discord-bot")
        print("   sudo systemctl start discord-bot")
        return True
    except Exception as e:
        print(f"❌ Failed to create systemd service: {e}")
        return False

def main():
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Create startup script
    if not create_startup_script():
        sys.exit(1)
    
    # Create systemd service (Linux only)
    create_systemd_service()
    
    print("\n" + "=" * 60)
    print("🎉 INSTALLATION COMPLETE!")
    print("=" * 60)
    print("Next steps:")
    print("1. Edit .env file and add your Discord bot token")
    print("2. Run the bot using one of these methods:")
    print("   - Windows: Double-click start_bot.bat")
    print("   - Linux/Mac: ./start_bot.sh")
    print("   - Manual: python main.py")
    print("3. For Linux servers, use the systemd service for auto-start")
    print("=" * 60)

if __name__ == "__main__":
    main()
