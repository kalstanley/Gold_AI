import pandas as pd
import MetaTrader5 as mt5
from config import INSTRUMENT, TIMEFRAME, SMA_FAST, SMA_MEDIUM, SMA_SLOW, SMA_LONG
import logging

logger = logging.getLogger(__name__)

class TechnicalIndicators:
    def __init__(self):
        self.instrument = INSTRUMENT
        self.timeframe = TIMEFRAME
    
    def get_rates(self, num_candles=100):
        """Get historical price data"""
        try:
            rates = mt5.copy_rates_from_pos(
                self.instrument,
                self.timeframe,
                0,
                num_candles
            )
            
            if rates is None or len(rates) == 0:
                logger.error(f"Failed to get rates for {self.instrument}")
                return None
            
            df = pd.DataFrame(rates)
            df['time'] = pd.to_datetime(df['time'], unit='s')
            df.set_index('time', inplace=True)
            
            return df
            
        except Exception as e:
            logger.error(f"Error getting rates: {str(e)}")
            return None
    
    def calculate_sma(self, data, period):
        """Calculate Simple Moving Average"""
        try:
            if data is None or len(data) < period:
                return None
            return data['close'].rolling(window=period).mean()
        except Exception as e:
            logger.error(f"SMA calculation error: {str(e)}")
            return None
    
    def calculate_all_sma(self, data):
        """Calculate all moving averages"""
        try:
            if data is None:
                return None
            
            sma_data = {
                'sma_5': self.calculate_sma(data, SMA_FAST),
                'sma_10': self.calculate_sma(data, SMA_MEDIUM),
                'sma_20': self.calculate_sma(data, SMA_SLOW),
                'sma_50': self.calculate_sma(data, SMA_LONG),
            }
            
            return sma_data
            
        except Exception as e:
            logger.error(f"All SMA calculation error: {str(e)}")
            return None
    
    def get_latest_indicators(self):
        """Get latest indicator values"""
        try:
            rates = self.get_rates(num_candles=100)
            if rates is None:
                return None
            
            sma_data = self.calculate_all_sma(rates)
            
            latest = {
                'close': rates['close'].iloc[-1],
                'open': rates['open'].iloc[-1],
                'high': rates['high'].iloc[-1],
                'low': rates['low'].iloc[-1],
                'sma_5': sma_data['sma_5'].iloc[-1],
                'sma_10': sma_data['sma_10'].iloc[-1],
                'sma_20': sma_data['sma_20'].iloc[-1],
                'sma_50': sma_data['sma_50'].iloc[-1],
            }
            
            return latest
            
        except Exception as e:
            logger.error(f"Latest indicators error: {str(e)}")
            return None
    
    def generate_signal(self):
        """Generate trading signal based on moving averages"""
        try:
            indicators = self.get_latest_indicators()
            
            if indicators is None:
                return None
            
            close = indicators['close']
            sma_5 = indicators['sma_5']
            sma_10 = indicators['sma_10']
            sma_20 = indicators['sma_20']
            
            # BUY Signal: Price above fast MA and fast MA above slow MA
            if close > sma_5 > sma_10 > sma_20:
                return 'BUY'
            
            # SELL Signal: Price below fast MA and fast MA below slow MA
            elif close < sma_5 < sma_10 < sma_20:
                return 'SELL'
            
            else:
                return 'HOLD'
                
        except Exception as e:
            logger.error(f"Signal generation error: {str(e)}")
            return None