import MetaTrader5 as mt5
from config import (
    INSTRUMENT, LOT_SIZE, STOP_LOSS_PIPS, TAKE_PROFIT_PIPS,
    MAX_LOSS_PER_TRADE, PROFIT_TARGET
)
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class OrderManager:
    def __init__(self):
        self.instrument = INSTRUMENT
        self.lot_size = LOT_SIZE
        self.open_orders = []
        self.closed_orders = []
        self.total_profit = 0
    
    def place_buy_order(self):
        """Place a BUY order"""
        try:
            symbol_info = mt5.symbol_info(self.instrument)
            if symbol_info is None:
                logger.error(f"Symbol {self.instrument} not found")
                return None
            
            # Get current price
            tick = mt5.symbol_info_tick(self.instrument)
            if tick is None:
                logger.error("Failed to get tick")
                return None
            
            ask = tick.ask
            
            # Calculate SL and TP
            point = symbol_info.point
            stop_loss = ask - (STOP_LOSS_PIPS * point)
            take_profit = ask + (TAKE_PROFIT_PIPS * point)
            
            # Create order
            request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": self.instrument,
                "volume": self.lot_size,
                "type": mt5.ORDER_TYPE_BUY,
                "price": ask,
                "sl": stop_loss,
                "tp": take_profit,
                "deviation": 20,
                "magic": 234000,
                "comment": "Gold AI BUY Order",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            
            result = mt5.order_send(request)
            
            if result.retcode != mt5.TRADE_RETCODE_DONE:
                logger.error(f"BUY Order failed. Error: {result.comment}")
                return None
            
            logger.info(f"BUY Order placed successfully. Ticket: {result.order}")
            self.open_orders.append({
                'ticket': result.order,
                'type': 'BUY',
                'price': ask,
                'sl': stop_loss,
                'tp': take_profit,
                'volume': self.lot_size,
                'time': datetime.now()
            })
            
            return result.order
            
        except Exception as e:
            logger.error(f"BUY Order error: {str(e)}")
            return None
    
    def place_sell_order(self):
        """Place a SELL order"""
        try:
            symbol_info = mt5.symbol_info(self.instrument)
            if symbol_info is None:
                logger.error(f"Symbol {self.instrument} not found")
                return None
            
            # Get current price
            tick = mt5.symbol_info_tick(self.instrument)
            if tick is None:
                logger.error("Failed to get tick")
                return None
            
            bid = tick.bid
            
            # Calculate SL and TP
            point = symbol_info.point
            stop_loss = bid + (STOP_LOSS_PIPS * point)
            take_profit = bid - (TAKE_PROFIT_PIPS * point)
            
            # Create order
            request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": self.instrument,
                "volume": self.lot_size,
                "type": mt5.ORDER_TYPE_SELL,
                "price": bid,
                "sl": stop_loss,
                "tp": take_profit,
                "deviation": 20,
                "magic": 234000,
                "comment": "Gold AI SELL Order",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            
            result = mt5.order_send(request)
            
            if result.retcode != mt5.TRADE_RETCODE_DONE:
                logger.error(f"SELL Order failed. Error: {result.comment}")
                return None
            
            logger.info(f"SELL Order placed successfully. Ticket: {result.order}")
            self.open_orders.append({
                'ticket': result.order,
                'type': 'SELL',
                'price': bid,
                'sl': stop_loss,
                'tp': take_profit,
                'volume': self.lot_size,
                'time': datetime.now()
            })
            
            return result.order
            
        except Exception as e:
            logger.error(f"SELL Order error: {str(e)}")
            return None
    
    def close_order(self, ticket):
        """Close an open order"""
        try:
            # Get position info
            position = mt5.positions_get(ticket=ticket)
            if position is None or len(position) == 0:
                logger.error(f"Position {ticket} not found")
                return False
            
            pos = position[0]
            tick = mt5.symbol_info_tick(pos.symbol)
            
            if tick is None:
                logger.error("Failed to get tick")
                return False
            
            # Create close request
            if pos.type == mt5.ORDER_TYPE_BUY:
                price = tick.bid
                order_type = mt5.ORDER_TYPE_SELL
            else:
                price = tick.ask
                order_type = mt5.ORDER_TYPE_BUY
            
            request = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": pos.symbol,
                "volume": pos.volume,
                "type": order_type,
                "position": ticket,
                "price": price,
                "deviation": 20,
                "magic": 234000,
                "comment": "Gold AI Close Order",
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": mt5.ORDER_FILLING_IOC,
            }
            
            result = mt5.order_send(request)
            
            if result.retcode != mt5.TRADE_RETCODE_DONE:
                logger.error(f"Close Order failed. Error: {result.comment}")
                return False
            
            logger.info(f"Order {ticket} closed successfully")
            return True
            
        except Exception as e:
            logger.error(f"Close order error: {str(e)}")
            return False
    
    def get_open_orders(self):
        """Get all open positions"""
        try:
            positions = mt5.positions_get()
            if positions is None:
                return []
            
            return [p for p in positions if p.symbol == self.instrument]
            
        except Exception as e:
            logger.error(f"Get open orders error: {str(e)}")
            return []
    
    def calculate_account_profit(self):
        """Calculate total account profit"""
        try:
            positions = self.get_open_orders()
            total_profit = 0
            
            for pos in positions:
                total_profit += pos.profit
            
            self.total_profit = total_profit
            return total_profit
            
        except Exception as e:
            logger.error(f"Calculate profit error: {str(e)}")
            return 0