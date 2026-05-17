# Context Engineering for Claude Architects

## Context types

| Context | Where it belongs |
|---|---|
| Stable enterprise standards | `CLAUDE.md`, files, prompt cache |
| Repeatable procedure | Skill |
| Specialist point of view | Subagent |
| Current/live enterprise data | MCP |
| One-time task input | Prompt or @file |
| Output format | Output style/template |

## Progressive disclosure

Do not load everything at once.

Bad:
```text
Paste all standards, all policies, all examples, all diagrams.
```

Good:
```text
Use CLAUDE.md for baseline.
Invoke one Skill.
Let subagents read relevant files.
Use MCP to fetch only the standards needed.
```

## Token economy

- Keep `CLAUDE.md` short enough to be always useful.
- Put long checklists inside Skills.
- Put huge stable documents behind Files API or prompt cache.
- Put current enterprise data behind MCP.
- Compact/summarize when context grows.
