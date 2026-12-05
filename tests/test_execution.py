
from types import SimpleNamespace

from src.execution.execution_engine import ExecutionEngine


def make_quote(bid_size=3, ask_size=3, bid=99.95, ask=100.05):
    return SimpleNamespace(
        bid=bid,
        ask=ask,
        bid_size=bid_size,
        ask_size=ask_size
    )


def test_zero_trade_volume_no_fill():
    engine = ExecutionEngine()
    quote = make_quote()

    filled = engine.process(quote, 1, 100, 0)

    assert filled == 0
    assert engine.inventory == 0
    assert engine.cash == 0


def test_trade_volume_limits_fill():
    engine = ExecutionEngine()
    quote = make_quote(ask_size=5)

    filled = engine.process(quote, 1, 100, 2)

    assert filled == 2
    assert engine.inventory == -2


def test_fill_cannot_exceed_quote_size():
    engine = ExecutionEngine()
    quote = make_quote(ask_size=2)

    filled = engine.process(quote, 1, 100, 10)

    assert filled == 2
    assert engine.inventory == -2


def test_inventory_limit_is_respected():
    engine = ExecutionEngine(max_inventory=5)
    engine.inventory = 4
    quote = make_quote(bid_size=5)

    filled = engine.process(quote, -1, 100, 10)

    assert filled == 1
    assert engine.inventory == 5


def test_cash_inventory_and_fee_accounting():
    engine = ExecutionEngine(fee_bps=1.0)
    quote = make_quote(ask_size=2, ask=100)

    filled = engine.process(quote, 1, 100, 2)

    expected_fee = 2 * 100 * 0.0001

    assert filled == 2
    assert engine.inventory == -2
    assert engine.cash == 200 - expected_fee
    assert abs(engine.fees - expected_fee) < 1e-9
    assert engine.fills == 1
