
from .base_strategy import BaseStrategy, Quote


class AegisMMStrategy(BaseStrategy):
    name = "aegismm"

    def __init__(
        self,
        gamma=0.002,
        base_half_spread=0.04,
        max_size=3,
        toxicity_limit=0.72,
        max_inventory=20
    ):
        self.gamma = gamma
        self.base_half_spread = base_half_spread
        self.max_size = max_size
        self.toxicity_limit = toxicity_limit
        self.max_inventory = max_inventory

    def quote(self, mid, inventory, volatility,
              imbalance, toxicity, risk_ok=True):

        if not risk_ok:
            return Quote(mid, mid, 0, 0, "risk_halt")

        toxicity = max(0.0, min(1.0, toxicity))

        # Smaller inventory skew, proportional to position size.
        reservation = mid - self.gamma * inventory

        # Adaptive spread, capped to remain compatible with
        # the current simplified execution model.
        half = (
            self.base_half_spread
            + 0.20 * max(volatility, 0)
            + 0.015 * toxicity
        )
        half = min(half, 0.075)

        # Reduce quote size as toxicity increases.
        size = round(self.max_size * (1 - 0.75 * toxicity))
        size = max(1, size)

        reservation += 0.01 * imbalance

        bid_size = size
        ask_size = size

        # Enforce inventory boundaries.
        if inventory >= self.max_inventory:
            bid_size = 0

        if inventory <= -self.max_inventory:
            ask_size = 0

        # During high toxicity, retain only the side that
        # reduces an existing inventory position.
        if toxicity >= self.toxicity_limit:
            if inventory > 0:
                bid_size = 0
                ask_size = 1
            elif inventory < 0:
                bid_size = 1
                ask_size = 0
            else:
                bid_size = 0
                ask_size = 0

        reason = "adaptive"

        if toxicity >= self.toxicity_limit:
            reason = "toxicity_control"
        elif bid_size == 0 or ask_size == 0:
            reason = "inventory_control"

        return Quote(
            reservation - half,
            reservation + half,
            bid_size,
            ask_size,
            reason
        )
