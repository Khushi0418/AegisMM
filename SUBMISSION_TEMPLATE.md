# SUBMISSION.md template — complete with measured results before submission

## Submission Header
Problem 3 – Adversarial Market-Making Agent  
Candidate Name: [Full Name]  
Institution & Roll Identifier: [College | Roll Number]  
GitHub Repository Link: [URL]  
Target Commit Hash: [SHA]

## 1. Problem Definition
Describe the market-making problem and the risks of adverse selection and inventory accumulation.

## 2. Solution Approach with Use Case
Explain the market simulator, baseline strategies, AegisMM adaptive quoting, execution and risk controls.

## 3. User Interface
Describe the Streamlit dashboard and its market, inventory, toxicity and performance views.

## 4. System Architecture & Technical Approach
Explain the strategy equations, order-flow imbalance, toxicity heuristic, execution model and module boundaries.

## 5. Invariants, Concurrency & Edge Conditions
Document tested invariants: inventory cap, valid orders, accounting consistency, risk halt, and edge-case behavior. Only claim guarantees actually enforced and tested.

## 6. Empirical Benchmarks & Performance Metrics
Insert actual results from the fixed-seed benchmark. Include steps, seed, Python version, hardware, fees and simulator assumptions. Do not fabricate results.

## 7. Trade-Off Analysis & Scalability Limits
Discuss the simplified fill model, single-asset simulation, in-memory processing and how to scale/replace components.

## 8. AI Assistance Audit Log
List AI tools actually used. Document one real generated mistake, how it was detected, and the correction. Do not invent an incident.
