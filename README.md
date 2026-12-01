# CalorHost

A self-hosted calorie/macro tracker web app

## Tech stack

| Concern                 | Choice                                                               |
| ----------------------- | -------------------------------------------------------------------- |
| Language and runtime    | Python; FastAPI                                                      |
| UI                      | Server-rendered Jinja2/HTMX; Tailwind CSS, web components, Alpine.js |
| Database                | SQLite                                                               |
| Database access         | SQLAlchemy, with Alembic migrations                                  |
| External food data      | Open Food Facts behind an application service/client                 |
| Packaging/configuration | `pyproject.toml`/`uv`; environment-driven configuration              |
| Testing                 | `pytest`                                                             |

## Documentation

- For planned feature behavior, consult `docs/requirements.md`.
- For planned data model, consult `docs/database_erd.md`.
- For architecture diagram, consult `docs/architecture.md`.

## Development

- The default database is `/var/lib/calorhost/calorhost.db`; set `DATABASE_URL` to override it (for example, `sqlite:////tmp/calorhost.db` during local development).
- Quality checks: `uv run ruff check src`, `uv run ruff format src`, `uv run mypy src` and `uv run pytest`.
- Run `npm run css:build` to generate the production stylesheet.

### Pre-requisites

- Python 3.14+; use `uv sync` to install dependencies.
- Install Node.js and npm, then run `npm install` to set up the Tailwind CSS build tools.
- Apply database migrations with `uv run calorhost-db`

### To run the application

- Run `npm run css:watch` while developing styles.
- Run `uv run calorhost` (`src/calorhost/main.py`, binds to `127.0.0.1:8000`).
