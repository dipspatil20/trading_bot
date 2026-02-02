import logging

def place_market_order(client, symbol, side, quantity):
    try:
        client.futures_change_leverage(symbol=symbol, leverage=1)

        logging.info(f"Placing MARKET order: {side} {quantity} {symbol}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Market order failed: {e}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    try:
        client.futures_change_leverage(symbol=symbol, leverage=1)

        logging.info(
            f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

        logging.info(f"Order response: {order}")
        return order

    except Exception as e:
        logging.error(f"Limit order failed: {e}")
        raise
