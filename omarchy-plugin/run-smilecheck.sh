#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"
if [[ ! -x "$PROJECT_DIR/.venv/bin/python" ]]; then
 echo "SmileCheck .venv not found. Create it and install requirements first."
 exit 1
fi
"$PROJECT_DIR/.venv/bin/python" -m uvicorn main:app --host 127.0.0.1 --port 8000 &
SERVER_PID=$!
trap 'kill "$SERVER_PID" 2>/dev/null || true' EXIT INT TERM
sleep 2
command -v xdg-open >/dev/null 2>&1 && xdg-open http://127.0.0.1:8000 || true
wait "$SERVER_PID"
