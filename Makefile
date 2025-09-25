.PHONY: run test

run:
	./venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

test:
	./venv/bin/pytest
