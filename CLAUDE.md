# hello_data

Global rules: `../CLAUDE.md`. This file adds project rules.

## Goal
- (One or two lines: what this project does and for whom.)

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
- (One line each, with the date.)
