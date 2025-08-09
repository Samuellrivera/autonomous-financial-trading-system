from .market_feed import MockMarketFeed
from .strategies import MeanReversionStrategy, MomentumStrategy
from .execution import ExecutionSimulator
from .portfolio import Portfolio
import threading, time

class TradingManager:
    def __init__(self):
        self.market_feed = MockMarketFeed()
        self.exec = ExecutionSimulator()
        self.portfolio = Portfolio()
        self.strategies = [MeanReversionStrategy(), MomentumStrategy()]
        self.latest_prices = {}
        self.metrics = {"nav": [], "ts": []}
        # subscribe strategies to feed
        self.market_feed.subscribe(self._on_prices)

    def _on_prices(self, prices):
        self.latest_prices = prices
        # aggregate signals from strategies
        signals = {}
        for strat in self.strategies:
            s = strat.on_prices(prices)
            for k,v in s.items():
                signals[k] = signals.get(k, 0) + v
        # simple risk filter and sizing
        for sym, score in signals.items():
            size = self._size_from_score(score, prices.get(sym,1))
            if abs(size) > 0:
                order = self.exec.execute_market(sym, size, prices[sym])
                self.portfolio.apply_trade(order)
        # record metrics
        self.metrics['nav'].append(self.portfolio.nav(prices))
        self.metrics['ts'].append(time.time())

    def _size_from_score(self, score, price):
        # cap position size and use cash fraction
        max_cash_per_trade = 0.02 * self.portfolio.cash  # 2% of cash
        size = (max_cash_per_trade / max(1e-6, price)) * (score/1.0)
        # ensure integer-ish sizing for simplicity
        return round(size, 4)

    def execute_market_order(self, symbol, size):
        price = self.latest_prices.get(symbol, None)
        if price is None:
            price = 0.0
        order = self.exec.execute_market(symbol, size, price)
        self.portfolio.apply_trade(order)
        return order

    def status(self):
        return {
            "positions": self.portfolio.positions,
            "cash": self.portfolio.cash,
            "latest_prices": self.latest_prices
        }

    def metrics(self):
        return self.metrics
