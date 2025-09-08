# 🚀 Quick Start Guide

## One-Click Installation

### Windows:
1. Double-click `install.bat`
2. Edit `.env` file with your bot token
3. Double-click `start_bot.bat`

### Linux/Mac:
1. Run `./install.sh`
2. Edit `.env` file with your bot token
3. Run `./start_bot.sh`

## Manual Installation

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create .env file
echo "DISCORD_BOT_TOKEN=your_token_here" > .env

# 3. Run bot
python main.py
```

## What You Get

- ✅ Automatic dependency installation
- ✅ Environment file creation
- ✅ Startup scripts for easy launching
- ✅ Systemd service for Linux servers
- ✅ Test script to verify setup
- ✅ Comprehensive documentation

## Files Created

- `install.py` - Main installer script
- `install.bat` - Windows installer
- `install.sh` - Linux/Mac installer
- `start_bot.py` - Smart startup script
- `test_bot.py` - Configuration tester
- `README.md` - Complete documentation
- `DEPLOYMENT.md` - Server deployment guide

## Next Steps

1. **Get Discord Bot Token:**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Create application → Bot → Copy token

2. **Configure Bot:**
   - Edit `.env` file with your token
   - Enable "Server Members Intent" in Discord

3. **Start Bot:**
   - Windows: `start_bot.bat`
   - Linux/Mac: `./start_bot.sh`
   - Manual: `python main.py`

4. **Test Setup:**
   - Run `python test_bot.py` to verify

## Server Deployment

For production servers, see `DEPLOYMENT.md` for detailed instructions including:
- Linux systemd service setup
- Cloud deployment (AWS, DigitalOcean)
- Security best practices
- Monitoring and logging

## Support

- Check `README.md` for detailed documentation
- Run `python test_bot.py` to diagnose issues
- See `DEPLOYMENT.md` for server-specific help
