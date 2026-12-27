#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUN_DIR="$ROOT_DIR/.run"

BACKEND_PORT="${BACKEND_PORT:-8000}"
FRONTEND_PORT="${FRONTEND_PORT:-5173}"
STORYBOOK_PORT="${STORYBOOK_PORT:-6006}"

GREEN="\033[0;32m"
RED="\033[0;31m"
NC="\033[0m"

check_service() {
  local label="$1"
  local port="$2"
  local pidfile="$RUN_DIR/$3.pid"
  local pid="-"
  local state="${RED}stopped${NC}"

  if [ -f "$pidfile" ]; then
    local p
    p="$(cat "$pidfile" 2>/dev/null || true)"
    if [ -n "$p" ] && kill -0 "$p" 2>/dev/null; then
      pid="$p"
      state="${GREEN}running${NC}"
    fi
  fi

  if [ "$pid" = "-" ] && command -v lsof >/dev/null 2>&1; then
    local lp
    lp="$(lsof -tiTCP:"$port" -sTCP:LISTEN 2>/dev/null | head -n 1 || true)"
    if [ -n "$lp" ]; then
      pid="$lp"
      state="${GREEN}running (port)${NC}"
    fi
  fi

  printf "  %-14s %-22b port=%-6s pid=%s\n" "$label" "$state" "$port" "$pid"
}

echo "Uber Eats Dev Status:"
check_service "backend" "$BACKEND_PORT" "backend"
check_service "frontend" "$FRONTEND_PORT" "frontend"
check_service "storybook" "$STORYBOOK_PORT" "storybook"
