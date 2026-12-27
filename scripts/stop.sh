#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUN_DIR="$ROOT_DIR/.run"
QUIET=0

for arg in "$@"; do
  [ "$arg" = "--quiet" ] && QUIET=1
done

BACKEND_PORT="${BACKEND_PORT:-8000}"
FRONTEND_PORT="${FRONTEND_PORT:-5173}"
STORYBOOK_PORT="${STORYBOOK_PORT:-6006}"

say() { [ "$QUIET" -eq 0 ] && echo -e "$*" || true; }

kill_pid_file() {
  local name="$1"
  local file="$RUN_DIR/$name.pid"
  if [ -f "$file" ]; then
    local pid
    pid="$(cat "$file" 2>/dev/null || true)"
    if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
      kill "$pid" 2>/dev/null || true
      sleep 0.4
      if kill -0 "$pid" 2>/dev/null; then
        kill -9 "$pid" 2>/dev/null || true
      fi
      say "Stopped $name (PID $pid)"
    fi
    rm -f "$file"
  fi
}

kill_pid_file "backend"
kill_pid_file "frontend"
kill_pid_file "storybook"

# Also clear any stray listeners on our managed ports
if command -v lsof >/dev/null 2>&1; then
  for port in "$BACKEND_PORT" "$FRONTEND_PORT" "$STORYBOOK_PORT"; do
    pids="$(lsof -tiTCP:"$port" -sTCP:LISTEN 2>/dev/null || true)"
    if [ -n "$pids" ]; then
      for pid in $pids; do
        kill "$pid" 2>/dev/null || true
      done
      say "Cleared port $port"
    fi
  done
fi

say "All Uber Eats dev services stopped."
