#!/bin/sh
# Auto-Editor trial setup — nnethermind — 8 Dec 2026
# Installs auto-editor into a local venv. All commands non-interactive.
set -e
cd "$(dirname "$0")"
python3 -m venv venv
./venv/bin/pip install auto-editor
./venv/bin/auto-editor --version
