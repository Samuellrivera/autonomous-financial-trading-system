class Portfolio:
    def __init__(self, cash=100000.0):
        self.cash = cash
        self.positions = {}  # symbol -> size (positive long, negative short)
        self.history = []

    def apply_trade(self, order):
        symbol = order['symbol']
        size = order['size']
        price = order['price']
        cost = size * price
        self.positions[symbol] = self.positions.get(symbol, 0) + size
        self.cash -= cost
        self.history.append(order)

    def nav(self, market_prices):
        nav = self.cash
        for s, size in self.positions.items():
            nav += market_prices.get(s, 0) * size
        return nav
