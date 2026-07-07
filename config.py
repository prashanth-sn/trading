"""
AI Crypto Trading Bot V2
Configuration File
"""

from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

# ===============================
# BINANCE
# ===============================
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY", "")

BINANCE_SECRET = os.getenv("BINANCE_SECRET", "")

# ===============================
# AI
# ===============================

CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# ===============================
# TRADING
# ===============================

SYMBOL = os.getenv("SYMBOL", "BTC/USDT")

TIMEFRAME = os.getenv("TIMEFRAME", "1h")

START_BALANCE = float(os.getenv("START_BALANCE", "10000"))

TRADE_SIZE = float(os.getenv("TRADE_SIZE", "1000"))

RISK_PERCENT = float(os.getenv("RISK_PERCENT", "1"))

# ===============================
# RISK MANAGEMENT
# ===============================

STOP_LOSS_ATR = 1.5

TAKE_PROFIT_ATR = 3.0

TRAILING_STOP = True

MAX_OPEN_TRADES = 1

# ===============================
# DASHBOARD
# ===============================

REFRESH_SECONDS = 5

# ===============================
# DATABASE
# ===============================

DATABASE_NAME = "storage/trading.db"

# ===============================
# LOGGING
# ===============================

LOG_FOLDER = "logs"

# ===============================
# TELEGRAM
# ===============================

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

HIGHER_TIMEFRAME = "4h"