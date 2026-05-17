# Decision Matrix: When to Use What

| Situation | Pick | Do not pick | Setup file |
|---|---|---|---|
| You have stable project rules | `CLAUDE.md` | Skills for everything | `CLAUDE.md` |
| You need a checklist/workflow | Skill | CLAUDE.md | `.claude/skills/<name>/SKILL.md` |
| You need a domain expert | Subagent | One giant prompt | `.claude/agents/<name>.md` |
| You need to call Jira, GitHub, Azure, standards DB | MCP | Copy/paste data | `.mcp.json` |
| You need to stop risky commands | Permissions + hooks | Verbal reminders | `.claude/settings.json` |
| You need consistent executive writing | Output style | Repeating tone instructions | `.claude/output-styles/*.md` |
| You need scheduled/CI reviews | Agent SDK | Manual chat | `api-examples/agent-sdk` |
| You need repeated large context | Prompt caching | Re-upload/re-paste | `api-examples/prompt-caching` |
| You need reusable reference files | Files API | Paste large files | `api-examples/files-api` |
| You need distributed reusable package | Plugin | Manual repo copy | `plugins/` skeleton |

## Avoid these anti-patterns

| Anti-pattern | Why it fails | Better approach |
|---|---|---|
| 50-page prompt in every session | Token waste, inconsistent | Store stable rules in `CLAUDE.md`; use Skills |
| One general-purpose mega-agent | Context pollution | Use subagents |
| Paste current enterprise data manually | Stale context | Use MCP |
| Let Claude run arbitrary Bash | Operational risk | Allow/ask/deny + hooks |
| Ask for architecture without source files | Hallucination risk | Attach files, use @ references, MCP standards |
| Skip output templates | Hard to use in governance boards | Use output styles and templates |
| No cache strategy | Cost/latency waste | Cache stable standards and examples |
| No validation loop | Beautiful but untested output | Hooks + scripts + CI |
