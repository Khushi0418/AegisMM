
from src.risk.risk_manager import RiskManager


def test_inventory_size_is_capped():
    risk = RiskManager(max_inventory=5)

    assert risk.allowed_size("buy", 3, 5) == 2
    assert risk.allowed_size("sell", -3, 5) == 2


def test_inventory_limit_does_not_trigger_global_halt():
    risk = RiskManager(max_inventory=5)

    assert risk.check(0, 0)
    assert risk.check(5, 0)
    assert risk.check(-5, 0)

    # At maximum long inventory, buying is blocked,
    # but selling is still allowed.
    assert risk.allowed_size("buy", 5, 3) == 0
    assert risk.allowed_size("sell", 5, 3) == 3

    # At maximum short inventory, selling is blocked,
    # but buying is still allowed.
    assert risk.allowed_size("sell", -5, 3) == 0
    assert risk.allowed_size("buy", -5, 3) == 3


def test_kill_switch_triggers_on_drawdown():
    risk = RiskManager(max_inventory=20, max_drawdown=10)

    assert risk.check(0, 0)
    assert risk.check(0, 15)
    assert not risk.check(0, 4)

    # Once triggered, the kill switch remains active.
    assert not risk.check(0, 20)
    assert risk.allowed_size("buy", 0, 3) == 0
