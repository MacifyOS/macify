.PHONY: help venv lint format test check lint-extension smoke deb clean

VENV ?= .venv
PY := $(VENV)/bin/python

help:  ## Show this help
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  %-15s %s\n", $$1, $$2}'

venv:  ## Development environment (reuses Ubuntu's python3-gi and python3-pil)
	python3 -m venv --system-site-packages $(VENV)
	$(PY) -m pip install -q --upgrade pip
	$(PY) -m pip install -q -e '.[dev]'

lint:  ## Lint and check formatting
	$(PY) -m ruff check .
	$(PY) -m ruff format --check .

format:  ## Format the code
	$(PY) -m ruff check --fix .
	$(PY) -m ruff format .

test:  ## Run the tests (nothing touches your real settings)
	$(PY) -m pytest

check: lint test  ## What CI runs for Python

lint-extension:  ## ESLint on the GNOME Shell extension (needs Node.js)
	npm run lint

smoke:  ## Load the extension in a headless GNOME Shell
	tests/shell/run.sh

deb:  ## Build dist/macify_<version>_all.deb
	packaging/debian/build.sh

clean:  ## Remove build and cache files
	rm -rf build dist .pytest_cache .ruff_cache .coverage htmlcov src/*.egg-info
