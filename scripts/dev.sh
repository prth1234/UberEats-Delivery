#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND_DIR="$ROOT_DIR/backend"
VENV_UVICORN="$BACKEND_DIR/.venv/bin/uvicorn"
RUN_DIR="$ROOT_DIR/.run"

BACKEND_PORT="${BACKEND_PORT:-8000}"
FRONTEND_PORT="${FRONTEND_PORT:-5173}"
STORYBOOK_PORT="${STORYBOOK_PORT:-6006}"

MODE="fg"
WITH_STORYBOOK=0

for arg in "$@"; do
  case "$arg" in
    --bg|bg) MODE="bg" ;;
    --with-storybook) WITH_STORYBOOK=1 ;;
    --help|-h)
      echo "Usage: scripts/dev.sh [--bg] [--with-storybook]"
      exit 0
      ;;
  esac
done

mkdir -p "$RUN_DIR"

GREEN="\033[0;32m"
BLUE="\033[0;34m"
YELLOW="\033[1;33m"
RED="\033[0;31m"
NC="\033[0m"

log()  { echo -e "${BLUE}[dev]${NC} $*"; }
ok()   { echo -e "${GREEN}[ok]${NC} $*"; }
warn() { echo -e "${YELLOW}[warn]${NC} $*"; }
err()  { echo -e "${RED}[error]${NC} $*" >&2; }

# Ensure setup has been run
if [ ! -x "$VENV_UVICORN" ] || [ ! -d "$ROOT_DIR/node_modules" ]; then
  warn "Dependencies not fully set up yet. Running setup first..."
  "$ROOT_DIR/scripts/setup.sh"
fi

# Free a port safely if occupied
free_port() {
  local port="$1"
  local label="$2"
  local pids=""
  if command -v lsof >/dev/null 2>&1; then
    pids="$(lsof -tiTCP:"$port" -sTCP:LISTEN 2>/dev/null || true)"
  fi
  if [ -n "$pids" ]; then
    warn "Port $port ($label) is busy (PID: $(echo "$pids" | tr '\n' ' ')). Stopping existing process..."
    for pid in $pids; do
      kill "$pid" 2>/dev/null || true
    done
    sleep 1
    for pid in $pids; do
      if kill -0 "$pid" 2>/dev/null; then
        kill -9 "$pid" 2>/dev/null || true
      fi
    done
    ok "Port $port cleared"
  fi
}

wait_for_url() {
  local url="$1"
  local name="$2"
  local retries="${3:-30}"
  local i=1
  while [ "$i" -le "$retries" ]; do
    if curl -fsS "$url" >/dev/null 2>&1; then
      ok "$name is live at $url"
      return 0
    fi
    sleep 0.5
    i=$((i + 1))
  done
  warn "$name did not respond yet at $url (check logs in .run/)"
  return 0
}

# Stop anything left running from a previous run
"$ROOT_DIR/scripts/stop.sh" --quiet || true

free_port "$BACKEND_PORT" "FastAPI backend"
free_port "$FRONTEND_PORT" "Vite frontend"
if [ "$WITH_STORYBOOK" -eq 1 ]; then
  free_port "$STORYBOOK_PORT" "Storybook"
fi

BACKEND_LOG="$RUN_DIR/backend.log"
FRONTEND_LOG="$RUN_DIR/frontend.log"
STORYBOOK_LOG="$RUN_DIR/storybook.log"

cleanup_fg() {
  echo ""
  log "Shutting down dev servers..."
  "$ROOT_DIR/scripts/stop.sh" --quiet || true
  ok "All dev servers stopped."
  exit 0
}

# Start FastAPI backend
log "Starting FastAPI backend on port $BACKEND_PORT..."
(
  cd "$BACKEND_DIR"
  exec "$VENV_UVICORN" app.main:app --reload --host 127.0.0.1 --port "$BACKEND_PORT"
) >"$BACKEND_LOG" 2>&1 &
BACKEND_PID=$!
echo "$BACKEND_PID" >"$RUN_DIR/backend.pid"

# Start Vite frontend
log "Starting Vite frontend on port $FRONTEND_PORT..."
(
  cd "$ROOT_DIR"
  exec npx vite --host 127.0.0.1 --port "$FRONTEND_PORT" --strictPort
) >"$FRONTEND_LOG" 2>&1 &
FRONTEND_PID=$!
echo "$FRONTEND_PID" >"$RUN_DIR/frontend.pid"

# Optionally start Storybook
if [ "$WITH_STORYBOOK" -eq 1 ]; then
  log "Starting Storybook on port $STORYBOOK_PORT..."
  (
    cd "$ROOT_DIR"
    exec npx storybook dev -p "$STORYBOOK_PORT" --no-open --ci
  ) >"$STORYBOOK_LOG" 2>&1 &
  STORYBOOK_PID=$!
  echo "$STORYBOOK_PID" >"$RUN_DIR/storybook.pid"
fi

# Wait for services to become ready
wait_for_url "http://127.0.0.1:$BACKEND_PORT/api/health" "FastAPI backend" 30
wait_for_url "http://127.0.0.1:$FRONTEND_PORT" "Vite frontend" 30
if [ "$WITH_STORYBOOK" -eq 1 ]; then
  wait_for_url "http://127.0.0.1:$STORYBOOK_PORT" "Storybook" 40
fi

echo ""
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "  ${GREEN}Uber Eats Dev Environment Running${NC} ($MODE mode)"
echo -e "  Frontend:   ${BLUE}http://localhost:$FRONTEND_PORT${NC}"
echo -e "  Backend:    ${BLUE}http://localhost:$BACKEND_PORT/api/health${NC}"
echo -e "  API Docs:   ${BLUE}http://localhost:$BACKEND_PORT/docs${NC}"
if [ "$WITH_STORYBOOK" -eq 1 ]; then
  echo -e "  Storybook:  ${BLUE}http://localhost:$STORYBOOK_PORT${NC}"
fi
echo -e "  Logs:       .run/backend.log, .run/frontend.log"
echo -e "${GREEN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""

if [ "$MODE" = "bg" ]; then
  echo -e "Running in background. Use ${YELLOW}make status${NC}, ${YELLOW}make logs${NC}, or ${YELLOW}make stop${NC}."
  exit 0
fi

trap cleanup_fg INT TERM
log "Streaming logs (press Ctrl+C to stop all services)..."
TAIL_FILES=("$BACKEND_LOG" "$FRONTEND_LOG")
if [ "$WITH_STORYBOOK" -eq 1 ]; then
  TAIL_FILES+=("$STORYBOOK_LOG")
fi
tail -n 10 -f "${TAIL_FILES[@]}" 2>/dev/null || wait
