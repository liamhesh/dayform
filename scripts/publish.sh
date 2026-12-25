#!/usr/bin/env bash
# Publish a new Dayform build: scripts/publish.sh path/to/build.html "label"
set -euo pipefail
src="$1"; label="${2:-$(basename "$src")}"
cd "$(dirname "$0")/.."
cp "$src" index.html
python3 scripts/add-icons.py
git add index.html
git commit -m "Publish build: $label"
git push origin main
