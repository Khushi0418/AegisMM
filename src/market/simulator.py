
from dataclasses import dataclass
import numpy as np

from src.market.agents import AdversarialMarket


@dataclass
class MarketEvent:
    mid: float
    bid_volume: float
    ask_volume: float
    trade_sign: int
    volatility: float
    trade_volume: float=0.0
    


class MarketSimulator:
    """
    Synthetic market generator.

    Supports:
    1. Original periodic toxic-flow simulation.
    2. Agent-based adversarial market simulation.
    """

    def __init__(
        self,
        initial_price=100.0,
        seed=42,
        adversarial=False
    ):
        self.rng = np.random.default_rng(seed)
        self.mid = float(initial_price)
        self.prev_mid = self.mid
        self.t = 0

        self.adversarial = adversarial
        self.price_history = [self.mid]

        self.adversarial_market = (
            AdversarialMarket() if adversarial else None
        )

    def step(self) -> MarketEvent:
        self.t += 1

        if self.adversarial:
            return self._adversarial_step()

        return self._original_step()

    def _original_step(self):
        toxic_regime = (self.t % 250) >= 180

        sign = int(self.rng.choice([-1, 1]))
        shock = self.rng.normal(0, 0.025)

        if toxic_regime:
            sign = 1 if (self.t // 10) % 2 == 0 else -1
            shock += sign * self.rng.uniform(0.015, 0.055)

        self.prev_mid = self.mid
        self.mid = max(0.01, self.mid + shock)

        imbalance = self.rng.normal(0, 0.18)

        if toxic_regime:
            imbalance += sign * 0.55

        total = float(self.rng.uniform(20, 100))

        bid_vol = max(1.0, total * (0.5 + imbalance / 2))
        ask_vol = max(1.0, total * (0.5 - imbalance / 2))

        self.price_history.append(self.mid)

        return MarketEvent(
            mid=self.mid,
            bid_volume=bid_vol,
            ask_volume=ask_vol,
            trade_sign=sign,
            volatility=abs(self.mid - self.prev_mid),
            trade_volume=total
        )

    def _adversarial_step(self):
        # Hidden directional information available to the informed trader.
        informed_signal = int(self.rng.choice([-1, 1]))

        sign, imbalance, total_volume = (
            self.adversarial_market.generate_flow(
                self.rng,
                self.price_history,
                informed_signal
            )
        )

        # Price responds to both public order flow and the information signal.
        noise = self.rng.normal(0, 0.025)
        information_impact = 0.012 * informed_signal
        order_impact = 0.0005 * imbalance * total_volume

        shock = noise + information_impact + order_impact

        self.prev_mid = self.mid
        self.mid = max(0.01, self.mid + shock)

        bid_vol = max(
            1.0, total_volume * (0.5 + imbalance / 2)
        )
        ask_vol = max(
            1.0, total_volume * (0.5 - imbalance / 2)
        )

        self.price_history.append(self.mid)

        # Retain only recent prices for momentum calculations.
        self.price_history = self.price_history[-100:]

        return MarketEvent(
            mid=self.mid,
            bid_volume=bid_vol,
            ask_volume=ask_vol,
            trade_sign=sign,
            volatility=abs(self.mid - self.prev_mid),
            trade_volume=total_volume
        )
