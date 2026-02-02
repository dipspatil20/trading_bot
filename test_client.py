from client import get_client
from logging_config import setup_logging
from orders import place_limit_order

setup_logging()

API_KEY = "cevxKFfgcA8oBebfbe57B2VY9A5vGYTBfLIAox9Lnel8vGRW9uFOarpHyqiPoDrW"
API_SECRET = "nMGa15YIBxXzOmuIwIVbje505nHtlNEM3wHxlqjB9tb2kDspJY6rsB2PDm0Llcou"

client = get_client(API_KEY, API_SECRET)

order = place_limit_order(
    client=client,
    symbol="BTCUSDT",
    side="SELL",
    quantity=0.002,
    price=80000   # far from market → stays OPEN
)

print("Order ID:", order.get("orderId"))
print("Status:", order.get("status"))
print("Price:", order.get("price"))
