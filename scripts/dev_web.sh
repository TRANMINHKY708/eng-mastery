#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="$ROOT_DIR/.local_tools/node/bin:$PATH"

MODE="online"
if [[ "${1:-}" == "--offline" ]]; then
  MODE="offline"
fi

cd "$ROOT_DIR/frontend"

if [[ "$MODE" == "offline" ]]; then
  echo "Starting English Mastery Web (Standalone Offline Mode — no backend required)..."
  echo "Open: http://localhost:5173"
  exec pnpm exec vite --mode offline --host 0.0.0.0 --port 5173
else
  echo "Starting English Mastery Web (Connected to Django Backend at http://127.0.0.1:8000)..."
  echo "Tip: Pass --offline to run standalone without a backend server."
  echo "Open: http://localhost:5173"
  exec pnpm dev --host 0.0.0.0 --port 5173
fi
