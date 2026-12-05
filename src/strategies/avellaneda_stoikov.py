
from .base_strategy import BaseStrategy, Quote


class AvellanedaStoikovStrategy(BaseStrategy):
    name = "avellaneda_stoikov"

    def __init__(
        self,
        gamma=0.5,
        base_half_spread=0.05,
        size=2,
        horizon=1.0
    ):
        self.gamma = gamma
        self.base_half_spread = base_half_spread
        self.size = size
        self.horizon = horizon

    def quote(
        self, mid, inventory, volatility,
        imbalance, toxicity, risk_ok=True
    ):
        if not risk_ok:
            return Quote(mid, mid, 0, 0, "risk_halt")

        sigma2 = max(volatility, 0.005) ** 2

        reservation = (
            mid - inventory * self.gamma * sigma2 * self.horizon
        )

        half = (
            self.base_half_spread
            + self.gamma * sigma2 * self.horizon
        )

        return Quote(
            reservation - half,
            reservation + half,
            self.size,
            self.size,
            "inventory_aware"
        )
