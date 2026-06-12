.PHONY: dev-server prod-server install lint sqlc migrate-up migrate-down

install:
	uv sync

dev-server:
	uv run uvicorn main:app --reload --host 0.0.0.0 --port 8000

prod-server:
	uv run uvicorn main:app --host 0.0.0.0 --port 8000

lint:
	uv run pyrefly check

sqlc:
	sqlc generate

migrate-up:
	goose -dir app/infrastructure/db/postgres/migrations postgres "postgresql://$(POSTGRES_USER):$(POSTGRES_PASSWORD)@$(POSTGRES_HOST):$(POSTGRES_PORT)/$(POSTGRES_DB)" up


migrate-down:
	goose -dir app/infrastructure/db/postgres/migrations postgres "postgresql://$(POSTGRES_USER):$(POSTGRES_PASSWORD)@$(POSTGRES_HOST):$(POSTGRES_PORT)/$(POSTGRES_DB)" down
