#!/usr/bin/env python3
"""
Test script to verify bot configuration
"""

import os
import sys
from dotenv import load_dotenv

def test_environment():
    """Test if environment is properly configured"""
    print("🔍 Testing bot environment...")
    
    # Load .env file
    load_dotenv()
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        return False
    
    # Check if token is set
    token = os.getenv('DISCORD_BOT_TOKEN')
    if not token or token == 'your_bot_token_here':
        print("❌ Discord bot token not set in .env file!")
        print("   Please edit .env file and add your bot token")
        return False
    
    print("✅ .env file found and token is set")
    return True

def test_dependencies():
    """Test if all required packages are installed"""
    print("\n📦 Testing dependencies...")
    
    required_packages = ['discord', 'dotenv']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("   Run: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies are installed")
    return True

def test_main_file():
    """Test if main.py exists and is valid"""
    print("\n🤖 Testing main.py...")
    
    if not os.path.exists('main.py'):
        print("❌ main.py not found!")
        return False
    
    try:
        # Try to import main.py to check for syntax errors
        import main
        print("✅ main.py is valid")
        return True
    except Exception as e:
        print(f"❌ main.py has errors: {e}")
        return False

def main():
    print("=" * 50)
    print("🧪 DISCORD BOT TEST")
    print("=" * 50)
    
    tests = [
        test_environment,
        test_dependencies,
        test_main_file
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 TEST RESULTS: {passed}/{total} tests passed")
    print("=" * 50)
    
    if passed == total:
        print("🎉 All tests passed! Your bot is ready to run!")
        print("   Run: python main.py")
    else:
        print("❌ Some tests failed. Please fix the issues above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
