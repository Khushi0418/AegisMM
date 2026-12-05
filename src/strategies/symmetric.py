from .base_strategy import BaseStrategy, Quote

class SymmetricStrategy(BaseStrategy):
    name = "symmetric"
    def __init__(self, half_spread=0.05, size=2):
        self.half_spread, self.size = half_spread, size
    def quote(self, mid, inventory, volatility, imbalance, toxicity, risk_ok=True):
        return Quote(mid-self.half_spread, mid+self.half_spread,
                     self.size if risk_ok else 0, self.size if risk_ok else 0)
