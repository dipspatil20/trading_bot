import argparse
from client import get_client
from orders import place_market_order, place_limit_order
from logging_config import setup_logging

def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    API_KEY = "cevxKFfgcA8oBebfbe57B2VY9A5vGYTBfLIAox9Lnel8vGRW9uFOarpHyqiPoDrW"
    API_SECRET = "nMGa15YIBxXzOmuIwIVbje505nHtlNEM3wHxlqjB9tb2kDspJY6rsB2PDm0Llcou"

    client = get_client(API_KEY, API_SECRET)

    if args.type == "MARKET":
        order = place_market_order(
            client, args.symbol, args.side, args.quantity
        )
    else:
        if args.price is None:
            raise ValueError("Price is required for LIMIT orders")

        order = place_limit_order(
            client, args.symbol, args.side, args.quantity, args.price
        )

    print("Order placed successfully")
    print("Order ID:", order.get("orderId"))
    print("Status:", order.get("status"))

if __name__ == "__main__":
    main()
