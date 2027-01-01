#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ ! -x .venv/bin/python ]]; then
  [[ ! -e .venv ]] || { echo "Existing .venv lacks Linux/macOS Python. Move it manually." >&2; exit 2; }
  python3.12 -m venv .venv
fi
.venv/bin/python -c 'import sys; assert sys.version_info[:2]==(3,12), sys.version'
.venv/bin/python -m pip install -r requirements-core.txt
.venv/bin/python scripts/check_environment.py --test
