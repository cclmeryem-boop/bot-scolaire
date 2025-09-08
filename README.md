# Schoolaris Discord Bot

A Discord bot for managing student onboarding with automatic role assignment based on academic level and field of study.

## 🚀 Quick Installation (One-Click)

### For Windows:
```bash
python install.py
```

### For Linux/Mac:
```bash
python3 install.py
```

## 📋 Manual Installation

1. **Install Python 3.8+** (if not already installed)
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Create .env file** with your Discord bot token:
   ```
   DISCORD_BOT_TOKEN=your_bot_token_here
   BOT_PREFIX=!
   GREET_CHANNEL_ID=0
   ```
4. **Run the bot:**
   ```bash
   python main.py
   ```

## 🔧 Configuration

1. **Get Discord Bot Token:**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Create a new application
   - Go to "Bot" section
   - Copy the token

2. **Set up Bot Permissions:**
   - Enable "Server Members Intent" in Developer Portal
   - Invite bot with permissions: Manage Roles, Send Messages, Use Slash Commands

3. **Configure Categories:**
   - Create categories in your Discord server
   - Update category IDs in main.py

## 🎯 Features

- **Automatic Onboarding**: Users get questionnaire button when joining
- **Role Assignment**: Automatic role assignment based on academic level
- **Category Access**: Automatic access to relevant channels
- **Persistent Buttons**: Buttons work even after bot restarts
- **DM Reminders**: Automatic reminders for inactive users

## 📱 Commands

- `/questionnaire` - Start onboarding questionnaire
- `/setup confirmer: oui` - (Admin) Set up roles
- `/send_questionnaire @user` - (Admin) Send questionnaire to user

## 🛠️ Server Deployment

### Linux with systemd:
```bash
sudo cp discord-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable discord-bot
sudo systemctl start discord-bot
```

### Check bot status:
```bash
sudo systemctl status discord-bot
sudo systemctl logs discord-bot
```

## 📁 File Structure

```
schoolaris/
├── main.py              # Main bot file
├── install.py           # One-click installer
├── requirements.txt     # Python dependencies
├── .env                 # Configuration (create this)
├── start_bot.bat        # Windows startup script
├── start_bot.sh         # Linux/Mac startup script
└── discord-bot.service  # Linux systemd service
```

## ⚠️ Important Notes

- Make sure to edit `.env` file with your actual bot token
- Bot needs "Server Members Intent" enabled in Discord Developer Portal
- Bot must have proper permissions in your Discord server
- Category IDs in main.py must match your actual Discord categories

## 🆘 Troubleshooting

- **Bot not responding**: Check bot token in .env file
- **Permission errors**: Ensure bot has proper roles and permissions
- **Categories not found**: Verify category IDs in main.py
- **Slash commands not working**: Wait a few minutes for Discord to sync
"# bot-scolaire" 
"# bot-scolaire" 
