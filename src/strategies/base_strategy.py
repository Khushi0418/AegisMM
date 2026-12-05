from dataclasses import dataclass

@dataclass
class Quote:
    bid: float
    ask: float
    bid_size: int
    ask_size: int
    reason: str = "normal"

class BaseStrategy:
    name = "base"
    def quote(self, mid, inventory, volatility, imbalance, toxicity, risk_ok=True):
        raise NotImplementedError
