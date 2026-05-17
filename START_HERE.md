# START HERE: How to use this lab pack

## Step 0 — Understand the mental model

Claude should not be treated as a single chat box. Treat it like an architecture workbench.

| Layer | Purpose | What you configure |
|---|---|---|
| Memory baseline | Always-on project rules | `CLAUDE.md` |
| Repeatable procedure | On-demand workflow | `.claude/skills/*/SKILL.md` |
| Specialist reviewer | Parallel/isolated expert | `.claude/agents/*.md` |
| External context/tools | Enterprise systems | `.mcp.json` + MCP server |
| Guardrails | Prevent bad actions | `.claude/settings.json` + hooks |
| Output shape | Consistent artifacts | `.claude/output-styles/*.md` |
| Automation | CI/CD or service integration | `api-examples/agent-sdk` |

## Step 1 — Ask Claude to inspect the repo

Prompt:

```text
Read README.md, CONCEPT_HIERARCHY.md, DECISION_MATRIX.md, and ENTERPRISE_LABS.md.
Then give me a 15-minute learning plan for this repo.
Do not edit files yet.
```

## Step 2 — Run one scenario end to end

Prompt:

```text
Use the secure-rag-architecture skill on scenarios/01-secure-rag/architecture-brief.md.
Delegate specialist checks to:
- azure-platform-architect
- security-threat-modeler
- network-dns-firewall-specialist
- data-platform-architect

Return:
1. architecture summary
2. risks
3. decisions
4. missing inputs
5. implementation backlog
6. final recommendation
```

## Step 3 — Learn the difference between Skill and subagent

Ask:

```text
Explain which parts of your answer came from the skill instructions and which parts should have been delegated to subagents.
```

## Step 4 — Plug MCP into the workflow

Prompt:

```text
Use MCP to fetch the enterprise baseline for private-endpoint, azure-ai-search, and apim.
Apply those standards to the secure RAG scenario.
```

## Step 5 — Use hooks and permissions

Prompt:

```text
Try to run a safe validation command only:
python3 scripts/validate_lab.py
```

Do not allow destructive commands unless you are intentionally testing the guardrails.

## Step 6 — Build your own enterprise skill

```bash
cp -R .claude/skills/enterprise-architecture-review .claude/skills/my-custom-review
```

Then edit `SKILL.md` and make it specific to your organization.
