#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate_skill.py
python3 scripts/validate_markdown_links.py
git diff --check
git status --short --branch
echo "Release check completed."
