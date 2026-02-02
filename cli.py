import argparse
import os
from client import get_client
from orders import place_market_order, place_limit_order
from logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    # Read API keys from environment variables
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        raise ValueError(
            "API keys not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET."
        )

    client = get_client(api_key, api_secret)

    if args.type == "MARKET":
        order = place_market_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity
        )
    else:
        if args.price is None:
            raise ValueError("Price is required for LIMIT orders")

        order = place_limit_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            quantity=args.quantity,
            price=args.price
        )

    print("Order placed successfully")
    print("Order ID:", order.get("orderId"))
    print("Status:", order.get("status"))


if __name__ == "__main__":
    main()
