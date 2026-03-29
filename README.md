# Binance Futures Testnet - Trading Bot

A simple Python CLI bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

---

## Setup

### 1. Get Testnet API Keys

- Go to https://testnet.binancefuture.com
- Register / log in
- Under API Management, generate a key pair
- Copy the API Key and Secret

### 2. Clone and install dependencies

```bash
git clone <repo-url>
cd trading_bot
pip install -r requirements.txt
```

### 3. Set up your .env file

Copy the example and fill in your keys:

```bash
cp .env.example .env
```

Edit `.env`:

```
BINANCE_API_KEY=your_key_here
BINANCE_API_SECRET=your_secret_here
```

---

## How to Run

Run the bot from inside the `trading_bot/` directory.

### Place a MARKET order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.001
```

### Place a LIMIT order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 95000
```

### SELL MARKET

```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --qty 0.01
```

---

## CLI Arguments

| Argument   | Required | Description                          |
|------------|----------|--------------------------------------|
| --symbol   | Yes      | Trading pair e.g. BTCUSDT            |
| --side     | Yes      | BUY or SELL                          |
| --type     | Yes      | MARKET or LIMIT                      |
| --qty      | Yes      | Order quantity (float)               |
| --price    | No*      | Required if order type is LIMIT      |

---

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py          # handles HTTP requests and signing
    orders.py          # builds and sends the order
    validators.py      # checks user input before sending
    logging_config.py  # sets up file + console logging
  cli.py               # CLI entry point (argparse)
  logs/
    trading_bot.log    # all logs go here
  .env.example
  requirements.txt
  README.md
```

---

## Logging

All requests, responses, and errors are logged to `logs/trading_bot.log`.

The console only shows warnings and errors. Full debug info (params, responses) is in the log file.

---

## Assumptions

- Only USDT-M futures are supported (no COIN-M)
- Quantity precision depends on the symbol. If Binance rejects with a filter error, adjust qty accordingly (e.g. BTCUSDT min qty is 0.001)
- Price for LIMIT orders uses GTC (Good Till Cancelled) time in force
- API keys must have Futures trading enabled on the testnet
