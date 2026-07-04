from binance.client import Client
from config import API_KEY, API_SECRET

class BinanceClient:

    def __init__(self):
        self.client = Client(API_KEY, API_SECRET, testnet=True)

    def get_client(self):
        return self.client