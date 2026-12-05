
import numpy as np

from src.market.agents import (
    RandomTrader,
    MomentumTrader,
    InformedTrader,
    LargeOrderTrader,
    AdversarialMarket
)


def test_random_trader_generates_valid_orders():
    trader = RandomTrader()
    rng = np.random.default_rng(42)

    for _ in range(100):
        order = trader.generate_order(rng, [100.0])
        assert order != 0
        assert 1 <= abs(order) <= 5


def test_momentum_trader_follows_price_direction():
    trader = MomentumTrader(lookback=3)
    rng = np.random.default_rng(42)

    rising_prices = [100, 101, 102, 103]
    falling_prices = [103, 102, 101, 100]

    assert trader.generate_order(rng, rising_prices) > 0
    assert trader.generate_order(rng, falling_prices) < 0


def test_informed_trader_follows_signal():
    trader = InformedTrader()
    rng = np.random.default_rng(42)

    buy_order = trader.generate_order(rng, [100], informed_signal=1)
    sell_order = trader.generate_order(rng, [100], informed_signal=-1)
    no_order = trader.generate_order(rng, [100], informed_signal=0)

    assert buy_order > 0
    assert sell_order < 0
    assert no_order == 0


def test_large_order_trader_generates_bursts():
    trader = LargeOrderTrader(burst_probability=1.0)
    rng = np.random.default_rng(42)

    orders = [
        trader.generate_order(rng, [100])
        for _ in range(8)
    ]

    assert all(order != 0 for order in orders)
    assert all(abs(order) >= 8 for order in orders)


def test_adversarial_market_generates_flow():
    market = AdversarialMarket()
    rng = np.random.default_rng(42)

    sign, imbalance, volume = market.generate_flow(
        rng, [100, 101, 102, 103], informed_signal=1
    )

    assert sign in (-1, 1)
    assert -1 <= imbalance <= 1
    assert volume >= 0
