import threading
import time
import requests
from lxml import html

class YahooFinanceWorker(threading.Thread):
    def __init__(self, simbolo):
        super().__init__()
        self._url = f'https://es.finance.yahoo.com/quote/{simbolo}'
        self._xpath = '//fin-streamer[@data-field="regularMarketPrice"]'
        self.start()
        self.simbolo = simbolo
        self.price = None

    def run(self):
        url = f'https://finance.yahoo.com/quote/{self.symbol}'
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'}