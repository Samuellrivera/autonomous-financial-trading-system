import time, random
from collections import defaultdict
import threading

class MockMarketFeed:
    def __init__(self, symbols=None, interval=0.5):
        self.symbols = symbols or ["AAPL", "GOOG", "TSLA"]
        self.interval = interval
        self.prices = {s: 100.0 + i*10 for i,s in enumerate(self.symbols)}
        self.subscribers = []
        self.running = False

    def subscribe(self, cb):
        self.subscribers.append(cb)

    def _tick(self):
        # simple random-walk price update
        for s in self.symbols:
            change = random.gauss(0, 0.5)
            self.prices[s] = max(0.01, self.prices[s] * (1 + change/100))
        snapshot = dict(self.prices)
        for cb in self.subscribers:
            try:
                cb(snapshot)
            except Exception:
                pass

    def run(self):
        self.running = True
        while self.running:
            self._tick()
            time.sleep(self.interval)
