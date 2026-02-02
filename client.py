from binance.client import Client
import logging

def get_client(api_key: str, api_secret: str):
    try:
        client = Client(api_key, api_secret, testnet=True)

        # Explicitly set Futures Testnet URL
        client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logging.info("Connected to Binance Futures Testnet (USDT-M)")
        return client

    except Exception as e:
        logging.error(f"Failed to connect to Binance: {e}")
        raise
