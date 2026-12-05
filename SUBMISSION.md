# AegisMM – An Adversarial-Resilient Algorithmic Market-Making Agent

**Problem ID:** 3 – Adversarial Market-Making Agent  
**Candidate Name:** KHUSHI SINGH 
**Institution:** Vellore Institute of Technology  
**Roll Number:** 23BCE0266  
**GitHub Repository:** https://github.com/Khushi0418/AegisMM  
**Initial Code Snapshot Commit:** 1054205d2fac312fc28ca577a6dfef8a644f47f1

## 1. Problem Definition

Market makers continuously provide bid and ask quotes while managing inventory and adverse-selection risk. Informed or aggressive traders can exploit stale quotes, while persistent one-sided order flow can create unwanted inventory exposure.

AegisMM addresses these challenges through adaptive quoting, order-flow toxicity estimation, inventory-aware pricing, and risk controls in a synthetic market environment.

## 2. Solution Approach and Use Case

The system simulates normal and adversarial market conditions using random, momentum, informed, and large-order trading agents.

It compares three strategies: a fixed-spread symmetric baseline, an Avellaneda–Stoikov-style inventory-aware baseline, and AegisMM.

AegisMM adjusts its reservation price, spread, and quote size according to inventory, volatility, order-flow imbalance, and estimated toxicity. When toxicity exceeds a configured threshold, it reduces quoting activity and prioritizes inventory reduction.

## 3. User Interface

The Streamlit dashboard allows users to select original or adversarial market conditions, execute strategy benchmarks, and compare P&L, Sharpe ratio, drawdown, fills, inventory, and strategy behaviour.

## 4. Architecture and Technical Approach

The architecture separates market simulation, intelligence signals, strategies, execution, risk management, and analytics.

- **Market:** Generates synthetic market events and adversarial order flow.
- **Intelligence:** Calculates order-flow imbalance and estimates toxicity using recent imbalance persistence, price movement, and directional agreement.
- **Strategy:** Computes reservation prices and adaptive bid/ask quotes.
- **Execution:** Simulates fills subject to quote size, available trade volume, inventory constraints, and transaction fees.
- **Risk:** Tracks peak P&L and drawdown, triggering a risk halt when the configured threshold is reached.
- **Analytics:** Calculates performance metrics and compares strategies across random seeds.

## 5. Invariants, Edge Cases and Concurrency

Automated tests cover market and order-book behaviour, signal handling, risk controls, and execution constraints.

Execution tests verify that fills do not exceed quote size or available trade volume, inventory limits are respected, zero-volume events produce no fills, and cash, inventory, and fees are accounted for consistently.

The risk manager also supports a drawdown-based halt. The implementation is a sequential simulator; concurrent execution and race-condition guarantees are not claimed.

## 6. Empirical Benchmarks

A multi-seed experiment used 20 seeds (42–61), 2,000 steps per simulation, three strategies, and two market modes: 120 simulations in total.

| Market | Strategy | Mean P&L | Mean Sharpe | Mean max drawdown |
|---|---|---:|---:|---:|
| Original | Symmetric | 152.88 | 3.37 | 8.63 |
| Original | Avellaneda–Stoikov | 151.28 | 3.57 | 8.45 |
| Original | AegisMM | 175.76 | 4.07 | 7.60 |
| Adversarial | Symmetric | 106.21 | 2.15 | 12.75 |
| Adversarial | Avellaneda–Stoikov | 105.11 | 2.17 | 12.58 |
| Adversarial | AegisMM | 136.21 | 3.14 | 8.67 |

In adversarial mode, AegisMM outperformed both baselines on P&L, Sharpe, and maximum drawdown in all 20 paired seeds.

The Docker sample run completed in 3.47 seconds for 2,000 steps on the tested environment (12 CPUs, approximately 7.4 GiB reported memory, Docker Desktop with WSL 2). This is a local measurement, not a hardware-independent guarantee.

Dependencies are pinned in `requirements.txt`; Python 3.12 is used.

## 7. Trade-Offs and Scalability

The simulator prioritizes reproducibility and modularity over exchange-level realism. Its simplified fill model does not account for queue position, network latency, or full order-book matching.

The current implementation is single-asset, sequential, and in-memory. At 10× simulation throughput, potential bottlenecks include sequential event processing, repeated rolling-window signal calculations, and in-memory result storage. These could be addressed through incremental signal updates, optimized event processing, batched analytics, and persistent or streaming data storage. For multi-asset scaling, independent simulations could be distributed across workers.

These are proposed improvements and have not yet been implemented or benchmarked.

## 8. AI Assistance Audit Log

ChatGPT (GPT-6) was used for coding assistance, debugging, test design, documentation, and interpreting benchmark results.

One AI-generated test-fixture mistake used default bid and ask prices outside the execution engine's configured fill thresholds. This caused three execution tests to fail. The issue was identified by inspecting the fill conditions and corrected by moving the test quote prices inside the configured thresholds. The full test suite subsequently passed (20 tests).

All generated code and benchmark outputs were tested locally before inclusion.