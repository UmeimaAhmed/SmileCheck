#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
APP_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/applications"
DESKTOP="$APP_DIR/smilecheck.desktop"
if [[ "${1:-}" == "--uninstall" ]]; then rm -f "$DESKTOP"; echo "Removed SmileCheck launcher"; exit 0; fi
mkdir -p "$APP_DIR"
cat > "$DESKTOP" <<EOF
[Desktop Entry]
Type=Application
Name=SmileCheck
Comment=Educational oral health assessment and statistics
Exec=$ROOT/omarchy-plugin/run-smilecheck.sh
Terminal=true
Categories=Education;Science;
EOF
chmod +x "$DESKTOP"
echo "Installed $DESKTOP"
