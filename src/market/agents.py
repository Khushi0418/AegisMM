
import numpy as np


class TraderAgent:
    """Base class for synthetic market participants."""

    def generate_order(self, rng, price_history, informed_signal=0):
        raise NotImplementedError


class RandomTrader(TraderAgent):
    """Submits orders with random direction and size."""

    def generate_order(self, rng, price_history, informed_signal=0):
        side = int(rng.choice([-1, 1]))
        size = int(rng.integers(1, 6))
        return side * size


class MomentumTrader(TraderAgent):
    """Trades in the direction of recent price movement."""

    def __init__(self, lookback=5):
        self.lookback = lookback

    def generate_order(self, rng, price_history, informed_signal=0):
        if len(price_history) <= self.lookback:
            return 0

        movement = price_history[-1] - price_history[-self.lookback - 1]

        if movement > 0:
            return int(rng.integers(1, 6))
        elif movement < 0:
            return -int(rng.integers(1, 6))

        return 0


class InformedTrader(TraderAgent):
    """Trades using a directional information signal."""

    def generate_order(self, rng, price_history, informed_signal=0):
        if informed_signal == 0:
            return 0

        size = int(rng.integers(3, 9))
        return int(np.sign(informed_signal) * size)


class LargeOrderTrader(TraderAgent):
    """Creates persistent bursts of larger orders."""

    def __init__(self, burst_probability=0.12):
        self.burst_probability = burst_probability
        self.active_side = 0
        self.remaining_orders = 0

    def generate_order(self, rng, price_history, informed_signal=0):
        if self.remaining_orders <= 0:
            if rng.random() < self.burst_probability:
                self.active_side = int(rng.choice([-1, 1]))
                self.remaining_orders = int(rng.integers(3, 9))
            else:
                return 0

        self.remaining_orders -= 1
        size = int(rng.integers(8, 16))

        return self.active_side * size


class AdversarialMarket:
    """Combines independent trader agents into one market order flow."""

    def __init__(self):
        self.agents = [
            RandomTrader(),
            MomentumTrader(),
            InformedTrader(),
            LargeOrderTrader()
        ]

    def generate_flow(self, rng, price_history, informed_signal=0):
        orders = [
            agent.generate_order(
                rng, price_history, informed_signal
            )
            for agent in self.agents
        ]

        net_order = sum(orders)
        total_volume = sum(abs(order) for order in orders)

        if net_order > 0:
            trade_sign = 1
        elif net_order < 0:
            trade_sign = -1
        else:
            trade_sign = int(rng.choice([-1, 1]))

        imbalance = (
            net_order / total_volume if total_volume > 0 else 0.0
        )

        return trade_sign, imbalance, total_volume
