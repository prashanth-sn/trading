"""
AI Crypto Trading Bot V2
Telegram Notifications
"""

import requests

from config import (
    TELEGRAM_BOT_TOKEN,
    TELEGRAM_CHAT_ID
)


def send_message(message):

    """
    Send a Telegram message.
    """

    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:

        print("Telegram credentials not configured.")

        return False

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"

    data = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }

    try:

        response = requests.post(
            url,
            data=data,
            timeout=10
        )

        if response.status_code == 200:

            return True

        print("Telegram Error:")
        print(response.text)

        return False

    except Exception as e:

        print("Telegram Exception:")
        print(e)

        return False


def send_buy_alert(
    symbol,
    price,
    score,
    stop_loss,
    take_profit,
    balance
):

    message = f"""
🚀 <b>BUY SIGNAL</b>

<b>Symbol:</b> {symbol}

<b>Price:</b> ${price:.2f}

<b>Confidence:</b> {score}/100

<b>Stop Loss:</b> ${stop_loss:.2f}

<b>Take Profit:</b> ${take_profit:.2f}

<b>Balance:</b> ${balance:.2f}
"""

    send_message(message)


def send_sell_alert(
    symbol,
    exit_price,
    profit,
    balance
):

    emoji = "🟢" if profit >= 0 else "🔴"

    message = f"""
{emoji} <b>POSITION CLOSED</b>

<b>Symbol:</b> {symbol}

<b>Exit Price:</b> ${exit_price:.2f}

<b>Profit:</b> ${profit:.2f}

<b>Balance:</b> ${balance:.2f}
"""

    send_message(message)


def send_error(error):

    message = f"""
❌ <b>BOT ERROR</b>

{error}
"""

    send_message(message)


def test():

    send_message("✅ Telegram notification system is working!")