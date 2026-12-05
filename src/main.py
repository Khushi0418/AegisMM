import argparse
from src.analytics.runner import run_benchmark

def main():
    parser = argparse.ArgumentParser(description="Run AegisMM market-making simulation")
    parser.add_argument("--steps", type=int, default=2000)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    frames, summary = run_benchmark(args.steps, args.seed)
    print("\nAegisMM benchmark (synthetic market; not live performance)\n")
    print(summary.round(4).to_string())
    frames["aegismm"].to_csv("aegismm_run.csv", index=False)
    print("\nSaved AegisMM run to aegismm_run.csv")

if __name__ == "__main__":
    main()
