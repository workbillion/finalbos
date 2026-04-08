
import json, websockets

class BinanceWS:
    def __init__(self, symbols):
        self.streams = "/".join([s.lower()+"@trade" for s in symbols])
        self.url = f"wss://fstream.binance.com/stream?streams={self.streams}"

    async def stream(self):
        async with websockets.connect(self.url) as ws:
            while True:
                data = json.loads(await ws.recv())
                d = data['data']
                yield d['s'], float(d['p']), float(d['q'])
