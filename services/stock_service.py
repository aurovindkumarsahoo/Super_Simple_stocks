from datetime import datetime, timedelta
from typing import Dict
from models.stock_model import Stock, Trade
from utils.math_utils import geometric_mean


class StockService:

    def __init__(self):
        # sample stocks (as provided in assignment)
        self.stocks: Dict[str, Stock] = {
            "TEA": Stock(symbol="TEA", type="Common", last_dividend=0, fixed_dividend=None, par_value=100),
            "POP": Stock(symbol="POP", type="Common", last_dividend=8, fixed_dividend=None, par_value=100),
            "ALE": Stock(symbol="ALE", type="Common", last_dividend=23, fixed_dividend=None, par_value=60),
            "GIN": Stock(symbol="GIN", type="Preferred", last_dividend=8, fixed_dividend=0.02, par_value=100),
            "JOE": Stock(symbol="JOE", type="Common", last_dividend=13, fixed_dividend=None, par_value=250),
        }

    # -------------------------------------------------------
    # DIVIDEND YIELD
    # -------------------------------------------------------
    def calc_dividend_yield(self, symbol: str, price: float):
        stock = self.stocks[symbol]

        if price <= 0:
            return 0

        if stock.type == "Common":
            return stock.last_dividend / price
        else:  # Preferred
            fixed = stock.fixed_dividend or 0
            return (fixed * stock.par_value) / price


    # -------------------------------------------------------
    # PE RATIO
    # -------------------------------------------------------
    def calc_pe_ratio(self, symbol: str, price: float):
        stock = self.stocks[symbol]

        if stock.last_dividend == 0:
            return 0

        return price / stock.last_dividend

    # -------------------------------------------------------
    # RECORD TRADE
    # -------------------------------------------------------
    def record_trade(self, symbol: str, trade_data):
        trade = Trade(
            timestamp=trade_data.timestamp,
            quantity=trade_data.quantity,
            buy_sell=trade_data.buy_sell,
            price=trade_data.price,
        )
        self.stocks[symbol].trades.append(trade)
        return {"message": "Trade recorded"}

    # -------------------------------------------------------
    # VOLUME WEIGHTED STOCK PRICE (past 5 minutes)
    # -------------------------------------------------------
    def calc_volume_weighted_price(self, symbol: str):
        stock = self.stocks[symbol]
        cutoff = datetime.utcnow() - timedelta(minutes=5)

        relevant_trades = [t for t in stock.trades if t.timestamp >= cutoff]

        if not relevant_trades:
            return 0

        total_price_qty = sum(t.price * t.quantity for t in relevant_trades)
        total_qty = sum(t.quantity for t in relevant_trades)

        return total_price_qty / total_qty

    # -------------------------------------------------------
    # GBCE ALL SHARE INDEX
    # -------------------------------------------------------
    def calc_gbce_all_share_index(self):
        vwsp_list = []

        for symbol in self.stocks:
            vwsp = self.calc_volume_weighted_price(symbol)
            if vwsp > 0:
                vwsp_list.append(vwsp)

        return geometric_mean(vwsp_list) if vwsp_list else 0
