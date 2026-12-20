.PHONY: setup up down test test-all bench
setup:
	pip install -r requirements-dev.txt
up:
	docker compose up -d
down:
	docker compose down
test:
	pytest -m "not slow"
test-all:
	pytest
bench:
	python benchmarks/slots_memory.py && python benchmarks/compression.py
