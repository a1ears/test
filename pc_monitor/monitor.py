#!/usr/bin/env python3
"""
PC Monitoring System - Sends system status to Discord webhook
"""

import os
import sys
import json
import time
import platform
import logging
from datetime import datetime
from pathlib import Path

import psutil
import requests

try:
    from config import *
except ImportError:
    print("ERROR: config.py not found. Copy config_template.py to config.py and add your Discord webhook URL.")
    sys.exit(1)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='[%(asctime)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def log_activity(message):
    logging.info(message)
    print(message)

def send_discord_notification(title, fields, color=3447003):
    """Send formatted embed to Discord webhook"""
    try:
        data = {
            "embeds": [{
                "title": title,
                "color": color,
                "fields": fields,
                "timestamp": datetime.utcnow().isoformat() + "Z"
            }]
        }
        response = requests.post(DISCORD_WEBHOOK_URL, json=data, timeout=10)
        return response.status_code == 204
    except Exception as e:
        log_activity(f"ERROR: Failed to send Discord notification: {e}")
        return False

def get_cpu_info():
    """Get CPU usage and info"""
    return {
        "name": "name",
        "value": platform.processor() or "Unknown",
        "inline": False
    }, {
        "name": "Usage",
        "value": f"{psutil.cpu_percent(interval=1)}%",
        "inline": False
    }, {
        "name": "Cores",
        "value": str(psutil.cpu_count(logical=True)),
        "inline": False
    }

def get_memory_info():
    """Get RAM usage"""
    memory = psutil.virtual_memory()
    used_gb = memory.used / (1024**3)
    total_gb = memory.total / (1024**3)
    return {
        "name": "RAM Usage",
        "value": f"{used_gb:.1f} GB / {total_gb:.1f} GB ({memory.percent}%)",
        "inline": False
    }

def get_disk_info():
    """Get disk usage for C: drive"""
    disk = psutil.disk_usage('C:\\' if platform.system() == 'Windows' else '/')
    used_gb = disk.used / (1024**3)
    total_gb = disk.total / (1024**3)
    free_gb = disk.free / (1024**3)
    return {
        "name": "Disk Space",
        "value": f"{free_gb:.1f} GB Free / {total_gb:.1f} GB Total ({disk.percent}% used)",
        "inline": False
    }

def get_system_info():
    """Get Windows version and computer name"""
    return {
        "name": "Computer Name",
        "value": platform.node(),
        "inline": True
    }, {
        "name": "OS",
        "value": f"{platform.system()} {platform.release()}",
        "inline": True
    }

def check_internet():
    """Check internet connectivity"""
    try:
        requests.get("https://www.google.com", timeout=3)
        return True
    except:
        return False

def send_startup_notification():
    """Send PC startup notification"""
    log_activity("PC started")

    fields = [
        {"name": "Status", "value": "🟢 Online", "inline": False},
        *get_system_info(),
        {"name": "Uptime", "value": f"{psutil.boot_time()}", "inline": False},
        get_memory_info(),
        get_disk_info(),
    ]

    send_discord_notification("💻 PC Successfully Started", fields, color=65280)
    log_activity("Startup notification sent to Discord")

def send_status_update():
    """Send periodic status update"""
    cpu_info = get_cpu_info()
    memory = get_memory_info()
    disk = get_disk_info()
    uptime = time.time() - psutil.boot_time()
    uptime_hours = int(uptime // 3600)

    fields = [
        {"name": "Status", "value": "🟢 Online", "inline": False},
        cpu_info[1],
        memory,
        disk,
        {"name": "Uptime", "value": f"{uptime_hours} hours", "inline": False},
        {"name": "Internet", "value": "🟢 Connected" if check_internet() else "🔴 Offline", "inline": False},
    ]

    send_discord_notification("📊 System Status Update", fields, color=3447003)

def check_disk_space():
    """Alert if disk space is low"""
    disk = psutil.disk_usage('C:\\' if platform.system() == 'Windows' else '/')
    if disk.percent > 80:
        free_gb = disk.free / (1024**3)
        fields = [
            {"name": "Drive", "value": "C:", "inline": True},
            {"name": "Available", "value": f"{free_gb:.1f} GB", "inline": True},
            {"name": "Usage", "value": f"{disk.percent}%", "inline": False},
        ]
        send_discord_notification("⚠️ Low Disk Space Warning", fields, color=16776960)
        log_activity(f"Low disk space alert: {disk.percent}% used")

def main():
    """Main monitoring loop"""
    log_activity("Monitoring program started")

    if not DISCORD_WEBHOOK_URL or "YOUR_DISCORD" in DISCORD_WEBHOOK_URL:
        log_activity("ERROR: Discord webhook URL not configured. Please set DISCORD_WEBHOOK_URL in config.py")
        return

    send_startup_notification()
    last_status_time = time.time()

    try:
        while True:
            time.sleep(CHECK_INTERVAL)
            current_time = time.time()

            check_disk_space()

            if current_time - last_status_time >= CHECK_INTERVAL:
                send_status_update()
                last_status_time = current_time

    except KeyboardInterrupt:
        log_activity("Monitoring program stopped by user")
    except Exception as e:
        log_activity(f"CRITICAL ERROR: {e}")
        fields = [
            {"name": "Error", "value": str(e), "inline": False},
            {"name": "Time", "value": datetime.now().isoformat(), "inline": False},
        ]
        send_discord_notification("🔴 System Error", fields, color=16711680)

if __name__ == "__main__":
    main()
