import numpy as np
import pandas as pd
from src.market.simulator import MarketSimulator
from src.intelligence.fair_value import order_flow_imbalance
from src.intelligence.toxicity import ToxicityDetector
from src.risk.risk_manager import RiskManager
from src.execution.execution_engine import ExecutionEngine
from src.strategies.symmetric import SymmetricStrategy
from src.strategies.avellaneda_stoikov import AvellanedaStoikovStrategy
from src.strategies.aegismm import AegisMMStrategy
from src.analytics.metrics import calculate_metrics

def run_strategy(strategy_name="aegismm", steps=2000, seed=42, adversarial=False):
    market = MarketSimulator(seed=seed, adversarial=adversarial)
    strategies = {
        "symmetric": SymmetricStrategy(),
        "avellaneda_stoikov": AvellanedaStoikovStrategy(),
        "aegismm": AegisMMStrategy(),
    }
    if strategy_name not in strategies:
        raise ValueError(f"Unknown strategy: {strategy_name}")
    strategy = strategies[strategy_name]
    risk = RiskManager(max_inventory=20, max_drawdown=100)
    execution = ExecutionEngine(fee_bps=1.0)
    detector = ToxicityDetector()
    rows, previous_mid = [], market.mid
    for step in range(1, steps + 1):
        event = market.step()
        imbalance = order_flow_imbalance(event.bid_volume, event.ask_volume)
        toxicity = detector.update(imbalance, event.mid - previous_mid)
        previous_mid = event.mid
        risk_ok = risk.check(execution.inventory, execution.mark_to_market(event.mid))
        quote = strategy.quote(event.mid, execution.inventory, event.volatility,
                               imbalance, toxicity, risk_ok)
        execution.process(quote, event.trade_sign, event.mid, event.trade_volume)
        pnl = execution.mark_to_market(event.mid)
        rows.append({
            "steps": step, "mid": event.mid, "bid": quote.bid, "ask": quote.ask,
            "inventory": execution.inventory, "pnl": pnl, "toxicity": toxicity,
            "imbalance": imbalance, "fills": execution.fills,
            "bid_size": quote.bid_size, "ask_size": quote.ask_size,
            "reason": quote.reason,
        })
    frame = pd.DataFrame(rows)
    return frame, calculate_metrics(rows)


def run_benchmark(steps=2000, seed=42, adversarial=False):
    results = {}
    frames = {}

    for name in ("symmetric", "avellaneda_stoikov", "aegismm"):
        frame, metrics = run_strategy(
            strategy_name=name,
            steps=steps,
            seed=seed,
            adversarial=adversarial
        )

        frames[name] = frame
        results[name] = metrics

    return frames, pd.DataFrame(results).T


def run_multi_seed_benchmark(steps=2000, start_seed=42, num_seeds=20):
    records = []

    for adversarial in (False, True):
        mode = "adversarial" if adversarial else "original"

        for seed in range(start_seed, start_seed + num_seeds):
            for name in ("symmetric", "avellaneda_stoikov", "aegismm"):
                _, metrics = run_strategy(
                    strategy_name=name,
                    steps=steps,
                    seed=seed,
                    adversarial=adversarial
                )

                records.append({
                    "mode": mode,
                    "seed": seed,
                    "strategy": name,
                    **metrics
                })

    detailed = pd.DataFrame(records)

    summary = detailed.groupby(
        ["mode", "strategy"]
    ).agg({
        "net_pnl": ["mean", "std"],
        "sharpe": ["mean", "std"],
        "max_drawdown": ["mean", "std"],
        "fills": "mean",
        "avg_inventory": "mean"
    }).round(4)

    return detailed, summary

