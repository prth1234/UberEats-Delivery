#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
VENV_DIR="$BACKEND_DIR/.venv"

GREEN="\033[0;32m"
BLUE="\033[0;34m"
YELLOW="\033[1;33m"
RED="\033[0;31m"
NC="\033[0m"

log()  { echo -e "${BLUE}[setup]${NC} $*"; }
ok()   { echo -e "${GREEN}[ok]${NC} $*"; }
warn() { echo -e "${YELLOW}[warn]${NC} $*"; }
err()  { echo -e "${RED}[error]${NC} $*" >&2; }

require_cmd() {
  if ! command -v "$1" >/dev/null 2>&1; then
    err "Required tool '$1' is not installed. Please install it and re-run 'make setup'."
    exit 1
  fi
}

log "Checking prerequisites..."
require_cmd node
require_cmd npm
require_cmd python3

ok "node $(node -v), npm $(npm -v), $(python3 --version)"

# 1. Frontend dependencies
cd "$ROOT_DIR"
if [ ! -d "node_modules" ]; then
  log "Installing frontend dependencies (npm install)..."
  npm install --no-audit --no-fund
else
  log "Frontend node_modules already present (skipping install; run 'rm -rf node_modules && make setup' to refresh)."
fi
ok "Frontend dependencies ready"

# 2. Backend virtual environment & dependencies
if [ ! -d "$VENV_DIR" ]; then
  log "Creating Python virtual environment at backend/.venv..."
  python3 -m venv "$VENV_DIR"
fi

log "Installing/verifying backend Python dependencies..."
"$VENV_DIR/bin/pip" install --upgrade pip -q
"$VENV_DIR/bin/pip" install -r "$BACKEND_DIR/requirements.txt" -q
ok "Backend dependencies ready"

# 3. Environment file
if [ ! -f "$BACKEND_DIR/.env" ] && [ -f "$BACKEND_DIR/.env.example" ]; then
  log "Creating backend/.env from backend/.env.example..."
  cp "$BACKEND_DIR/.env.example" "$BACKEND_DIR/.env"
  ok "Created backend/.env"
fi

# 4. Initialize & seed database
log "Initializing database schema and seed data..."
cd "$BACKEND_DIR"
"$VENV_DIR/bin/python" -c "
from app.database import Base, SessionLocal, engine
from app.seed import seed_database
Base.metadata.create_all(bind=engine)
db = SessionLocal()
try:
    seed_database(db)
finally:
    db.close()
"
ok "Database initialized and seeded"

# 5. Runtime folder for logs/PIDs
mkdir -p "$ROOT_DIR/.run"

echo ""
ok "Everything is set up!"
echo -e "  Run ${GREEN}make dev${NC}         to start backend + frontend (foreground)"
echo -e "  Run ${GREEN}make dev bg${NC}      to start in the background"
echo -e "  Run ${GREEN}make storybook${NC}   to launch Storybook UI library"
echo ""
