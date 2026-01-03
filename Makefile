.PHONY: test
test:
	uv run pytest

.PHONY: install
install:
	uv tool install --force --reinstall .
