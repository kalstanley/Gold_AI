import MetaTrader5 as mt5
import logging
from config import MT5_LOGIN, MT5_PASSWORD, MT5_SERVER

logger = logging.getLogger(__name__)

class MT5Connection:
    def __init__(self):
        self.connected = False
        
    def connect(self):
        """Connect to MT5 terminal"""
        try:
            if not mt5.initialize():
                logger.error("Failed to initialize MT5")
                return False
            
            # Connect with credentials
            authorized = mt5.login(
                login=MT5_LOGIN,
                password=MT5_PASSWORD,
                server=MT5_SERVER
            )
            
            if not authorized:
                logger.error(f"Failed to login. Error: {mt5.last_error()}")
                mt5.shutdown()
                return False
            
            self.connected = True
            logger.info(f"Successfully connected to MT5. Account: {MT5_LOGIN}")
            return True
            
        except Exception as e:
            logger.error(f"Connection error: {str(e)}")
            return False
    
    def disconnect(self):
        """Disconnect from MT5"""
        try:
            if self.connected:
                mt5.shutdown()
                self.connected = False
                logger.info("Disconnected from MT5")
        except Exception as e:
            logger.error(f"Disconnect error: {str(e)}")
    
    def get_account_info(self):
        """Get account information"""
        try:
            account_info = mt5.account_info()
            if account_info is None:
                logger.error("Failed to get account info")
                return None
            
            info_dict = {
                'balance': account_info.balance,
                'equity': account_info.equity,
                'profit': account_info.profit,
                'margin': account_info.margin,
                'margin_free': account_info.margin_free,
                'margin_level': account_info.margin_level,
            }
            
            logger.info(f"Account Balance: ${info_dict['balance']:.2f} | Equity: ${info_dict['equity']:.2f}")
            return info_dict
            
        except Exception as e:
            logger.error(f"Account info error: {str(e)}")
            return None
    
    def is_connected(self):
        """Check if connected to MT5"""
        return self.connected and mt5.terminal_info().connected