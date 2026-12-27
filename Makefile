.DEFAULT_GOAL := help
.PHONY: help setup dev dev-bg dev-full dev-full-bg storybook storybook-bg stop restart status logs build build-storybook test clean bg

# Allow "make dev bg" syntax by treating "bg" as a harmless trailing goal
ifneq (,$(filter bg,$(MAKECMDGOALS)))
  BG_FLAG := --bg
else
  BG_FLAG :=
endif

bg:
	@:

help: ## Show available commands
	@echo ""
	@echo "Uber Eats — Makefile Commands"
	@echo "-----------------------------"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "Tip: You can run either 'make dev bg' or 'make dev-bg' for background mode."
	@echo ""

setup: ## First-time setup (install deps, create venv, .env, seed DB)
	@./scripts/setup.sh

dev: ## Start backend + frontend (use 'make dev bg' for background)
	@./scripts/dev.sh $(BG_FLAG)

dev-bg: ## Start backend + frontend in the background
	@./scripts/dev.sh --bg

dev-full: ## Start backend + frontend + Storybook (foreground)
	@./scripts/dev.sh --with-storybook $(BG_FLAG)

dev-full-bg: ## Start backend + frontend + Storybook in the background
	@./scripts/dev.sh --with-storybook --bg

storybook: ## Start Storybook dev server on port 6006
	@npx storybook dev -p 6006

storybook-bg: ## Start Storybook dev server in the background
	@mkdir -p .run && (npx storybook dev -p 6006 --no-open --ci > .run/storybook.log 2>&1 & echo $$! > .run/storybook.pid) && echo "Storybook started at http://localhost:6006"

stop: ## Stop all running dev servers and free ports
	@./scripts/stop.sh

restart: stop dev-bg ## Restart backend + frontend in the background

status: ## Show status, ports, and PIDs of dev services
	@./scripts/status.sh

logs: ## Tail backend & frontend logs from .run/
	@mkdir -p .run && touch .run/backend.log .run/frontend.log && tail -n 40 -f .run/backend.log .run/frontend.log

build: ## Build production frontend bundle
	@npm run build

build-storybook: ## Build static Storybook documentation site
	@npm run build-storybook

test: ## Run backend API end-to-end smoke test
	@cd backend && .venv/bin/python -c "\
from fastapi.testclient import TestClient; \
from app.main import app; \
c = TestClient(app); \
assert c.get('/api/health').status_code == 200; \
assert len(c.get('/api/restaurants').json()) >= 10; \
print('Backend smoke test passed!')"

clean: stop ## Stop services and remove build/runtime artifacts
	@rm -rf dist storybook-static .run
	@echo "Cleaned dist/, storybook-static/, and .run/"
