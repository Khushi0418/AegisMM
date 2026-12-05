# AegisMM – An Adversarial-Resilient Algorithmic Market-Making Agent

AegisMM is a single-asset algorithmic market-making research simulator designed to study adverse selection, inventory risk, and adaptive quoting under normal and adversarial market conditions.

It compares three strategies:

1. **Symmetric:** Fixed-spread market-making baseline.
2. **Avellaneda–Stoikov:** Inventory-aware, Avellaneda–Stoikov-style quoting baseline.
3. **AegisMM:** Adaptive quoting using order-flow imbalance, a toxicity heuristic, inventory-aware reservation pricing, and risk controls.

> **Disclaimer:** AegisMM is an educational research simulator. It does not connect to a live exchange or place real orders. Its results are synthetic and do not establish live trading profitability.

## Key Features

- Synthetic market simulation with random, momentum, informed, large-order, and adversarial trading agents.
- Order-flow imbalance and toxicity estimation.
- Adaptive bid/ask spread and quote sizing.
- Inventory-aware reservation pricing.
- Simulated execution with fees, trade-volume limits, and inventory constraints.
- Drawdown-based risk halt.
- Comparison of baseline and adaptive strategies.
- Streamlit dashboard with original and adversarial market modes.
- Automated tests for core components and execution constraints.
- Reproducible multi-seed benchmarking.

## Quick Start

**Requirements:** Python 3.12.

### Local installation

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m src.main --steps 2000
```

### Run the dashboard

Windows PowerShell:

```powershell
$env:PYTHONPATH = (Get-Location).Path
streamlit run dashboard/app.py
```

Open the local Streamlit URL displayed in the terminal.

### Run automated tests

```bash
python -m pytest -v
```

### Run with Docker

Build:

```bash
docker build -t aegismm:latest .
```

Run:

```bash
docker run --rm aegismm:latest
```

To preserve the generated CSV in the current project directory on Windows PowerShell:

```powershell
docker run --rm -v "${PWD}:/app" aegismm:latest
```

## Benchmarking

The benchmark runner supports:

- Fixed-seed strategy comparison.
- Original and adversarial market modes.
- Multi-seed experiments.
- P&L, Sharpe ratio, maximum drawdown, fills, and average inventory metrics.

The 20-seed experiment used seeds 42–61, 2,000 steps per simulation, three strategies, and two market modes.

### Mean results across 20 seeds

| Market mode | Strategy | Net P&L | Sharpe | Max drawdown |
|---|---|---:|---:|---:|
| Original | Symmetric | 152.88 | 3.37 | 8.63 |
| Original | Avellaneda–Stoikov | 151.28 | 3.57 | 8.45 |
| Original | AegisMM | 175.76 | 4.07 | 7.60 |
| Adversarial | Symmetric | 106.21 | 2.15 | 12.75 |
| Adversarial | Avellaneda–Stoikov | 105.11 | 2.17 | 12.58 |
| Adversarial | AegisMM | 136.21 | 3.14 | 8.67 |

All values are synthetic simulation results. Refer to the benchmark CSV files for detailed results and variability across seeds.

## Project Structure

```text
AegisMM/
├── config/
├── dashboard/
├── src/
│   ├── analytics/
│   ├── execution/
│   ├── intelligence/
│   ├── market/
│   ├── risk/
│   └── strategies/
├── tests/
├── Dockerfile
├── requirements.txt
├── README.md
└── SUBMISSION.md
```

## Limitations

- Single-asset synthetic market.
- Simplified execution and fill assumptions; no exchange queue-position modelling.
- No real exchange connectivity or live order execution.
- Toxicity is a heuristic rather than a trained predictive model.
- No production-grade distributed or concurrent execution infrastructure.

## Reproducibility

Dependencies are pinned in `requirements.txt`. The market simulator accepts a random seed so experiments can be reproduced.

Always report the seed, number of simulation steps, market mode, fees, and simulator assumptions alongside benchmark results.