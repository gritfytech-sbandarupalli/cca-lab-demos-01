# Claude Concept Hierarchy for Enterprise Architecture

## 1. Full hierarchy

```text
Claude Platform / Claude Code
├── Model capability
│   ├── reasoning / extended thinking
│   ├── context window
│   ├── multimodal/PDF/files
│   └── tool use
├── Project context
│   ├── CLAUDE.md
│   ├── files attached with @ references
│   ├── repo structure
│   └── output styles
├── Repeatable workflow layer
│   ├── Skills
│   ├── slash commands
│   └── legacy custom commands
├── Delegation layer
│   ├── subagents
│   ├── parallel sessions
│   └── Agent SDK orchestrated agents
├── External integration layer
│   ├── MCP servers
│   ├── API tools
│   ├── Files API
│   └── enterprise systems
├── Safety and control layer
│   ├── permissions
│   ├── hooks
│   ├── allow/ask/deny
│   ├── managed settings
│   └── audit logs
└── Scale/cost layer
    ├── prompt caching
    ├── context compaction
    ├── batch processing
    ├── structured output
    └── monitoring/telemetry
```

## 2. How to decide

| Need | Use | Why |
|---|---|---|
| Always remind Claude of repo standards | `CLAUDE.md` | Loaded as project memory |
| Repeat a workflow many times | Skill | On-demand, lower context bloat |
| Need a specialist viewpoint | Subagent | Isolated context and dedicated role |
| Need live enterprise data | MCP | Connects to tools/data sources |
| Need Claude to call your app/API | Tool / MCP tool | Structured action |
| Need safety gate before action | Hook | Enforces behavior automatically |
| Need deterministic output | Output style + templates | Repeatable artifacts |
| Need CI/CD automation | Agent SDK | Programmatic orchestration |
| Need repeated large standards context | Prompt caching | Cost and latency optimization |
| Need upload once and reuse | Files API | Avoid repeated file uploads |

## 3. Enterprise mental model

### Bad pattern

```text
"Claude, review my architecture."
```

### Better pattern

```text
CLAUDE.md contains enterprise standards.
Skill contains the review process.
Subagents review separate domains.
MCP provides current standards/control matrix.
Hooks prevent unsafe changes.
Output style formats the result as an ADR.
```
