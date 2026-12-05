
.PHONY: run local-run test dashboard

# Build the Docker image and execute the benchmark
run:
	docker build -t aegismm:latest .
	docker run --rm aegismm:latest

# Run directly using the local Python environment
local-run:
	python -m src.main --steps 2000

# Run automated tests
test:
	python -m pytest -q

# Launch the Streamlit dashboard
dashboard:
	streamlit run dashboard/app.py
