.PHONY: run test dashboard
run:
	python -m src.main --steps 2000
test:
	pytest -q
dashboard:
	streamlit run dashboard/app.py
