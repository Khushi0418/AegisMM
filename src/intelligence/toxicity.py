
import numpy as np


class ToxicityDetector:
    """
    Heuristic toxicity detector based on persistent order flow
    and price movement.

    Score is bounded between 0 and 1.
    """

    def __init__(self, window=20):
        self.window = window
        self.imbalances = []
        self.returns = []

    def update(self, imbalance, price_return):
        imbalance = float(np.clip(imbalance, -1, 1))
        price_return = float(price_return)

        self.imbalances.append(imbalance)
        self.returns.append(price_return)

        self.imbalances = self.imbalances[-self.window:]
        self.returns = self.returns[-self.window:]

        # Persistent directional order flow.
        persistence = abs(np.mean(self.imbalances))

        # Measure price movement relative to a reference scale.
        return_signal = min(abs(price_return) / 0.12, 1.0)

        # Reward agreement between order flow and price direction.
        directional_agreement = 0.0
        if len(self.imbalances) >= 2:
            flow_direction = np.sign(np.mean(self.imbalances))
            return_direction = np.sign(np.mean(self.returns))

            if flow_direction != 0 and flow_direction == return_direction:
                directional_agreement = persistence

        toxicity = (
            0.35 * persistence
            + 0.25 * return_signal
            + 0.40 * directional_agreement
        )

        return float(np.clip(toxicity, 0.0, 1.0))
