# 🚀 Server Deployment Guide

This guide will help you deploy your Discord bot on different types of servers.

## 📋 Prerequisites

- Python 3.8 or higher
- Discord bot token
- Server with internet access

## 🖥️ Windows Server

### Method 1: Direct Execution
```bash
# 1. Run the installer
python install.py

# 2. Edit .env file with your bot token
# 3. Run the bot
python main.py
```

### Method 2: Windows Service (Advanced)
1. Install NSSM (Non-Sucking Service Manager)
2. Create service: `nssm install DiscordBot python.exe main.py`
3. Start service: `nssm start DiscordBot`

## 🐧 Linux Server (Ubuntu/Debian)

### Quick Setup
```bash
# 1. Update system
sudo apt update && sudo apt upgrade -y

# 2. Install Python and pip
sudo apt install python3 python3-pip -y

# 3. Run installer
python3 install.py

# 4. Edit .env file
nano .env

# 5. Start bot
python3 main.py
```

### Production Setup with systemd
```bash
# 1. Install as systemd service
sudo cp discord-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable discord-bot
sudo systemctl start discord-bot

# 2. Check status
sudo systemctl status discord-bot

# 3. View logs
sudo journalctl -u discord-bot -f
```

## 🍎 macOS Server

```bash
# 1. Install Python (if not installed)
brew install python3

# 2. Run installer
python3 install.py

# 3. Edit .env file
nano .env

# 4. Start bot
python3 main.py
```

## ☁️ Cloud Deployment

### DigitalOcean Droplet
```bash
# 1. Create Ubuntu droplet
# 2. SSH into server
ssh root@your-server-ip

# 3. Follow Linux setup above
```

### AWS EC2
```bash
# 1. Launch Ubuntu instance
# 2. Configure security groups (allow SSH)
# 3. SSH into instance
ssh -i your-key.pem ubuntu@your-instance-ip

# 4. Follow Linux setup above
```

### VPS (Any Provider)
```bash
# 1. Get server access
# 2. Install Python 3.8+
# 3. Upload your bot files
# 4. Run installer
python3 install.py
# 5. Configure and start
```

## 🔧 Configuration

### Environment Variables (.env)
```env
DISCORD_BOT_TOKEN=your_actual_bot_token_here
BOT_PREFIX=!
GREET_CHANNEL_ID=0
```

### Discord Bot Setup
1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create new application
3. Go to "Bot" section
4. Copy token
5. Enable "Server Members Intent"
6. Invite bot to server with proper permissions

## 🛡️ Security Best Practices

### Server Security
- Use SSH keys instead of passwords
- Keep system updated
- Use firewall (ufw/iptables)
- Run bot as non-root user

### Bot Security
- Never share your bot token
- Use environment variables for secrets
- Regularly rotate bot token
- Monitor bot logs

## 📊 Monitoring

### Check Bot Status
```bash
# Linux with systemd
sudo systemctl status discord-bot

# View logs
sudo journalctl -u discord-bot -f

# Manual check
ps aux | grep python
```

### Health Check
```bash
# Run test script
python3 test_bot.py
```

## 🔄 Updates

### Update Bot Code
```bash
# 1. Stop bot
sudo systemctl stop discord-bot

# 2. Update code
git pull  # or upload new files

# 3. Restart bot
sudo systemctl start discord-bot
```

### Update Dependencies
```bash
pip3 install -r requirements.txt --upgrade
```

## 🆘 Troubleshooting

### Common Issues

**Bot not starting:**
- Check Python version: `python3 --version`
- Check dependencies: `pip3 list`
- Check .env file: `cat .env`

**Permission errors:**
- Check file permissions: `ls -la`
- Check bot permissions in Discord
- Check systemd service permissions

**Connection issues:**
- Check internet connection
- Check firewall settings
- Verify bot token

### Logs
```bash
# System logs
sudo journalctl -u discord-bot

# Application logs
tail -f bot.log  # if you add logging
```

## 📞 Support

If you encounter issues:
1. Check the logs
2. Run the test script
3. Verify configuration
4. Check Discord bot permissions
5. Ensure server has internet access

## 🎯 Performance Tips

- Use systemd for auto-restart
- Monitor memory usage
- Keep logs clean
- Use process managers (PM2, supervisor)
- Regular backups of configuration
