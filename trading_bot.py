import logging
import time
from datetime import datetime
from mt5_connection import MT5Connection
from indicators import TechnicalIndicators
from order_manager import OrderManager
from config import (
    PROFIT_TARGET, MAX_LOSS_PER_TRADE, MAX_TRADES,
    DAILY_PROFIT_TARGET, MAX_LOSS_DAILY, LOG_FILE, DEBUG
)

# Setup logging
logging.basicConfig(
    level=logging.DEBUG if DEBUG else logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

class GoldAITradingBot:
    def __init__(self):
        self.mt5 = MT5Connection()
        self.indicators = TechnicalIndicators()
        self.order_manager = OrderManager()
        self.running = False
        self.session_profit = 0
        self.session_loss = 0
        self.trades_today = 0
        self.daily_max_trades = MAX_TRADES
    
    def start(self):
        """Start the trading bot"""
        logger.info("=" * 50)
        logger.info("Gold AI Trading Bot Starting...")
        logger.info("=" * 50)
        
        # Connect to MT5
        if not self.mt5.connect():
            logger.error("Failed to connect to MT5. Exiting...")
            return False
        
        self.running = True
        logger.info("Bot started successfully")
        return True
    
    def stop(self):
        """Stop the trading bot"""
        logger.info("Gold AI Trading Bot Stopping...")
        self.running = False
        self.mt5.disconnect()
        logger.info("Bot stopped")
    
    def check_risk_limits(self):
        """Check if risk limits are exceeded"""
        account_info = self.mt5.get_account_info()
        
        if account_info is None:
            return False
        
        # Check daily loss limit
        if self.session_loss >= MAX_LOSS_DAILY:
            logger.warning(f"Daily loss limit reached: ${self.session_loss:.2f}")
            return False
        
        # Check if daily profit target reached
        if self.session_profit >= DAILY_PROFIT_TARGET:
            logger.info(f"Daily profit target reached: ${self.session_profit:.2f}")
            return False
        
        # Check if max trades reached
        if self.trades_today >= self.daily_max_trades:
            logger.warning(f"Max trades reached: {self.trades_today}")
            return False
        
        return True
    
    def execute_trade(self, signal):
        """Execute trade based on signal"""
        if not self.check_risk_limits():
            logger.info("Risk limits exceeded. Waiting...")
            return False
        
        if signal == 'BUY':
            logger.info("BUY Signal generated. Placing BUY order...")
            order = self.order_manager.place_buy_order()
            
            if order:
                self.trades_today += 1
                logger.info(f"Trade {self.trades_today} executed. Order ticket: {order}")
                return True
        
        elif signal == 'SELL':
            logger.info("SELL Signal generated. Placing SELL order...")
            order = self.order_manager.place_sell_order()
            
            if order:
                self.trades_today += 1
                logger.info(f"Trade {self.trades_today} executed. Order ticket: {order}")
                return True
        
        return False
    
    def manage_trades(self):
        """Manage open trades"""
        try:
            open_orders = self.order_manager.get_open_orders()
            profit = self.order_manager.calculate_account_profit()
            
            if len(open_orders) > 0:
                logger.info(f"Open positions: {len(open_orders)} | Current P/L: ${profit:.2f}")
            
            # Update session profit/loss
            if profit > 0:
                self.session_profit = max(self.session_profit, profit)
            else:
                self.session_loss = min(self.session_loss, profit)
            
            return len(open_orders)
            
        except Exception as e:
            logger.error(f"Trade management error: {str(e)}")
            return 0
    
    def run(self, interval=1):
        """Main trading loop"""
        if not self.start():
            return
        
        try:
            logger.info(f"Trading loop started. Interval: {interval} second(s)")
            
            while self.running:
                try:
                    # Check if connected
                    if not self.mt5.is_connected():
                        logger.warning("Lost connection to MT5. Reconnecting...")
                        self.mt5.connect()
                        time.sleep(2)
                        continue
                    
                    # Get account info
                    account_info = self.mt5.get_account_info()
                    if account_info is None:
                        logger.warning("Failed to get account info. Retrying...")
                        time.sleep(2)
                        continue
                    
                    # Generate signal
                    signal = self.indicators.generate_signal()
                    
                    if signal:
                        logger.info(f"Signal: {signal}")
                        self.execute_trade(signal)
                    
                    # Manage trades
                    active_trades = self.manage_trades()
                    
                    # Print status
                    logger.info(f"Status - Trades: {self.trades_today}/{self.daily_max_trades} | "
                              f"Session P/L: ${self.session_profit:.2f} | "
                              f"Active positions: {active_trades}")
                    
                    time.sleep(interval)
                    
                except KeyboardInterrupt:
                    logger.info("Keyboard interrupt received. Shutting down...")
                    break
                except Exception as e:
                    logger.error(f"Loop error: {str(e)}")
                    time.sleep(2)
        
        finally:
            self.stop()

def main():
    """Main entry point"""
    bot = GoldAITradingBot()
    
    try:
        # Run with 1-second interval for scalping
        bot.run(interval=1)
    except KeyboardInterrupt:
        logger.info("Shutting down...")
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
    finally:
        bot.stop()

if __name__ == "__main__":
    main()