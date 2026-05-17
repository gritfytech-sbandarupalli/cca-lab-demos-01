#!/usr/bin/env python3
"""Validate that key lab files exist."""
from pathlib import Path
import json
import sys

required = [
    "CLAUDE.md",
    ".claude/settings.json",
    ".claude/agents/azure-platform-architect.md",
    ".claude/skills/enterprise-architecture-review/SKILL.md",
    ".mcp.json",
    "mcp/enterprise-standards-server/package.json",
    "scenarios/01-secure-rag/architecture-brief.md",
    "templates/architecture-decision-record.md",
]

missing = [p for p in required if not Path(p).exists()]
if missing:
    print("Missing required files:")
    for p in missing:
        print("-", p)
    sys.exit(1)

for p in [".claude/settings.json", ".mcp.json", "mcp/enterprise-standards-server/package.json"]:
    json.loads(Path(p).read_text())

print("Lab validation passed.")
