
from binance.client import Client

class Executor:
    def __init__(self, key, secret):
        self.client = Client(key, secret)

    def market_order(self, symbol, side, qty):
        return self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=qty
        )

    def close_position(self, symbol):
        positions = self.client.futures_position_information(symbol=symbol)
        for p in positions:
            amt = float(p['positionAmt'])
            if amt != 0:
                side = "SELL" if amt > 0 else "BUY"
                self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=abs(amt)
                )
