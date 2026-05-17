# Enterprise Labs: Learn by Implementing

## Lab 1 — Project Memory with CLAUDE.md

### Goal
Feel how baseline instructions change Claude's output.

### Steps
1. Open `CLAUDE.md`.
2. Ask Claude:

```text
Summarize the architecture standards you will follow in this workspace.
```

3. Ask:

```text
Review scenarios/01-secure-rag/architecture-brief.md without using any skill.
```

4. Compare the answer with Lab 2.

### Lesson
`CLAUDE.md` is for stable baseline behavior, not full procedures.

---

## Lab 2 — Skills as reusable architecture workflows

### Goal
Use a Skill as a reusable review checklist.

### Steps

```text
Use the secure-rag-architecture skill to review scenarios/01-secure-rag/architecture-brief.md.
Return flow, RBAC, DNS/firewall, risks, and implementation backlog.
```

### Lesson
Skills are for procedures that you want to invoke repeatedly.

---

## Lab 3 — Subagents as specialist reviewers

### Goal
Feel the value of isolated expert review.

### Steps

```text
Review scenarios/01-secure-rag/architecture-brief.md.
Delegate to these subagents:
- azure-platform-architect
- security-threat-modeler
- network-dns-firewall-specialist
- data-platform-architect
- finops-cost-analyst

Synthesize their findings into one architecture decision.
```

### Lesson
Subagents reduce context pollution and improve coverage.

---

## Lab 4 — Permissions and hooks

### Goal
Understand safe agent execution.

### Steps

Run:

```bash
python3 .claude/hooks/guard_bash.py <<'JSON'
{"tool_name":"Bash","tool_input":{"command":"terraform destroy -auto-approve"}}
JSON
```

Expected: blocked.

Run:

```bash
python3 .claude/hooks/guard_bash.py <<'JSON'
{"tool_name":"Bash","tool_input":{"command":"terraform plan -out=tfplan"}}
JSON
```

Expected: allowed or ask depending on policy.

### Lesson
Do not rely on verbal instruction. Enforce guardrails.

---

## Lab 5 — MCP for enterprise standards

### Goal
Stop copy/pasting standards into chat.

### Steps

```bash
cd mcp/enterprise-standards-server
npm install
npm run build
npm start
```

Then ask Claude:

```text
Use the enterprise-standards MCP server to list available standards.
Then fetch private-endpoint and azure-ai-search standards.
Apply them to scenarios/01-secure-rag/architecture-brief.md.
```

### Lesson
MCP is the enterprise integration layer.

---

## Lab 6 — Prompt caching strategy

### Goal
Understand what to cache.

### Steps

Open:

```text
api-examples/prompt-caching/prompt_caching_example.py
```

Ask Claude:

```text
Explain which parts should be cached and which should remain dynamic.
Then adapt this example for our enterprise architecture standards and project briefs.
```

### Lesson
Cache stable, repeated context. Do not cache user-specific or rapidly changing context unless intended.

---

## Lab 7 — Files API pattern

### Goal
Understand reusable uploaded files.

### Steps

Open:

```text
api-examples/files-api/files_api_reference_example.py
```

Ask Claude:

```text
Explain how I would use this to upload a standards PDF once and reference it in multiple architecture reviews.
```

### Lesson
Files API helps when the same documents are reused across API calls.

---

## Lab 8 — Agent SDK orchestration

### Goal
Move from manual chat to repeatable governance automation.

### Steps

Open:

```text
api-examples/agent-sdk/architecture_review_orchestrator.py
```

Ask Claude:

```text
Turn this conceptual orchestrator into a production design for CI/CD architecture review.
Include logging, identity, outputs, approvals, and failure handling.
```

### Lesson
Agent SDK is for programmable workflows, not casual one-off chat.

---

## Lab 9 — Full Architecture Board Simulation

### Goal
Use all concepts together.

### Prompt

```text
Run an architecture board simulation for scenarios/01-secure-rag/architecture-brief.md.

Use:
- CLAUDE.md baseline standards
- secure-rag-architecture skill
- enterprise-standards MCP server
- security, network, platform, data, and FinOps subagents
- enterprise-architect output style
- templates/architecture-decision-record.md

Return:
1. final ADR
2. implementation backlog
3. risk register
4. validation checklist
5. missing decisions for ARB
```

### Lesson
Claude architecture is compositional. The power is in combining layers cleanly.
