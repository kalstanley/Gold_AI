import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MT5 Configuration
MT5_LOGIN = int(os.getenv('MT5_LOGIN', ''))
MT5_PASSWORD = os.getenv('MT5_PASSWORD', '')
MT5_SERVER = os.getenv('MT5_SERVER', 'Exness-MT5Real')

# Trading Configuration
INSTRUMENT = 'XAUUSD'
TIMEFRAME = 1  # 1 minute for scalping
LOT_SIZE = 0.01
MAX_LOSS_PER_TRADE = 1.0  # USD
PROFIT_TARGET = 999.0  # USD
STOP_LOSS_PIPS = 10
TAKE_PROFIT_PIPS = 20

# Moving Average Configuration
SMA_FAST = 5
SMA_MEDIUM = 10
SMA_SLOW = 20
SMA_LONG = 50

# Risk Management
MAX_TRADES = 5
MAX_LOSS_DAILY = 50.0  # USD
DAILY_PROFIT_TARGET = 999.0

# Logging
LOG_FILE = 'trading_logs.txt'
DEBUG = True