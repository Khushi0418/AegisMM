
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

    def quote(
        self, mid, inventory, volatility,
        imbalance, toxicity, risk_ok=True
    ):
        if not risk_ok:
            return Quote(mid, mid, 0, 0, "risk_halt")

        toxicity = max(0.0, min(1.0, toxicity))

        # Reservation price: increasingly penalize inventory.
        inventory_ratio = max(
            -1.0,
            min(1.0, inventory / self.max_inventory)
        )

        reservation = (
            mid
            - self.gamma * inventory
            - 0.0125 * inventory_ratio
        )

        # Preserve adaptive spread logic.
        half = (
            self.base_half_spread
            + 0.20 * max(volatility, 0)
            + 0.015 * toxicity
        )
        half = min(half, 0.075)

        # Reduce quote size as inventory exposure increases.
        exposure = abs(inventory_ratio)

        size_factor = max(0.50, 1.0 - 0.50 * exposure)
        toxicity_factor = max(0.25, 1.0 - 0.75 * toxicity)

        size = max(
            1,
            round(self.max_size * size_factor * toxicity_factor)
        )

        bid_size = size
        ask_size = size

        # Graduated inventory control.
        if inventory > 0:
            bid_size = max(0, round(size * (1 - 0.50* exposure)))
        elif inventory < 0:
            ask_size = max(0, round(size * (1 - exposure)))

        # Hard inventory limits.
        if inventory >= self.max_inventory:
            bid_size = 0

        if inventory <= -self.max_inventory:
            ask_size = 0

        # Toxicity control.
        if toxicity >= self.toxicity_limit:
            if inventory > 0:
                bid_size = 0
                ask_size = min(ask_size, 1)
            elif inventory < 0:
                bid_size = min(bid_size, 1)
                ask_size = 0
            else:
                bid_size = 0
                ask_size = 0

        # Incorporate order-flow imbalance.
        reservation += 0.01 * imbalance

        reason = "adaptive"
        if toxicity >= self.toxicity_limit:
            reason = "toxicity_control"
        elif exposure >= 0.75:
            reason = "high_inventory_control"
        elif exposure >= 0.25:
            reason = "inventory_control"

        return Quote(
            reservation - half,
            reservation + half,
            bid_size,
            ask_size,
            reason
        )
