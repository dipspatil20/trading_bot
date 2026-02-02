from binance.client import Client
import logging

TESTNET_URL = "https://testnet.binancefuture.com"

def get_client(api_key: str, api_secret: str):
    try:
        client = Client(api_key, api_secret)
        client.FUTURES_URL = TESTNET_URL
        logging.info("Connected to Binance Futures Testnet")
        return client
    except Exception as e:
        logging.error(f"Failed to connect to Binance: {e}")
        raise
