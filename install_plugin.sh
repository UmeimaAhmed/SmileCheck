#!/usr/bin/env bash
# Install with: bash install_plugin.sh
# Remove with:  bash install_plugin.sh --uninstall
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
DESKTOP_FILE="$HOME/.local/share/applications/smilecheck.desktop"
if [[ "${1:-}" == "--uninstall" ]]; then
  rm -f "$DESKTOP_FILE"
  echo "Removed SmileCheck launcher."
  exit 0
fi
if [[ ! -x "$PROJECT_DIR/.venv/bin/python" ]]; then
  echo "Create .venv and install requirements first. See README.md."
  exit 1
fi
mkdir -p "$HOME/.local/share/applications"
cat > "$DESKTOP_FILE" <<EOF
[Desktop Entry]
Name=SmileCheck Oral Health
Comment=Educational oral health assessment and statistics
Exec=$PROJECT_DIR/run-smilecheck.sh
Icon=applications-science
Terminal=false
Type=Application
Categories=Education;Science;Health;
EOF
chmod +x "$PROJECT_DIR/run-smilecheck.sh"
echo "SmileCheck launcher installed."
