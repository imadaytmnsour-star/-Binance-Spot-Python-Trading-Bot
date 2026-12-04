import requests
import hmac
import hashlib
import time
import urllib.parse

# ==========================================
# AlgoTrade Lite (Free Open-Source Version)
# Strategy: SMA 5 / SMA 15 Crossover (5m)
# ==========================================
API_KEY = "YOUR_API_KEY"
SECRET_KEY = "YOUR_SECRET_KEY"

SYMBOL = "BTCUSDT"
INTERVAL = "5m"
TRADE_USDT = 15.0
STOP_LOSS_PCT = 0.015    # 1.5% Stop Loss
TAKE_PROFIT_PCT = 0.03   # 3.0% Take Profit

LIVE_TRADING = False     # False = Simulation Mode | True = Real Trading
BASE_URL = "https://api.binance.com"

def signed_request(method, path, params=None):
    if params is None:
        params = {}
    params["timestamp"] = int(time.time() * 1000)
    params["recvWindow"] = 5000
    query = urllib.parse.urlencode(params)
    signature = hmac.new(SECRET_KEY.encode("utf-8"), query.encode("utf-8"), hashlib.sha256).hexdigest()
    url = f"{BASE_URL}{path}?{query}&signature={signature}"
    headers = {"X-MBX-APIKEY": API_KEY}
    return requests.request(method, url, headers=headers, timeout=10).json()

def get_closes(symbol, interval, limit=25):
    url = f"{BASE_URL}/api/v3/klines?symbol={symbol}&interval={interval}&limit={limit}"
    data = requests.get(url, timeout=10).json()
    return [float(candle[4]) for candle in data]

def place_order(symbol, side, usdt_amount=0.0, qty=0.0):
    if not LIVE_TRADING:
        print(f"[TEST MODE] {side} order simulated!")
        return {"status": "FILLED", "executedQty": str(qty if qty > 0 else round(usdt_amount / 50000, 5))}
    params = {"symbol": symbol, "side": side, "type": "MARKET"}
    if side == "BUY":
        params["quoteOrderQty"] = usdt_amount
    else:
        params["quantity"] = qty
    return signed_request("POST", "/api/v3/order", params)

def run_lite_bot():
    in_position = False
    entry_price = 0.0
    held_qty = 0.0

    print(f"AlgoTrade Lite Bot Started | Pair: {SYMBOL} | Live: {LIVE_TRADING}")

    while True:
        try:
            closes = get_closes(SYMBOL, INTERVAL, limit=20)
            current_price = closes[-1]
            sma_5 = sum(closes[-6:-1]) / 5
            sma_15 = sum(closes[-16:-1]) / 15

            print(f"Price: {current_price:.2f} | SMA5: {sma_5:.2f} | SMA15: {sma_15:.2f}")

            if not in_position and sma_5 > sma_15:
                order = place_order(SYMBOL, "BUY", usdt_amount=TRADE_USDT)
                if order and order.get("status") == "FILLED":
                    entry_price = current_price
                    held_qty = round(float(order.get("executedQty", TRADE_USDT / current_price)) * 0.999, 5)
                    in_position = True
                    print(f"BOUGHT {held_qty} {SYMBOL} @ {entry_price:.2f}")

            elif in_position:
                tp_price = entry_price * (1 + TAKE_PROFIT_PCT)
                sl_price = entry_price * (1 - STOP_LOSS_PCT)

                if current_price >= tp_price or current_price <= sl_price or sma_5 < sma_15:
                    sell = place_order(SYMBOL, "SELL", qty=held_qty)
                    if sell:
                        print(f"SOLD {held_qty} {SYMBOL} @ {current_price:.2f}")
                        in_position = False
                        entry_price = 0.0
                        held_qty = 0.0

            time.sleep(15)
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(15)

if __name__ == "__main__":
    run_lite_bot()
