from client import get_client
from logging_config import setup_logging

setup_logging()

API_KEY = "cevxKFfgcA8oBebfbe57B2VY9A5vGYTBfLIAox9Lnel8vGRW9uFOarpHyqiPoDrW"
API_SECRET = "nMGa15YIBxXzOmuIwIVbje505nHtlNEM3wHxlqjB9tb2kDspJY6rsB2PDm0Llcou"

client = get_client(API_KEY, API_SECRET)
print(client.futures_ping())