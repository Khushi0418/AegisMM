from src.analytics.runner import run_strategy

def test_simulation_returns_finite_results():
    frame, metrics = run_strategy("aegismm", steps=300, seed=7)
    assert len(frame) == 300
    assert frame["pnl"].notna().all()
    assert abs(frame["inventory"]).max() <= 20
    assert metrics["fills"] >= 0
