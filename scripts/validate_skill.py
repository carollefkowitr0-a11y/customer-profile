#!/usr/bin/env python3
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    print("Missing dependency: pyyaml. Install with: python3 -m pip install pyyaml")
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
skill = ROOT / "SKILL.md"
required_sections = [
    "## Overview",
    "## When to Use",
    "## When Not to Use",
    "## Inputs",
    "## Output",
    "## Research Scope",
    "## Evidence and Uncertainty Rules",
    "## 关联企业集群规则",
    "## Core 13 HTML Modules",
    "## Mapping: Research Template to HTML Modules",
    "## Workflow",
    "## Quality Gates",
    "## Common Pitfalls",
    "## Verification Checklist",
]
required_files = [
    "README.md",
    "README.zh-CN.md",
    "references/source-map.md",
    "references/distillation-notes.md",
    "references/safety-and-privacy.md",
]
errors = []

if not skill.exists():
    errors.append("Missing SKILL.md")
else:
    text = skill.read_text(encoding="utf-8")
    if len(text) > 100_000:
        errors.append("SKILL.md exceeds 100,000 characters")
    if not text.startswith("---"):
        errors.append("SKILL.md must start with YAML frontmatter")
    match = re.search(r"\n---\s*\n", text[3:])
    if not match:
        errors.append("SKILL.md frontmatter is not closed with ---")
    else:
        close_start = 3 + match.start()
        close_end = 3 + match.end()
        frontmatter = text[3:close_start]
        body = text[close_end:]
        try:
            data = yaml.safe_load(frontmatter)
        except Exception as e:
            errors.append(f"Invalid YAML frontmatter: {e}")
            data = None
        if not isinstance(data, dict):
            errors.append("Frontmatter must be a YAML mapping")
        else:
            if data.get("name") != "customer-profile":
                errors.append("Frontmatter name must be customer-profile")
            desc = data.get("description")
            if not desc:
                errors.append("Frontmatter missing description")
            elif len(desc) > 1024:
                errors.append("Description exceeds 1024 characters")
            for key in ["version", "author", "license"]:
                if not data.get(key):
                    errors.append(f"Frontmatter missing {key}")
            if data.get("author") != "主人 + Hermes":
                errors.append("Frontmatter author must be 主人 + Hermes")
        if not body.strip():
            errors.append("SKILL.md body is empty")
        for section in required_sections:
            if section not in text:
                errors.append(f"Missing required section: {section}")
        quality_term_groups = [
            ["主人 + Hermes"],
            ["多源交叉验证", "cross-validation", "Cross-validation"],
            ["关联企业集群", "related-entity cluster", "Related-entity cluster"],
            ["置信度", "confidence", "Confidence"],
        ]
        for group in quality_term_groups:
            if not any(term in text for term in group):
                errors.append(f"Missing required quality concept: {' / '.join(group)}")

for file in required_files:
    if not (ROOT / file).exists():
        errors.append(f"Missing required file: {file}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print("Validation passed.")
