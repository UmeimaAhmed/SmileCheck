#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$PROJECT_DIR"
PYTHON="$PROJECT_DIR/.venv/bin/python"
if [[ ! -x "$PYTHON" ]]; then echo "Follow README.md to set up Python first."; exit 1; fi
if ! curl -fsS http://127.0.0.1:8000/api/health >/dev/null 2>&1; then
  nohup "$PYTHON" -m uvicorn main:app --host 127.0.0.1 --port 8000 > /tmp/smilecheck-server.log 2>&1 &
fi
for i in {1..20}; do
  if curl -fsS http://127.0.0.1:8000/api/health >/dev/null 2>&1; then break; fi
  sleep 0.5
done
if command -v chromium >/dev/null 2>&1; then chromium --app=http://127.0.0.1:8000 >/dev/null 2>&1 &
elif command -v xdg-open >/dev/null 2>&1; then xdg-open http://127.0.0.1:8000 >/dev/null 2>&1 &
else echo "Open http://127.0.0.1:8000 in your browser."; fi
