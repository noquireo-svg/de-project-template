.RECIPEPREFIX := >
.PHONY: up down destroy test lint format

up:
> docker compose up -d --wait

down:
> docker compose down

destroy:
> docker compose down -v

test:
> uv run pytest

lint:
> uv run ruff check .
> uv run ruff format --check .

format:
> uv run ruff check --fix .
> uv run ruff format .
