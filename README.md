# 🚀 Binance Spot Python Trading Bot (AlgoTrade Pro)

An automated cryptocurrency trading bot for **Binance Spot API**, written in pure Python (`requests` only — no heavy dependencies, runs smoothly on PC, VPS, and Android via QPython).

---

## 📦 Versions Comparison

| Feature | `bot_lite.py` (Free Open-Source) | `AlgoTrade_Pro_V2.py` (Pro Institutional Edition) |
| :--- | :---: | :---: |
| **Strategy Logic** | Simple SMA (5/15) Crossover | **Multi-Timeframe Analysis** (`1H EMA 200` Trend Filter + `5m EMA 9/21` + `RSI` Momentum) |
| **Risk Management** | Fixed % Stop Loss & Take Profit | **Dynamic ATR-Based** Stop Loss & Take Profit (1:2 Risk-to-Reward) |
| **Profit Protection** | ❌ None | ✅ **Auto Break-Even & Trailing Stop Loss** |
| **Binance Precision (`LOT_SIZE`)** | Basic Rounding | ✅ **Auto `exchangeInfo` Step-Size & Net Fee Calculation** |
| **Crash Recovery** | ❌ Resets on restart | ✅ **Persistent State Manager (`bot_state.json`)** |
| **Notifications** | Console Logs Only | ✅ **Real-Time Telegram Alerts + Console Logs** |
| **Price** | **FREE** (`bot_lite.py` included) | **$49 USD (Full Source Code + Setup Guide)** |

---

## 💎 How to Get `AlgoTrade_Pro_V2.py` (Full Source Code)

Want the **Pro Institutional Edition** with Multi-Timeframe filtering, ATR dynamic risk management, Trailing Stop, and Telegram alerts?

👉 **[Click Here to Order via WhatsApp (+212 636-731258)](https://wa.me/212636731258?text=Hello%20Imad%2C%20I%20am%20interested%20in%20buying%20AlgoTrade_Pro_V2.py%20Binance%20Trading%20Bot)**

* ✅ **100% Full Python Source Code** (No encrypted files, full transparency).
* ✅ **Safe by Design:** Uses Spot Trade permissions only (No withdrawal permissions needed).
* ✅ **Fast Delivery & Setup Support** included.

---

## 🛠️ Quick Start (Free Lite Version)

1. Install Python 3 and the `requests` library:
   ```bash
   pip install requests
   ```
2. Open `bot_lite.py` and enter your Binance API keys (or keep `LIVE_TRADING = False` for simulation mode).
3. Run the bot:
   ```bash
   python bot_lite.py
   ```

---

*⚠️ Disclaimer: Trading cryptocurrencies carries risk. Always test in simulation mode (`LIVE_TRADING = False`) before using real funds.*
