# de-project-template

Reusable starter for data engineering projects: Python 3.12, Postgres in Docker,
linting, tests and a Makefile, ready to be copied into a new project.

## Problem it solves

Every data project starts with the same setup: environment, database, lint, tests.
This template gives a working baseline in a few minutes so I can focus on the pipeline.

## Architecture

```mermaid
flowchart LR
    CSV[data/sample_matches.csv] --> PY[ingestion/load_csv.py]
    PY -->|COPY over psycopg| PG[(Postgres 16 container)]
    PG --> VOL[(pgdata volume)]
```

## Quick start

Requirements: Docker, [uv](https://docs.astral.sh/uv/), make.

```bash
cp .env.example .env      # set a real password in .env
make up                   # start Postgres and wait until healthy
uv run python -m ingestion.load_csv
make test
```

| Command        | What it does                                     |
|----------------|--------------------------------------------------|
| `make up`      | Start Postgres in the background                 |
| `make down`    | Stop the container, keep the data                |
| `make destroy` | Stop the container and delete the data volume    |
| `make test`    | Run pytest                                       |
| `make lint`    | Run ruff checks                                  |
| `make format`  | Auto-fix and format code with ruff               |

## Technical decisions

- **uv** for fast, reproducible environments (`uv.lock` is committed).
- **Docker Compose with a healthcheck**, so `make up` only returns when the DB is ready.
- **Named volume** (`pgdata`) separates data from the container lifecycle.
- **Postgres bound to 127.0.0.1**, so it is not exposed to the network.
- **Secrets in `.env`** (git-ignored); `.env.example` documents the variables.
- **`COPY`** for bulk loads: much faster than row-by-row inserts.
- **ruff + pre-commit** keep the code consistent on every commit.

## Tests and CI

`make test` runs pytest against the local Postgres (integration tests).
GitHub Actions CI is planned.

## Cost

Everything runs locally: $0. Use `make destroy` to remove the container and its data.
