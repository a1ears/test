# Remote PC Monitoring System

A Python-based monitoring system for tracking your Windows PC's health and status via Discord notifications.

## Features

- **System Monitoring**: CPU, RAM, disk space, and uptime tracking
- **Discord Integration**: Real-time notifications and status updates
- **Low Disk Space Alerts**: Get warned when storage is running low
- **Activity Logging**: Local activity log of important events
- **Auto-startup**: Runs automatically when Windows boots

## Setup

### 1. Prerequisites

- Python 3.8+
- Discord server with a webhook
- Windows PC

### 2. Installation

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration

1. Copy `config_template.py` to `config.py`:
   ```bash
   cp config_template.py config.py
   ```

2. Edit `config.py` and add your Discord webhook URL:
   ```python
   DISCORD_WEBHOOK_URL = "https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
   ```

### 4. Running

```bash
# Activate virtual environment first
python monitor.py
```

## Discord Webhook Setup

1. Create a Discord server (or use existing one)
2. Create a private channel for notifications
3. Go to Channel Settings > Integrations > Webhooks
4. Create a new webhook and copy the URL
5. Add the URL to `config.py`

## Auto-startup on Windows

To run the monitoring program automatically on Windows startup:

1. Create a batch file `start_monitor.bat`:
   ```batch
   @echo off
   cd /d "C:\path\to\pc_monitor"
   venv\Scripts\python.exe monitor.py
   ```

2. Press `Win + R`, type `shell:startup`

3. Create a shortcut to `start_monitor.bat` in the startup folder

## Configuration Options

Edit `config.py` to customize:

- `DISCORD_WEBHOOK_URL`: Your Discord webhook URL
- `CHECK_INTERVAL`: How often to check system status (default: 300 seconds = 5 minutes)
- `LOW_DISK_THRESHOLD`: Disk usage percentage to trigger alerts (default: 80%)
- `COMPUTER_NAME`: Your PC name for notifications

## Monitoring Data

The system monitors:

- **CPU**: Usage percentage and core count
- **RAM**: Used/total memory and percentage
- **Disk**: Used/free space and percentage
- **Network**: Internet connectivity
- **System**: Computer name, OS version, uptime

## Activity Log

Events are logged to `activity_log.txt`:
- PC startup
- Program start/stop
- Low disk space alerts
- Errors and issues

## Security Notes

- Keep your Discord webhook URL secret
- Use a private Discord server
- Never share webhook URLs in version control
- Regularly update Windows and Python packages
- Enable two-factor authentication on your Discord account

## Planned Features

- Remote file access
- Remote application control
- Screenshot capture
- RustDesk or Remote Desktop integration
- Expanded activity logging
- Custom alerts and thresholds

## Troubleshooting

**Discord messages not sending?**
- Check webhook URL is correct
- Verify Discord server/channel permissions
- Check internet connectivity

**Program not starting?**
- Make sure Python is installed
- Verify virtual environment is activated
- Check config.py exists and has valid webhook URL

**No disk space alert?**
- Check LOW_DISK_THRESHOLD setting
- Verify disk is actually low
