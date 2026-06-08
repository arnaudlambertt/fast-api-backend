.PHONY: dev prod install lint

install:
	uv sync

dev-server:
	uv run uvicorn main:app --reload --host localhost --port 8000

prod-server:
        uv run uvicorn main:app --host 0.0.0.0 --port 8000

lint:
	uv run pyrefly check
