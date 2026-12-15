.PHONY: help
help:
	@echo "Make targets for atlantis-custom repo management"
	@echo "make init - Set up repo management tooling environment"
	@echo "make update - Update pinned dependencies and run make init"
	@echo "make update-deps - Update pinned dependencies"
	@echo "make update-dockerfile - Update image versions in the Dockerfile"

.PHONY: init
init:
	uv sync --frozen --all-groups
	uv run pre-commit install

.PHONY: update
update: update-tools update-deps update-dockerfile init

.PHONY: update-tools
update-tools:
	mise upgrade --local

.PHONY: update-deps
update-deps:
	uv lock --upgrade
	uv run --only-group=repo pre-commit autoupdate

.PHONY: update-dockerfile
update-dockerfile:
	mise exec -- python scripts/update-dockerfile.py
