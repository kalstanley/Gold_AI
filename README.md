# Gold AI - XAUUSD Scalp Trading Bot

An automated trading AI for XAUUSD (Gold) scalp trading using MetaTrader5 (MT5) with Python. Designed for Termux and terminal-based trading.

## Features

✅ **Automated Scalp Trading**
- Real-time price monitoring
- Multiple moving average indicators (SMA 5, 10, 20, 50)
- Automatic buy/sell signal generation
- Fast order execution

✅ **Risk Management**
- Maximum loss limit: 1 USD per trade
- Daily profit target: 999 USD
- Stop loss and take profit automation
- Position size management

✅ **MT5 Integration**
- Secure login with environment variables
- Real-time account balance tracking
- Automated order placement and management
- Position monitoring

✅ **Termux Compatible**
- No GUI dependencies
- Terminal-based operation
- Suitable for mobile/server environments
- Comprehensive logging

## Installation

### Prerequisites
- Python 3.7+
- MetaTrader5 installed on your PC (for Termux, MT5 runs on your broker's server)
- MT5 Account (Exness, XM, or other MT5 broker)
- Internet connection

### Steps

1. **Clone the repository:**
```bash
git clone https://github.com/kalstanley/Gold-AI.git
cd Gold-AI
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Setup environment variables:**
```bash
cp .env.example .env
```

4. **Edit .env with your MT5 credentials:**
```
MT5_LOGIN=your_account_number
MT5_PASSWORD=your_password
MT5_SERVER=Exness-MT5Real  # or your broker's server
```

## Configuration

Edit `config.py` to customize:

```python
# Trading Parameters
LOT_SIZE = 0.01           # Trade volume
STOP_LOSS_PIPS = 10       # Stop loss distance
TAKE_PROFIT_PIPS = 20     # Take profit distance
MAX_LOSS_PER_TRADE = 1.0  # Max loss per trade (USD)

# Moving Averages
SMA_FAST = 5              # Fast SMA period
SMA_MEDIUM = 10           # Medium SMA period
SMA_SLOW = 20             # Slow SMA period
SMA_LONG = 50             # Long SMA period

# Risk Management
MAX_TRADES = 5            # Max concurrent trades
DAILY_PROFIT_TARGET = 999.0  # Target daily profit
```

## Usage

### Run the Trading Bot

```bash
python trading_bot.py
```

### For Termux

1. Install Python:
```bash
pkg install python
```

2. Install pip packages:
```bash
pip install -r requirements.txt
```

3. Run the bot:
```bash
python trading_bot.py
```

### Keep Bot Running (Screen/Tmux)

```bash
# Using screen
screen -S gold-ai python trading_bot.py

# Using tmux
tmux new-session -d -s gold-ai "python trading_bot.py"
```

## File Structure

```
Gold-AI/
├── trading_bot.py          # Main trading bot
├── mt5_connection.py       # MT5 connection manager
├── indicators.py           # Technical indicators
├── order_manager.py        # Order management
├── config.py              # Configuration settings
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## How It Works

### Trading Strategy

1. **Signal Generation**
   - Calculates multiple moving averages (5, 10, 20, 50)
   - BUY Signal: Price > SMA5 > SMA10 > SMA20
   - SELL Signal: Price < SMA5 < SMA10 < SMA20

2. **Order Execution**
   - Places BUY/SELL orders based on signals
   - Sets automatic stop loss (10 pips)
   - Sets automatic take profit (20 pips)

3. **Risk Management**
   - Limits loss to 1 USD per trade
   - Tracks daily profit (target: 999 USD)
   - Stops trading if limits reached

4. **Position Management**
   - Monitors open positions
   - Tracks P/L in real-time
   - Closes orders when targets hit

## Logging

All trades and activities are logged to:
- **Console**: Real-time output
- **File**: `trading_logs.txt`

View logs:
```bash
tail -f trading_logs.txt
```

## Security

⚠️ **Important:**
- Never commit `.env` file with real credentials
- Use strong, unique passwords
- Store credentials securely
- Enable 2FA on your MT5 account
- Use IP whitelist if available

## Troubleshooting

### "Failed to login"
- Check MT5_LOGIN and MT5_PASSWORD are correct
- Verify MT5_SERVER name
- Ensure internet connection is stable

### "Symbol XAUUSD not found"
- Verify XAUUSD is available on your broker
- Check symbol name (some brokers use GOLD or XAU)

### "Order execution failed"
- Check account balance
- Verify lot size is allowed
- Check spread is not too wide
- Ensure market is open

## Disclaimer

This trading bot is provided for educational purposes. Trading involves risk:
- Practice on a demo account first
- Use small position sizes
- Monitor the bot regularly
- Only trade with money you can afford to lose

**Past performance is not indicative of future results.**

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review logs in `trading_logs.txt`
3. Open an issue on GitHub

## License

MIT License - See LICENSE file for details

## Author

Gold AI Trading Bot - 2026