#!/usr/bin/env python3
"""
Telegram Notification - O'tkazib yuborilgan qo'ng'iroqlar
Asterisk AGI script sifatida ishlaydi

Sozlash:
1. @BotFather dan bot yarating, TOKEN oling
2. Chat ID ni aniqlang (@userinfobot ga /start yozing)
3. Quyidagi o'zgaruvchilarni to'ldiring
"""

import sys
import os
import urllib.request
import json
from datetime import datetime

# === SOZLAMALAR ===
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', 'YOUR_BOT_TOKEN_HERE')
TELEGRAM_CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID', 'YOUR_CHAT_ID_HERE')

def send_telegram(message):
    """Telegram'ga xabar yuborish"""
    if 'YOUR_' in TELEGRAM_BOT_TOKEN:
        return  # Token sozlanmagan
    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    data = json.dumps({
        'chat_id': TELEGRAM_CHAT_ID,
        'text': message,
        'parse_mode': 'HTML'
    }).encode('utf-8')
    
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    try:
        urllib.request.urlopen(req, timeout=5)
    except:
        pass

def notify_missed_call(caller, destination, timestamp=None):
    """O'tkazib yuborilgan qo'ng'iroq haqida xabar"""
    if not timestamp:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    message = (
        f"📞 <b>O'tkazib yuborilgan qo'ng'iroq!</b>\n\n"
        f"👤 Kimdan: <code>{caller}</code>\n"
        f"📱 Kimga: <code>{destination}</code>\n"
        f"🕐 Vaqt: {timestamp}\n\n"
        f"🏫 Universitet PBX tizimi"
    )
    send_telegram(message)

def notify_voicemail(caller, mailbox, duration):
    """Yangi voicemail haqida xabar"""
    message = (
        f"🎤 <b>Yangi ovozli xabar!</b>\n\n"
        f"👤 Kimdan: <code>{caller}</code>\n"
        f"📬 Mailbox: <code>{mailbox}</code>\n"
        f"⏱ Davomiylik: {duration} sek\n\n"
        f"🏫 Universitet PBX tizimi"
    )
    send_telegram(message)

def notify_security(ip, reason):
    """Xavfsizlik ogohlantirishi"""
    message = (
        f"🚨 <b>XAVFSIZLIK OGOHLANTIRISHI!</b>\n\n"
        f"🌐 IP: <code>{ip}</code>\n"
        f"⚠️ Sabab: {reason}\n"
        f"🔒 IP bloklandi (1 soat)\n\n"
        f"🏫 Universitet PBX tizimi"
    )
    send_telegram(message)

# AGI mode - Asterisk'dan chaqirilganda
if __name__ == '__main__':
    if len(sys.argv) >= 3:
        action = sys.argv[1]
        if action == 'missed':
            notify_missed_call(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'unknown')
        elif action == 'voicemail':
            notify_voicemail(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else '0')
        elif action == 'security':
            notify_security(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'Failed auth')
