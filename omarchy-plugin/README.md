# SmileCheck Omarchy launcher integration

This folder documents a standard per-user XDG desktop launcher for the local SmileCheck FastAPI app.

## Prerequisites
- Linux/Omarchy desktop with xdg-open
- Python dependencies installed in the project .venv

## Install
From the repository root run:
`bash omarchy-plugin/install_plugin.sh`

Launch SmileCheck from the application menu.

## Uninstall
`bash omarchy-plugin/install_plugin.sh --uninstall`

Compatibility note: this is a standard desktop launcher integration, not a verified native Tryomarchy plugin-manager package. Confirm any additional course-specific manifest requirements with the instructor.
