from dataclasses import dataclass, field

@dataclass(order=True)
class LimitOrder:
    price: float
    quantity: int
    side: str = field(compare=False)
    order_id: int = field(compare=False, default=0)

class OrderBook:
    """Small price-time priority book used for deterministic unit tests."""
    def __init__(self):
        self.bids = []
        self.asks = []
        self._next_id = 1

    def add(self, side: str, price: float, quantity: int):
        if side not in ("buy", "sell") or price <= 0 or quantity <= 0:
            raise ValueError("Invalid order")
        order = LimitOrder(float(price), int(quantity), side, self._next_id)
        self._next_id += 1
        (self.bids if side == "buy" else self.asks).append(order)
        self._sort()
        return order.order_id

    def _sort(self):
        self.bids.sort(key=lambda x: (-x.price, x.order_id))
        self.asks.sort(key=lambda x: (x.price, x.order_id))

    def best_bid(self):
        return self.bids[0].price if self.bids else None

    def best_ask(self):
        return self.asks[0].price if self.asks else None

    def cancel(self, order_id: int):
        before = len(self.bids) + len(self.asks)
        self.bids = [o for o in self.bids if o.order_id != order_id]
        self.asks = [o for o in self.asks if o.order_id != order_id]
        return before != len(self.bids) + len(self.asks)
