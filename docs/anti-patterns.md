# Claude Architecture Anti-Patterns

| Anti-pattern | Better pattern |
|---|---|
| Giant prompt | CLAUDE.md + Skills + files |
| Agent with unlimited Bash | permissions + hooks |
| Copy/paste standards every time | MCP or cached files |
| Let Claude decide everything alone | subagent review + human approval |
| No evidence | output templates with validation |
| No source files | @file references |
| No boundaries | plane separation |
| No cost model | FinOps review |
| No operations model | runbook and support model |
