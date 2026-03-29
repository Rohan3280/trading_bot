import argparse
import os
import sys

from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.logging_config import setup_logger
from bot.orders import place_order
from bot.validators import validate_inputs

load_dotenv()
logger = setup_logger("cli")


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet - Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--qty", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, default=None, help="Limit price (only for LIMIT orders)")

    args = parser.parse_args()

    errors = validate_inputs(args.symbol, args.side, args.order_type, args.qty, args.price)
    if errors:
        print("Validation failed:")
        for err in errors:
            print(f"  - {err}")
        logger.warning(f"Validation errors: {errors}")
        sys.exit(1)

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("Error: BINANCE_API_KEY and BINANCE_API_SECRET not found.")
        print("Make sure you have a .env file set up. See .env.example.")
        sys.exit(1)

    print("\n--- Order Summary ---")
    print(f"Symbol    : {args.symbol.upper()}")
    print(f"Side      : {args.side.upper()}")
    print(f"Type      : {args.order_type.upper()}")
    print(f"Quantity  : {args.qty}")
    if args.price:
        print(f"Price     : {args.price}")
    print("---------------------")

    client = BinanceClient(api_key, api_secret)

    try:
        response = place_order(
            client,
            args.symbol,
            args.side,
            args.order_type,
            args.qty,
            args.price,
        )

        print("\n--- Order Response ---")
        print(f"Order ID     : {response.get('orderId', 'N/A')}")
        print(f"Status       : {response.get('status', 'N/A')}")
        print(f"Executed Qty : {response.get('executedQty', 'N/A')}")
        print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")
        print("----------------------")
        print("Order placed successfully.\n")

        logger.info(f"Order success | orderId={response.get('orderId')} status={response.get('status')}")

    except Exception as e:
        print(f"\nFailed to place order: {e}")
        logger.error(f"Order placement failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
