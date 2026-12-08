set -eu
uv run --locked pytest
uv run --locked ruff check packages services scripts tests
uv run --locked ruff format --check packages services scripts tests
uv run --locked mypy -p inti_core -p inti_cli
npm run build --prefix apps/explorer
uv run --locked mkdocs build --strict
