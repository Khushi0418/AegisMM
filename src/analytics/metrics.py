import numpy as np

def calculate_metrics(rows):
    if not rows:
        return {"net_pnl": 0.0, "sharpe": 0.0, "max_drawdown": 0.0,
                "fills": 0, "fill_rate": 0.0, "avg_inventory": 0.0}
    pnl = np.asarray([r["pnl"] for r in rows], dtype=float)
    changes = np.diff(pnl)
    std = changes.std() if len(changes) else 0.0
    sharpe = float(changes.mean() / std * np.sqrt(252)) if std > 1e-12 else 0.0
    peak = np.maximum.accumulate(pnl)
    drawdown = peak - pnl
    return {
        "net_pnl": float(pnl[-1]),
        "sharpe": sharpe,
        "max_drawdown": float(drawdown.max()),
        "fills": int(rows[-1]["fills"]),
        "fill_rate": float(rows[-1]["fills"] / max(1, rows[-1]["steps"])),
        "avg_inventory": float(np.mean([r["inventory"] for r in rows])),
    }
