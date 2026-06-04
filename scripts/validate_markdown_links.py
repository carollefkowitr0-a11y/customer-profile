#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
for md in ROOT.glob("**/*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    links = re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", text)
    for link in links:
        if link.startswith(("http://", "https://", "mailto:")):
            continue
        target = (md.parent / link).resolve()
        if not target.exists():
            errors.append(f"{md.relative_to(ROOT)} links to missing file: {link}")
if errors:
    print("Markdown link validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print("Markdown link validation passed.")
