
import json, asyncio, time
from exchange.binance_ws import BinanceWS
from exchange.executor import Executor
from strategy.sniper import sniper_signal
from risk.advanced_rm import AdvancedRiskManager
from engine.filter import allow_trade
from ai.gemini_trader import get_ai_decision

with open("config.json") as f:
    config = json.load(f)

ws = BinanceWS(config["symbols"])
execu = Executor(config["api_key"], config["api_secret"])

rms = {s: AdvancedRiskManager(10) for s in config["symbols"]}
positions = {s: None for s in config["symbols"]}

last_ai = 0
ai_cache = {"bias": "none", "confidence": 0}

async def run():
    global last_ai, ai_cache

    async for symbol, price, volume in ws.stream():

        rm = rms[symbol]

        # update AI every 20 sec (anti delay)
        if time.time() - last_ai > 20:
            ai_cache = get_ai_decision({
                "price": price,
                "volume": volume
            })
            last_ai = time.time()

        signal, confidence = sniper_signal(price, volume)

        if not allow_trade(rm.mode, confidence):
            continue

        # AI filter
        if signal != ai_cache["bias"] or ai_cache["confidence"] < 60:
            continue

        if signal and positions[symbol] is None:
            qty = rm.calc_size(price)
            side = "BUY" if signal == "long" else "SELL"

            execu.market_order(symbol, side, qty)

            positions[symbol] = {"side": signal, "entry": price}
            print(f"{symbol} ENTRY {side} {price} mode:{rm.mode} AI:{ai_cache}")

        if positions[symbol]:
            pos = positions[symbol]
            entry = pos["entry"]

            if pos["side"] == "long":
                if price >= entry * 1.01 or price <= entry * 0.99:
                    execu.close_position(symbol)
                    pnl = price - entry
                    rm.update(pnl)
                    print(f"{symbol} EXIT LONG pnl:{pnl} mode:{rm.mode}")
                    positions[symbol] = None

            if pos["side"] == "short":
                if price <= entry * 0.99 or price >= entry * 1.01:
                    execu.close_position(symbol)
                    pnl = entry - price
                    rm.update(pnl)
                    print(f"{symbol} EXIT SHORT pnl:{pnl} mode:{rm.mode}")
                    positions[symbol] = None

asyncio.run(run())
