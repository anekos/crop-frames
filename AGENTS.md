# Repository Guidelines

## Project Structure & Module Organization
- `src/crop_frames/` contains the package implementation.
- Entry points and core logic live in `src/crop_frames/__init__.py`, `src/crop_frames/cropper.py`, and `src/crop_frames/pdf_cropper.py`.
- There is no dedicated tests directory yet; add tests under `tests/` to keep them discoverable by pytest.

## Build, Test, and Development Commands
- `uv run crop-frames --help` runs the CLI entry point defined in `pyproject.toml`.
- `make test` or `uv run pytest` executes the test suite.
- `uv run pre-commit run --all-files` runs formatting and lint checks (required after changes).
- `uv run ruff check .` and `uv run mypy src` are the primary lint/type checks (also enforced by pre-commit).

## Coding Style & Naming Conventions
- Python 3.11+ only; use modern type hints (`list[str]`, `str | None`).
- All functions, methods, and module-level variables require type hints.
- Prefer standard library names and avoid `typing` aliases like `List`/`Optional`.
- Follow ruff formatting defaults; keep names descriptive and use `snake_case` for functions and variables.

## Testing Guidelines
- Use `pytest` (already in dev dependencies).
- Test files should follow `tests/test_*.py` naming.
- Aim to cover core cropping behaviors and CLI inputs/outputs; include regression tests when fixing bugs.

## Commit & Pull Request Guidelines
- Commit history uses short, imperative messages (e.g., "Crop PDF files").
- Keep commits focused on a single change.
- PRs should include: a short summary, test results, and example inputs/outputs when changing CLI behavior.

## Configuration Tips
- Dependencies are managed via `pyproject.toml` and `uv.lock`.
- The CLI entry point is `crop-frames`, mapped to `crop_frames:main`.
