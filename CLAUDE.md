# hello_data

Global rules: `../CLAUDE.md`. This file adds project rules.

## Goal
- Test project. Proves the template, the agent loop and the secrets block work.

## Commands
- Install / sync: `uv sync`
- Tests: `uv run pytest`
- Lint + format: `uv run ruff check --fix && uv run ruff format`
- All checks: `uv run pre-commit run --all-files`

## Layout
- `src/hello_data/`: the code. `config.py` loads `.env`.
- `tests/`: pytest tests. One test file per module.
- `notebooks/`: exploration only. Move real logic into `src/`.
- `sql/`: SQL files, numbered (`001_create_tables.sql`).
- `data/raw/`: original data, never edited. `data/processed/`: outputs. Both git-ignored.

## Conventions
- Read secrets via `config.py`, never `os.environ` scattered around.
- New dependency: `uv add <pkg>`, never `pip install`.

## Lessons learned
- 2026-12-08: .venv was first built with pip (no uv yet). After uv is installed: `rm -rf .venv && uv sync && .venv/bin/pre-commit install -f` (the hook remembers the old Python path).
