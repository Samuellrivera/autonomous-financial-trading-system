import time, uuid
class ExecutionSimulator:
    def __init__(self):
        self.orders = []

    def execute_market(self, symbol, size, price):
        # Immediate execution at given price (simulation)
        order = {
            "id": str(uuid.uuid4()),
            "symbol": symbol,
            "size": size,
            "price": price,
            "ts": time.time(),
            "status": "filled"
        }
        self.orders.append(order)
        return order
