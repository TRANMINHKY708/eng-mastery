#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="$ROOT_DIR/.local_tools/node/bin:$PATH"

cd "$ROOT_DIR/frontend"

echo "[1/4] Running ESLint..."
pnpm lint

echo "[2/4] Running TypeScript typecheck..."
pnpm typecheck

echo "[3/4] Running Vitest suite..."
pnpm test

if [[ "${1:-}" == "--offline" ]]; then
  echo "[4/4] Building Standalone Offline Web/PWA bundle (frontend/dist)..."
  pnpm run build:offline
else
  echo "[4/4] Building Standard Web/PWA bundle (frontend/dist)..."
  pnpm run build
fi

echo "Web build complete! Preview locally with: cd frontend && pnpm preview"
