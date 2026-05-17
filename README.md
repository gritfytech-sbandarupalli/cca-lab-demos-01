# Claude Enterprise Architect Lab Pack

This repo is a plug-and-play lab environment for learning Claude architecture by implementing enterprise scenarios.

It is designed for cloud/platform architects, DevSecOps engineers, and Azure solution architects who want to understand **how to combine CLAUDE.md, Skills, subagents, MCP, hooks, permissions, files, caching, and SDK patterns** into real delivery workflows.

The examples are Azure-enterprise focused: secure RAG, Azure AI Search, APIM, Databricks, ADLS, Private Endpoints, Terraform modules, DevSecOps pipelines, DNS/firewall dependency mapping, change packs, and FinOps.

---

## What you will learn

| Concept | What you will feel by implementing | Enterprise scenario |
|---|---|---|
| `CLAUDE.md` | Persistent project memory and standards | Force Claude to follow architecture principles, tagging, private networking, and documentation standards |
| Skills | Repeatable workflows loaded only when needed | Architecture review, APIM review, Terraform module design, runbook creation |
| Subagents | Specialist reviewers with isolated context | Security, network, Terraform, FinOps, and data-platform experts review the same design independently |
| Tools | Built-in Claude Code capabilities like read/edit/search/bash | Claude inspects repo files, proposes diffs, runs safe validation scripts |
| MCP | External enterprise context and tools | Claude queries a local standards/control matrix instead of you pasting standards manually |
| Hooks | Guardrails around agent behavior | Block unsafe shell commands, run policy checks after edits, capture session logs |
| Permissions | Least privilege for Claude Code | Allow lint/tests/read-only inspection; ask or deny risky commands |
| Files/API | Reuse uploaded/reference files in API workflows | Use architecture standards and PDFs in repeatable agent workflows |
| Prompt caching | Lower latency/cost for repeated large context | Cache enterprise standards, control matrix, and policy baseline |
| Output styles | Consistent writing format | Executive brief, architecture decision record, Confluence-ready output |
| Agent SDK | Programmatic orchestration | Run structured multi-agent review as part of CI/CD or design governance |

---

## Directory map

```text
.
├── CLAUDE.md
├── README.md
├── START_HERE.md
├── ENTERPRISE_LABS.md
├── CONCEPT_HIERARCHY.md
├── DECISION_MATRIX.md
├── USE_CASE_CATALOG.md
├── .claude/
│   ├── settings.json
│   ├── settings.local.example.json
│   ├── agents/
│   ├── skills/
│   ├── hooks/
│   ├── output-styles/
│   └── commands/legacy/
├── .mcp.json
├── mcp/
│   └── enterprise-standards-server/
├── api-examples/
├── scenarios/
├── templates/
├── scripts/
└── docs/
```

---

## Quick start

### 1. Open this folder in Claude Code

```bash
cd claude-enterprise-architect-lab
claude
```

### 2. Trust the project and review permissions

Inside Claude Code:

```text
/permissions
```

Confirm that:
- Read/search tools are allowed.
- Safe validation commands are allowed.
- Destructive commands are denied or require approval.
- `.env`, secrets, and private key files are denied.

### 3. Start with a read-only architecture review

```text
Read README.md, CONCEPT_HIERARCHY.md, DECISION_MATRIX.md, and ENTERPRISE_LABS.md.
Then give me a 15-minute learning plan for this repo.
Do not edit files yet.
```

### 4. Run the first enterprise scenario

```text
Use the secure-rag-architecture skill to review scenarios/01-secure-rag/architecture-brief.md.
Use subagents for security, network, Terraform, data platform, and FinOps review.
Return a Confluence-ready architecture decision record.
```

### 5. Run the local validation demo

```bash
python3 scripts/validate_lab.py
python3 .claude/hooks/guard_bash.py <<'JSON'
{"tool_name":"Bash","tool_input":{"command":"terraform destroy -auto-approve"}}
JSON
```

Expected: the guard hook returns a blocked result for destructive commands.

### 6. Start the local MCP standards server

```bash
cd mcp/enterprise-standards-server
npm install
npm run build
npm start
```

Then in Claude Code, approve the project MCP server when prompted or run:

```text
/mcp
```

Ask:

```text
Use MCP to fetch the Azure Private Endpoint baseline and compare it against scenarios/05-private-endpoint-vendor-intake/intake.md.
```

---

## Recommended learning path

| Day | Focus | Lab |
|---|---|---|
| 1 | Context engineering | Lab 1: CLAUDE.md + files |
| 2 | Repeatable workflows | Lab 2: Skills |
| 3 | Specialist delegation | Lab 3: Subagents |
| 4 | Tool access and guardrails | Lab 4: Permissions + hooks |
| 5 | Enterprise integrations | Lab 5: MCP standards server |
| 6 | Cost and scale | Lab 6: prompt caching + Files API |
| 7 | Governance automation | Lab 7: Agent SDK multi-agent review |

## Golden rule

A great Claude architect does **not** make one huge prompt.

A great Claude architect designs a system:

```text
Persistent standards in CLAUDE.md
+ on-demand Skills
+ specialist subagents
+ MCP-backed enterprise context
+ safe permissions
+ hooks and validation
+ cached stable context
+ structured outputs
= repeatable architecture delivery workflow
```
