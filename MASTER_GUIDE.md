# Claude Enterprise Architect Lab — Master Guide

This is the single reference document for understanding, navigating, and using every file in this lab pack. It is written for cloud architects, DevSecOps engineers, and platform engineers who want to move beyond casual Claude chat into a structured, enterprise-grade AI-assisted architecture workflow.

---

## Table of Contents

1. [What This Lab Is and Why It Exists](#1-what-this-lab-is-and-why-it-exists)
2. [The Core Mental Model](#2-the-core-mental-model)
3. [Quickstart: Five Minutes to First Result](#3-quickstart-five-minutes-to-first-result)
4. [Project Root Files](#4-project-root-files)
5. [Layer 1 — Project Memory: CLAUDE.md](#5-layer-1--project-memory-claudemd)
6. [Layer 2 — Subagents: `.claude/agents/`](#6-layer-2--subagents-claudeagents)
7. [Layer 3 — Skills: `.claude/skills/`](#7-layer-3--skills-claudeskills)
8. [Layer 4 — Hooks: `.claude/hooks/`](#8-layer-4--hooks-claudehooks)
9. [Layer 5 — Permissions: `.claude/settings.json`](#9-layer-5--permissions-claudesettingsjson)
10. [Layer 6 — Output Styles: `.claude/output-styles/`](#10-layer-6--output-styles-claudeoutput-styles)
11. [Layer 7 — MCP: `.mcp.json` + `mcp/`](#11-layer-7--mcp-mcpjson--mcp)
12. [Layer 8 — API Examples: `api-examples/`](#12-layer-8--api-examples-api-examples)
13. [Scenarios: Nine Enterprise Labs](#13-scenarios-nine-enterprise-labs)
14. [Templates](#14-templates)
15. [Prompts](#15-prompts)
16. [Docs: Reference Reading](#16-docs-reference-reading)
17. [Scripts](#17-scripts)
18. [Plugins](#18-plugins)
19. [Full Learning Path (Day by Day)](#19-full-learning-path-day-by-day)
20. [Decision Guide: What to Use When](#20-decision-guide-what-to-use-when)
21. [Anti-Patterns to Avoid](#21-anti-patterns-to-avoid)
22. [The Golden Composition](#22-the-golden-composition)

---

## 1. What This Lab Is and Why It Exists

This lab pack is a complete, working Claude Code project designed to teach enterprise architects how to use Claude as a professional-grade architecture review and delivery tool — not as a chat assistant.

The scenarios are drawn from real Azure enterprise patterns: secure RAG with AI Foundry, Terraform landing zones, DevSecOps pipelines, APIM/APIOps governance, private endpoint intake, cloud data platforms, incident runbooks, FinOps, and multi-agent SDK automation.

What makes this different from reading the Anthropic docs is that every concept is embedded into a working project you can open, run, and extend. The files configure Claude's behavior directly. When you open this folder in Claude Code, the memory, agents, hooks, permissions, and MCP wiring are all live.

---

## 2. The Core Mental Model

Before touching any file, understand this layered model. Each layer has a distinct job.

```
Layer                 | Purpose                             | Files
─────────────────────────────────────────────────────────────────────────────
Project memory        | Always-on baseline rules            | CLAUDE.md
Repeatable workflows  | On-demand procedures                | .claude/skills/*/SKILL.md
Specialist reviewers  | Isolated domain expert agents       | .claude/agents/*.md
External context      | Enterprise systems and standards    | .mcp.json + mcp/
Guardrails            | Enforce safe agent behavior         | .claude/settings.json + hooks/
Output shape          | Consistent document artifacts       | .claude/output-styles/*.md
Automation            | CI/CD and programmatic integration  | api-examples/
```

The key insight: **Claude's power comes from composing these layers, not from writing one giant prompt.**

A well-designed Claude architecture workflow looks like this:

```
CLAUDE.md (always loaded, sets baseline)
  + Skill (defines the procedure for this task)
  + Subagents (specialist reviews in parallel)
  + MCP (pulls live enterprise standards)
  + Hooks (blocks unsafe commands)
  + Output style (shapes the final document)
  = Repeatable, governed architecture delivery
```

---

## 3. Quickstart: Five Minutes to First Result

### Prerequisites

- Claude Code CLI installed (`claude` command available)
- Node.js 18+ (for the MCP server)
- Python 3.9+ (for hooks and scripts)

### Step 1 — Open the lab

```bash
cd claude-enterprise-architect-lab
claude
```

### Step 2 — Validate the lab setup

Inside your terminal (outside Claude Code):

```bash
python3 scripts/validate_lab.py
```

Expected: `Lab validation passed.`

### Step 3 — Orient Claude to the project

Paste this into Claude Code:

```text
Read README.md, CONCEPT_HIERARCHY.md, DECISION_MATRIX.md, and ENTERPRISE_LABS.md.
Give me a 15-minute learning plan for this repo. Do not edit files yet.
```

### Step 4 — Run your first enterprise scenario

```text
Use the secure-rag-architecture skill to review scenarios/01-secure-rag/architecture-brief.md.
Delegate specialist checks to: azure-platform-architect, security-threat-modeler,
network-dns-firewall-specialist, and data-platform-architect.
Return a Confluence-ready target-state architecture and implementation backlog.
```

### Step 5 — Start the MCP server (optional but recommended)

In a separate terminal:

```bash
make mcp-build
make mcp-start
```

Then inside Claude Code:

```text
/mcp
```

Approve the `enterprise-standards` project server when prompted.

---

## 4. Project Root Files

These files sit at the top level and provide orientation for humans and for Claude.

### [README.md](README.md)

The original project overview. It explains the lab purpose, shows the directory map, provides a quick start sequence, and lists the recommended 7-day learning path. Read this first as a human reader. Claude is also guided to read it at session start.

### [START_HERE.md](START_HERE.md)

A six-step action sequence for someone opening the lab for the first time. It walks through: understanding the mental model, running a first scenario, learning the difference between Skills and subagents, plugging in MCP, testing hooks, and building a custom skill. Use this as your on-ramp on day one.

### [ENTERPRISE_LABS.md](ENTERPRISE_LABS.md)

Nine step-by-step labs with exact prompts to run, what to observe, and what lesson each one teaches. This is the structured curriculum for the lab. Each lab builds on the previous one.

- Lab 1: Project memory with CLAUDE.md
- Lab 2: Skills as reusable workflows
- Lab 3: Subagents as specialist reviewers
- Lab 4: Permissions and hooks as guardrails
- Lab 5: MCP for enterprise standards
- Lab 6: Prompt caching strategy
- Lab 7: Files API for reusable documents
- Lab 8: Agent SDK orchestration
- Lab 9: Full architecture board simulation

### [CONCEPT_HIERARCHY.md](CONCEPT_HIERARCHY.md)

A visual hierarchy of every Claude capability from model features down to cost/scale tools. It also provides a decision table: "When you need X, use Y." This is the reference card for when you are unsure which layer to reach for. Pin this mentally.

### [DECISION_MATRIX.md](DECISION_MATRIX.md)

A two-table reference: the first maps situations to the right Claude feature (with the file to configure it). The second lists eight common anti-patterns with explanations of why they fail and the better approach. When you feel stuck, check here first.

### [USE_CASE_CATALOG.md](USE_CASE_CATALOG.md)

A catalog of all nine enterprise scenarios in the lab, mapping each one to the Claude concepts it practices and the folder it lives in. Use this to jump directly to the scenario most relevant to your current real-world problem.

### [FILE_MANIFEST.md](FILE_MANIFEST.md)

A flat list of every file in the project. Use this for quick navigation or to verify that a file you expect to exist is present.

### [CLAUDE.md](CLAUDE.md)

Covered in detail in Section 5.

### [Makefile](Makefile)

Four make targets for the most common lab operations:

```bash
make validate      # Run scripts/validate_lab.py to check lab integrity
make hook-demo     # Test the guard_bash hook with a destructive command
make mcp-build     # Build the MCP standards server (npm install + build)
make mcp-start     # Start the MCP standards server
```

Use the Makefile for repeatable terminal operations instead of remembering the full commands.

### [.gitignore](.gitignore)

Excludes `node_modules/`, Python caches, compiled output, `.env` files, and `settings.local.json`. The local settings file is deliberately excluded to prevent accidental commit of personal API keys.

### [.mcp.json](.mcp.json)

Covered in Section 11.

---

## 5. Layer 1 — Project Memory: CLAUDE.md

**File:** [CLAUDE.md](CLAUDE.md)

This is the most important file in the project. It is automatically loaded by Claude Code every time you open this folder. Everything in it shapes Claude's behavior throughout the session without you needing to repeat yourself.

### What it contains

- **Primary goals** — produce enterprise-grade architecture decisions, use repo files as source of truth, prefer secure-by-default Azure patterns.
- **Architecture plane separation** — control, data, management, identity, and observability planes must always be treated separately.
- **Response structure** — every recommendation must include why, when to use it, when not to use, implementation steps, risks, and validation tests.
- **Delivery style** — executive summary first, tables for comparison, Confluence-ready Markdown, no unsupported claims.
- **Enterprise Azure assumptions** — Terraform through CI/CD, production approval gates, private DNS centrally governed, policy-as-code, mandatory tags.
- **Mandatory tagging baseline** — seven required tags: Environment, Owner, Application, DeploymentType, BusinessUnit, CostCenter, DataClassification.
- **Architecture review checklist** — ten-step process from service boundary identification to operational runbooks.
- **Safety rules** — list of things Claude must never recommend (public access for restricted data, wildcard RBAC, secrets in code, etc.).
- **Subagent delegation guide** — which specialist to use for which domain.
- **Validation checklist** — nine questions Claude must check before finalizing any recommendation.

### How to use it

You do not invoke CLAUDE.md directly. It is always active. To feel its effect, compare Claude's answers when this file is present versus removed.

To extend it for your organization, add your own enterprise assumptions, tagging standards, compliance requirements, or domain-specific rules. Keep it concise — it is loaded every session, so large CLAUDE.md files add cost without benefit. Long checklists belong in Skills.

---

## 6. Layer 2 — Subagents: `.claude/agents/`

Subagents are specialist Claude instances with focused roles and isolated context. When you delegate a task to a subagent, it runs independently with only its own instructions and the files you pass to it. This prevents context pollution and produces sharper, more focused reviews.

Each agent file defines: a name, a description (used for discovery), allowed tools, and a role-specific review checklist.

### [azure-platform-architect.md](.claude/agents/azure-platform-architect.md)

**Role:** Reviews overall Azure enterprise architecture — landing zones, subscription strategy, service boundaries, resiliency, and implementation sequencing.

**Use when:** You need a holistic Azure design review covering governance, management groups, platform vs. application team boundaries, and deployment sequence.

**Returns:** Architecture strengths, gaps, recommended target state, implementation sequence, and decision log entries.

**Example delegation:**
```text
Delegate to azure-platform-architect:
Review scenarios/01-secure-rag/architecture-brief.md for landing zone alignment
and service boundary design.
```

### [security-threat-modeler.md](.claude/agents/security-threat-modeler.md)

**Role:** Performs STRIDE-style threat modeling, identity/RBAC review, data protection analysis, and security exception evaluation.

**Use when:** You need a security-focused review of identity flows, managed identity usage, RBAC scope, secret handling, encryption, or compliance gaps.

**Returns:** STRIDE threat summary, risk table with likelihood/impact ratings, and mitigations.

**Example delegation:**
```text
Delegate to security-threat-modeler:
Review identity flows and secret handling in scenarios/01-secure-rag/architecture-brief.md.
```

### [network-dns-firewall-specialist.md](.claude/agents/network-dns-firewall-specialist.md)

**Role:** Reviews Azure network flows, private endpoint placement, DNS resolution paths, firewall rules, NSG/UDR requirements, and hybrid connectivity.

**Use when:** You need to verify that traffic paths are private, DNS resolves to private IPs, and firewall/NSG rules are correct and complete.

**Returns:** Flow table, firewall/NSG rule table, DNS dependency table, route/UDR requirements, and validation commands.

**Example delegation:**
```text
Delegate to network-dns-firewall-specialist:
Review the network path from the application subnet to Azure AI Search
using private endpoints. Check DNS and NSG requirements.
```

### [terraform-module-engineer.md](.claude/agents/terraform-module-engineer.md)

**Role:** Reviews Terraform module design for variable validation, lifecycle safety, naming standards, tagging, state migration, and provider version pinning.

**Use when:** You need a Terraform-specific code review that goes beyond generic advice to cover IaC-specific risks like state moves, lifecycle blocks, and import requirements.

**Returns:** Module issues, refactor plan, recommended variables, example usage, and validation commands. Never recommends `terraform destroy` as a remediation step.

**Example delegation:**
```text
Delegate to terraform-module-engineer:
Review scenarios/02-terraform-landing-zone/main.tf and variables.tf.
Identify lifecycle risks and missing secure defaults.
```

### [devsecops-reviewer.md](.claude/agents/devsecops-reviewer.md)

**Role:** Reviews CI/CD pipelines for workload identity federation, environment approvals, code scanning, artifact handling, secrets handling, rollback, and audit trail.

**Use when:** You need to harden an Azure DevOps or GitHub Actions pipeline against security and governance gaps.

**Returns:** Pipeline improvement backlog with acceptance criteria.

**Example delegation:**
```text
Delegate to devsecops-reviewer:
Review scenarios/03-devsecops-pipeline/azure-pipelines.yml for WIF model,
approval gates, and scanning coverage.
```

### [data-platform-architect.md](.claude/agents/data-platform-architect.md)

**Role:** Reviews Azure data platform patterns including ADLS Gen2, ADF, Databricks Unity Catalog, AI Search, RAG data governance, and Power BI integration.

**Use when:** You need a data-layer review covering data zones, ingestion patterns, identity/access for data, Unity Catalog privileges, and RAG indexing implications.

**Returns:** Data architecture decisions, risks, and implementation tasks.

**Example delegation:**
```text
Delegate to data-platform-architect:
Review the data ingestion and indexing flow in scenarios/06-cloud-data-platform/data-platform-brief.md.
```

### [finops-cost-analyst.md](.claude/agents/finops-cost-analyst.md)

**Role:** Reviews cost drivers, tagging compliance, showback/chargeback readiness, SKU sizing, reserved instance opportunities, and Claude prompt caching opportunities.

**Use when:** You need to validate that a design is cost-visible, correctly tagged for chargeback, and not using oversized or idle resources.

**Returns:** Cost model outline, optimization plan, and tagging checklist.

**Example delegation:**
```text
Delegate to finops-cost-analyst:
Review scenarios/08-finops-caching/ai-agent-cost-brief.md for token usage,
SKU sizing, and caching opportunities.
```

### [confluence-doc-writer.md](.claude/agents/confluence-doc-writer.md)

**Role:** Turns technical analysis into Confluence-ready architecture documents, ADRs, runbooks, and executive summaries.

**Use when:** You have completed specialist reviews and need a clean, publishable document. This agent is typically the last in a chain.

**Returns:** Confluence-ready Markdown with executive summaries, tables, action-oriented steps, risk sections, and decision records. Does not invent facts; marks assumptions clearly.

**Example delegation:**
```text
Delegate to confluence-doc-writer:
Take the subagent findings from the secure RAG review and produce a
Confluence-ready architecture decision record.
```

---

## 7. Layer 3 — Skills: `.claude/skills/`

Skills are on-demand, repeatable workflows. Unlike CLAUDE.md (which is always active), a Skill is only loaded when you explicitly invoke it. Each Skill defines the procedure, checklist, and output format for a specific type of task. Skills keep CLAUDE.md short and focused on stable rules while pushing long checklists into the Skill where they belong.

### [secure-rag-architecture/SKILL.md](.claude/skills/secure-rag-architecture/SKILL.md)

**Purpose:** Design or review an enterprise Azure AI Foundry + Azure AI Search + private data RAG architecture.

**Covers:** Identity (managed identities, RBAC), network (private endpoints for AI Foundry, AI Search, Storage, SQL, DNS/firewall), data (classification, chunking, access filters, citations), security (no public access, Key Vault, audit logs, prompt injection), and operations (index refresh, monitoring, incident response).

**Output:** Target-state architecture, flow table, component table, RBAC matrix, firewall/DNS matrix, implementation steps, validation checklist.

**Invoke with:**
```text
Use the secure-rag-architecture skill to review scenarios/01-secure-rag/architecture-brief.md.
```

### [enterprise-architecture-review/SKILL.md](.claude/skills/enterprise-architecture-review/SKILL.md)

**Purpose:** Run a structured enterprise architecture review across all domains and produce an Architecture Decision Record (ADR) and implementation backlog.

**Covers:** A seven-domain decomposition (platform, security, network/DNS, Terraform/IaC, DevSecOps, data platform, FinOps). Reads the architecture brief, identifies missing information, delegates to subagents, builds decision tables, and produces a final ADR.

**Template:** Uses [templates/architecture-decision-record.md](templates/architecture-decision-record.md).

**Supporting file:** [enterprise-architecture-review/templates/review-checklist.md](.claude/skills/enterprise-architecture-review/templates/review-checklist.md) — a domain-by-domain checklist used during the review workflow.

**Invoke with:**
```text
Use the enterprise-architecture-review skill on @<your-architecture-brief>.
```

### [terraform-landing-zone-module/SKILL.md](.claude/skills/terraform-landing-zone-module/SKILL.md)

**Purpose:** Create or review Terraform modules for Azure enterprise landing zone components.

**Covers:** Provider version pinning, no hard-coded subscription IDs, variable validation, secure defaults, mandatory tags, private networking defaults, diagnostic settings, example usage, outputs, lifecycle/state migration notes, and test commands.

**Output:** Module summary, variable table, resource map, security defaults, example usage, migration/state notes, PR checklist.

**Invoke with:**
```text
Use the terraform-landing-zone-module skill to review scenarios/02-terraform-landing-zone/main.tf.
```

### [devsecops-pipeline-review/SKILL.md](.claude/skills/devsecops-pipeline-review/SKILL.md)

**Purpose:** Review Azure DevOps or GitHub Actions pipelines for secure enterprise deployment.

**Covers:** Workload identity federation, environment approvals, manual validation gates, secrets handling, IaC/SAST/dependency/container scanning, artifact retention, rollback strategy, audit trail, branch policies, and separation of duties.

**Output:** Issue table, recommended pipeline stages, required service connection permissions, approval model, YAML improvement snippets, acceptance criteria.

**Invoke with:**
```text
Use the devsecops-pipeline-review skill on scenarios/03-devsecops-pipeline/azure-pipelines.yml.
```

### [apim-apiops-governance/SKILL.md](.claude/skills/apim-apiops-governance/SKILL.md)

**Purpose:** Review or design Azure API Management platform design and API publishing workflows.

**Covers:** Platform vs. application team ownership, repository structure, OpenAPI validation, policy layering (JWT validation, rate limits, backend auth, correlation IDs), environment config, CI/CD approvals, and logging/diagnostics.

**Output:** APIM ownership RACI, API onboarding checklist, sample repository structure, policy decision table, pipeline stages.

**Invoke with:**
```text
Use the apim-apiops-governance skill on scenarios/04-apim-apiops/api-onboarding-request.md.
```

### [network-dependency-mapping/SKILL.md](.claude/skills/network-dependency-mapping/SKILL.md)

**Purpose:** Map Azure network dependencies across PaaS services, private endpoints, firewall, DNS, NSG, and UDR.

**Covers:** Builds six tables: source/destination flow, DNS resolution path, private endpoint table, firewall rule table, NSG rule table, UDR/route table. Answers six key questions: source subnet, destination private IP/FQDN, DNS resolution, traffic inspection, route symmetry, and team ownership per rule.

**Template:** Uses [templates/network-dependency-matrix.md](templates/network-dependency-matrix.md).

**Invoke with:**
```text
Use the network-dependency-mapping skill on scenarios/05-private-endpoint-vendor-intake/intake.md.
```

### [incident-runbook-generator/SKILL.md](.claude/skills/incident-runbook-generator/SKILL.md)

**Purpose:** Generate incident response and operational runbooks for Azure services.

**Covers:** Symptoms, impact, detection, triage steps, logs/metrics to check, safe remediation, escalation path, rollback, post-incident actions, and preventive controls.

**Template:** Uses [templates/incident-runbook.md](templates/incident-runbook.md).

**Invoke with:**
```text
Use the incident-runbook-generator skill on scenarios/07-incident-change-pack/incident-notes.md.
```

### [change-advisory-pack/SKILL.md](.claude/skills/change-advisory-pack/SKILL.md)

**Purpose:** Create CAB/change advisory packages before production changes.

**Covers:** Change summary, business reason, impacted services, risk level, implementation steps, validation steps, rollback plan, communication plan, approvers, maintenance window, and evidence required after change.

**Invoke with:**
```text
Use the change-advisory-pack skill to create a CAB package from
scenarios/07-incident-change-pack/incident-notes.md.
```

### [finops-caching-strategy/SKILL.md](.claude/skills/finops-caching-strategy/SKILL.md)

**Purpose:** Design cost optimization, cloud FinOps, and Claude prompt caching strategy.

**Covers:** Cloud service SKU choices, idle resource risk, tagging/showback, reserved/savings options, identifying cacheable stable context vs. dynamic context, and evaluation metrics.

**Output:** Cost driver table, cache strategy table, measurement plan, optimization backlog.

**Invoke with:**
```text
Use the finops-caching-strategy skill on scenarios/08-finops-caching/ai-agent-cost-brief.md.
```

### [prompt-engineering-architecture/SKILL.md](.claude/skills/prompt-engineering-architecture/SKILL.md)

**Purpose:** Build high-quality, structured prompts for enterprise architecture work.

**Covers:** A ten-element prompt structure (role, objective, context, inputs, constraints, standards, tasks, output format, quality bar, assumptions). Architecture-specific techniques: force plane separation, ask for dependency matrices, validation commands, risks/mitigations, implementation backlogs, decision logs, and example anchors.

**Invoke with:**
```text
Use the prompt-engineering-architecture skill to help me write a structured prompt for reviewing our
Databricks Unity Catalog access model.
```

---

## 8. Layer 4 — Hooks: `.claude/hooks/`

Hooks are Python scripts that the Claude Code harness calls automatically at specific events. They cannot be bypassed by asking Claude nicely — they run at the OS level before Claude can act. This makes them the hardest enforcement layer in the lab.

### [guard_bash.py](.claude/hooks/guard_bash.py)

**Trigger:** `PreToolUse` on any `Bash` tool call.

**What it does:** Reads the command Claude is about to run and pattern-matches it against two lists.

**BLOCK list** — these commands are denied outright:
- `rm -rf`
- `terraform destroy`
- `az group delete` / `az resource delete`
- `kubectl delete`
- `helm uninstall`
- `docker system prune`
- `curl ... | sh` or `wget ... | sh`

**ASK list** — these commands require approval before running:
- `terraform apply`
- `az role assignment create`
- `az ad` (Azure AD operations)
- `kubectl apply`

**Output:** Returns a JSON `decision` of `block`, `ask`, or `allow`. Claude Code reads this decision and either stops execution, prompts the user, or proceeds.

**How to test it:**
```bash
# Should return block:
python3 .claude/hooks/guard_bash.py <<'JSON'
{"tool_name":"Bash","tool_input":{"command":"terraform destroy -auto-approve"}}
JSON

# Should return ask:
python3 .claude/hooks/guard_bash.py <<'JSON'
{"tool_name":"Bash","tool_input":{"command":"terraform apply -auto-approve"}}
JSON

# Should return allow:
python3 .claude/hooks/guard_bash.py <<'JSON'
{"tool_name":"Bash","tool_input":{"command":"terraform plan -out=tfplan"}}
JSON
```

### [post_edit_policy_check.py](.claude/hooks/post_edit_policy_check.py)

**Trigger:** `PostToolUse` on any `Edit` or `Write` tool call.

**What it does:** After Claude edits a file, this hook reads the file and checks for policy compliance. It does not block — it warns.

- For `.tf` files: warns if `tags` is missing, warns if `public_network_access_enabled = true` is present.
- For `.md`/`.markdown` files: warns if `Owner`, `Risk`, or `Rollback` sections are missing.

**How to upgrade it:** Change `"decision": "allow"` to `"decision": "block"` in the output JSON once your organization agrees on mandatory standards. Until then it operates as a soft-policy reminder.

### [session_start_context.py](.claude/hooks/session_start_context.py)

**Trigger:** `SessionStart` — runs once when Claude Code opens this project.

**What it does:** Prints a compact context reminder:
- Enterprise architect lab loaded.
- Start with Plan Mode for major architecture changes.
- Use Skills for procedures and subagents for specialist reviews.
- Use MCP for enterprise standards instead of pasting stale context.
- Do not run destructive commands without approval.

This is the "welcome briefing" injected into Claude's context at the start of every session.

---

## 9. Layer 5 — Permissions: `.claude/settings.json`

**File:** [.claude/settings.json](.claude/settings.json)

This file is the permission policy for the project. It tells Claude Code what it can do automatically, what requires user approval, and what is always denied.

### Default mode

```json
"defaultMode": "plan"
```

Claude starts in Plan Mode for major operations, requiring explicit user approval before executing changes.

### Allow (no prompt required)

| Permission | Why it is safe |
|---|---|
| `Read(*)`, `Glob(*)`, `Grep(*)`, `LS(*)` | Read-only inspection of the repo |
| `Bash(python3 scripts/validate_lab.py)` | Safe lab validation only |
| `Bash(python3 .claude/hooks/guard_bash.py *)` | Testing the hook itself |
| `Bash(npm run build)`, `Bash(npm test)` | Build/test, non-destructive |
| `Bash(git diff *)`, `Bash(git status *)` | Read-only git inspection |

### Ask (user approval required)

| Permission | Why it needs approval |
|---|---|
| `Edit(*)`, `Write(*)` | Any file modification |
| `Bash(terraform plan *)` | Shows what would change — safe but needs awareness |
| `Bash(az *)` | Azure CLI — can make real changes |
| `Bash(kubectl *)` | Kubernetes — can affect live workloads |
| `Bash(npm install *)` | Package installation — changes the filesystem |

### Deny (always blocked)

| Permission | Why it is blocked |
|---|---|
| `Read(.env)`, `Read(**/.env.*)` | Secrets must never be read |
| `Read(**/secrets/**)`, `Read(**/*.pem)`, `Read(**/*.key)` | Private key files blocked |
| `Bash(rm -rf *)` | Destructive deletion |
| `Bash(terraform destroy *)` | Destroys real infrastructure |
| `Bash(az group delete *)`, `Bash(az resource delete *)` | Azure resource deletion |
| `Bash(kubectl delete *)` | Kubernetes resource deletion |
| `Bash(curl * \| sh)`, `Bash(wget * \| sh)` | Remote script execution |

### Hooks wired in settings

The settings file also wires the three hook scripts to their triggers:
- `guard_bash.py` → `PreToolUse` on `Bash`
- `post_edit_policy_check.py` → `PostToolUse` on `Edit\|Write`
- `session_start_context.py` → `SessionStart`

### Environment variable

```json
"env": { "CLAUDE_ENTERPRISE_LAB": "true" }
```

This marker lets hooks and scripts detect that they are running in the lab context.

### [.claude/settings.local.example.json](.claude/settings.local.example.json)

A template for your personal local overrides (not committed to git). Copy it to `.claude/settings.local.json` and fill in your Azure subscription ID and Anthropic API key. This file is in `.gitignore` to prevent accidental secret commit.

---

## 10. Layer 6 — Output Styles: `.claude/output-styles/`

Output styles define the structure and tone of Claude's responses. Instead of repeating formatting instructions in every prompt, you reference the output style once and Claude produces consistently structured documents.

### [enterprise-architect.md](.claude/output-styles/enterprise-architect.md)

**Use for:** Architecture reviews, standards documents, and implementation guidance.

**Required sections in order:**
1. Executive Summary
2. Current State / Problem
3. Recommended Target State
4. Architecture Decisions
5. Implementation Plan
6. Security and Governance
7. Networking and DNS
8. Identity and RBAC
9. Observability
10. Cost / FinOps
11. Risks and Mitigations
12. Open Questions
13. Backlog / User Stories

**Tone:** Professional, precise, direct, enterprise-ready. No hype, no unsupported claims.

**Invoke with:**
```text
Use the enterprise-architect output style for this review.
```

### [executive-brief.md](.claude/output-styles/executive-brief.md)

**Use for:** VP/CIO/ARB summaries where decision-makers need the bottom line without implementation details.

**Required sections in order:**
1. One-paragraph decision summary
2. Business value
3. Risk reduction
4. Cost/effort view
5. Key decisions required
6. Recommended next action

**Tone:** Short technical detail, appendix references for depth.

**Invoke with:**
```text
Use the executive-brief output style for this summary.
```

---

## 11. Layer 7 — MCP: `.mcp.json` + `mcp/`

MCP (Model Context Protocol) connects Claude to external tools and data sources. In this lab, it connects Claude to a local enterprise standards server so Claude can fetch standards on demand instead of you pasting them into every prompt.

### [.mcp.json](.mcp.json)

Project-level MCP configuration. It tells Claude Code where to find the enterprise standards server:

```json
{
  "mcpServers": {
    "enterprise-standards": {
      "command": "node",
      "args": ["mcp/enterprise-standards-server/dist/index.js"],
      "env": {
        "ENTERPRISE_STANDARDS_FILE": "mcp/enterprise-standards-server/data/control-matrix.json"
      }
    }
  }
}
```

Claude Code reads this when you open the project and offers to start the server. You can also enable it with `/mcp` inside Claude Code.

### [mcp/enterprise-standards-server/src/index.ts](mcp/enterprise-standards-server/src/index.ts)

The TypeScript MCP server. It exposes three tools to Claude:

| MCP Tool | What it does |
|---|---|
| `list_standards` | Lists all available standard keys in the control matrix |
| `get_standard` | Fetches one standard by key (e.g., `private-endpoint`, `azure-ai-search`, `apim`, `terraform`) |
| `evaluate_controls` | Compares architecture text against the required controls for a standard and returns a match report |

### [mcp/enterprise-standards-server/data/control-matrix.json](mcp/enterprise-standards-server/data/control-matrix.json)

The data file the MCP server reads. It contains four enterprise standards:

| Standard key | Purpose | Controls included |
|---|---|---|
| `private-endpoint` | Keep sensitive PaaS data plane traffic private | Subnet CIDR, DNS zone linkage, public access disabled, firewall/NSG rules, validation tests |
| `azure-ai-search` | Provide secure retrieval layer for enterprise RAG | Managed identity to source data, index access strategy, private endpoint, diagnostic logs, ingestion pipeline ownership |
| `apim` | Govern API exposure, authentication, throttling, backend routing | JWT validation, rate limits, named values in Key Vault, API versioning, diagnostics/correlation IDs |
| `terraform` | Enable repeatable IaC with secure defaults | Provider pinning, remote state, variable validation, mandatory tags, diagnostic settings, plan output in PR |

Extend this file with your own organization's standards. The server reads it at startup from the path set in the environment variable.

### [mcp/enterprise-standards-server/package.json](mcp/enterprise-standards-server/package.json)

Node.js package manifest for the MCP server.

### [mcp/enterprise-standards-server/tsconfig.json](mcp/enterprise-standards-server/tsconfig.json)

TypeScript compiler configuration.

### How to build and start the MCP server

```bash
cd mcp/enterprise-standards-server
npm install
npm run build
npm start

# Or from project root:
make mcp-build
make mcp-start
```

### How to use it in Claude Code

```text
Use MCP to list available enterprise standards.
Fetch the private-endpoint and azure-ai-search standards.
Apply them to scenarios/01-secure-rag/architecture-brief.md.
```

---

## 12. Layer 8 — API Examples: `api-examples/`

These examples show how to move beyond interactive Claude Code into programmatic enterprise automation. They are starter templates — review the latest Anthropic SDK documentation and confirm package versions before production use.

### [api-examples/prompt-caching/prompt_caching_example.py](api-examples/prompt-caching/prompt_caching_example.py)

**Purpose:** Shows how to cache stable enterprise standards in Claude's context using the `cache_control` flag, then send only the changing project brief each call.

**Pattern:**
- `ENTERPRISE_STANDARDS` block is marked with `"cache_control": {"type": "ephemeral"}` — cached after the first call.
- `PROJECT_BRIEF` is the dynamic part — changes per review.

**When to use this:** When you run many architecture reviews against different project briefs but the enterprise standards are stable. Reduces token cost and latency on repeated calls.

**Run it:**
```bash
export ANTHROPIC_API_KEY="your-key"
pip install anthropic
python3 api-examples/prompt-caching/prompt_caching_example.py
```

### [api-examples/files-api/files_api_reference_example.py](api-examples/files-api/files_api_reference_example.py)

**Purpose:** Shows how to upload an enterprise standards document once and reference it by file ID in subsequent API calls, instead of re-sending the full text each time.

**Pattern:**
- `client.beta.files.upload()` — uploads the document and returns a file ID.
- The file ID is referenced in the message content as `{"type": "document", "source": {"type": "file", "file_id": ...}}`.

**When to use this:** When you have large standards PDFs or documents that are reused across many API calls. The file is stored server-side and referenced by ID.

**Run it:**
```bash
export ANTHROPIC_API_KEY="your-key"
pip install anthropic
python3 api-examples/files-api/files_api_reference_example.py
```

### [api-examples/agent-sdk/architecture_review_orchestrator.py](api-examples/agent-sdk/architecture_review_orchestrator.py)

**Purpose:** A conceptual orchestrator pattern for running a structured multi-agent architecture review programmatically using the Claude Agent SDK.

**Pattern:**
1. Loads the architecture brief from disk.
2. Defines a list of specialist agent names.
3. Builds a structured review prompt with a required output contract.
4. Writes a template result JSON showing what the wired SDK call would produce.

**Current state:** This is a template, not a fully wired SDK implementation. The comment in the file is explicit: replace the `result` dict section with the actual Claude Agent SDK query function.

**How to use it:** Read it with Claude and ask for a production-ready design:
```text
Read api-examples/agent-sdk/architecture_review_orchestrator.py.
Improve it into a production-ready CI/CD architecture review pipeline.
Include logging, run IDs, output storage, identity model, human approval, and failure handling.
```

---

## 13. Scenarios: Nine Enterprise Labs

Each scenario folder contains a realistic enterprise problem, input files, and a suggested Claude prompt. Run them in order if you are learning, or jump to the one matching your current real-world problem.

### [scenarios/01-secure-rag/](scenarios/01-secure-rag/)

**Problem:** Design a secure internal AI assistant for policy documents using Azure AI Foundry, AI Search, ADLS Gen2, Key Vault, and APIM.

**Input files:**
- [architecture-brief.md](scenarios/01-secure-rag/architecture-brief.md) — business need, proposed services, constraints, unknowns.

**Concepts practiced:** CLAUDE.md, secure-rag-architecture Skill, subagents (5 specialists), MCP standards, output style.

**Suggested prompt:**
```text
Use the secure-rag-architecture skill to review scenarios/01-secure-rag/architecture-brief.md.
Use subagents: azure-platform-architect, security-threat-modeler, network-dns-firewall-specialist,
data-platform-architect, and finops-cost-analyst.
Use MCP to fetch standards for azure-ai-search and private-endpoint.
Return a Confluence-ready target-state architecture and implementation backlog.
```

### [scenarios/02-terraform-landing-zone/](scenarios/02-terraform-landing-zone/)

**Problem:** Review a sample Terraform landing zone module and make it enterprise-ready.

**Input files:**
- [main.tf](scenarios/02-terraform-landing-zone/main.tf) — sample Terraform module with intentional gaps.
- [variables.tf](scenarios/02-terraform-landing-zone/variables.tf) — variable declarations.
- [expected-improvements.md](scenarios/02-terraform-landing-zone/expected-improvements.md) — what a good review should catch.

**Concepts practiced:** terraform-landing-zone-module Skill, hooks (no `terraform apply` allowed), permissions, terraform-module-engineer and security-threat-modeler subagents.

**Suggested prompt:**
```text
Use the terraform-landing-zone-module skill to review scenarios/02-terraform-landing-zone/main.tf
and variables.tf. Use terraform-module-engineer and security-threat-modeler subagents.
Do not run terraform apply. Return a refactor plan and improved module structure.
```

### [scenarios/03-devsecops-pipeline/](scenarios/03-devsecops-pipeline/)

**Problem:** Improve a CI/CD pipeline for Terraform deployment to meet enterprise security and governance requirements.

**Input files:**
- [azure-pipelines.yml](scenarios/03-devsecops-pipeline/azure-pipelines.yml) — current pipeline with gaps.
- [pipeline-requirements.md](scenarios/03-devsecops-pipeline/pipeline-requirements.md) — what the pipeline needs to do.

**Concepts practiced:** devsecops-pipeline-review Skill, safe Bash tool use, hooks, devsecops-reviewer subagent.

**Suggested prompt:**
```text
Use the devsecops-pipeline-review skill to review scenarios/03-devsecops-pipeline/azure-pipelines.yml.
Identify missing WIF permissions, approval gates, scanning, artifact handling, and rollback.
Return improved YAML snippets and acceptance criteria.
```

### [scenarios/04-apim-apiops/](scenarios/04-apim-apiops/)

**Problem:** Design an APIM/APIOps governance model for a new API onboarding request.

**Input files:**
- [api-onboarding-request.md](scenarios/04-apim-apiops/api-onboarding-request.md) — what the team wants to publish.

**Concepts practiced:** apim-apiops-governance Skill, output templates, MCP (`apim` standard), API policy review.

**Suggested prompt:**
```text
Use the apim-apiops-governance skill to review scenarios/04-apim-apiops/api-onboarding-request.md.
Use MCP to fetch the apim standard.
Create a platform/app team RACI, repo structure, policy set, and pipeline workflow.
```

### [scenarios/05-private-endpoint-vendor-intake/](scenarios/05-private-endpoint-vendor-intake/)

**Problem:** A vendor needs private network access. Produce the DNS, firewall, NSG, UDR, and validation matrices for their intake request.

**Input files:**
- [intake.md](scenarios/05-private-endpoint-vendor-intake/intake.md) — vendor's connectivity requirements.

**Concepts practiced:** network-dependency-mapping Skill, MCP (`private-endpoint` standard), network-dns-firewall-specialist subagent.

**Suggested prompt:**
```text
Use the network-dependency-mapping skill to review scenarios/05-private-endpoint-vendor-intake/intake.md.
Use MCP to fetch the private-endpoint standard.
Create DNS, firewall, NSG, UDR, and validation matrices.
```

### [scenarios/06-cloud-data-platform/](scenarios/06-cloud-data-platform/)

**Problem:** Design governance and access model for an enterprise Azure data platform using ADLS Gen2, Databricks, ADF, and Power BI.

**Input files:**
- [data-platform-brief.md](scenarios/06-cloud-data-platform/data-platform-brief.md) — current state and requirements.

**Concepts practiced:** enterprise-architecture-review Skill, data-platform-architect subagent, Databricks/ADLS standards.

**Suggested prompt:**
```text
Use enterprise-architecture-review and the data-platform-architect subagent
to review scenarios/06-cloud-data-platform/data-platform-brief.md.
Create access model, network model, data zone model, and operational backlog.
```

### [scenarios/07-incident-change-pack/](scenarios/07-incident-change-pack/)

**Problem:** A production incident occurred. Create a CAB change advisory pack and incident runbook from the incident notes.

**Input files:**
- [incident-notes.md](scenarios/07-incident-change-pack/incident-notes.md) — raw incident notes.

**Concepts practiced:** incident-runbook-generator Skill, change-advisory-pack Skill, output styles, [templates/incident-runbook.md](templates/incident-runbook.md).

**Suggested prompt:**
```text
Use the incident-runbook-generator and change-advisory-pack skills
to create a CAB package from scenarios/07-incident-change-pack/incident-notes.md.
Return the runbook, validation checklist, rollback, and communication plan.
```

### [scenarios/08-finops-caching/](scenarios/08-finops-caching/)

**Problem:** AI agent costs are growing. Design a cloud cost and Claude prompt caching strategy from the cost brief.

**Input files:**
- [ai-agent-cost-brief.md](scenarios/08-finops-caching/ai-agent-cost-brief.md) — current usage and cost drivers.

**Concepts practiced:** finops-caching-strategy Skill, prompt caching concepts, finops-cost-analyst subagent.

**Suggested prompt:**
```text
Use the finops-caching-strategy skill to review scenarios/08-finops-caching/ai-agent-cost-brief.md.
Create a cloud cost and Claude prompt caching strategy.
Include a cost driver table, cache strategy table, and measurement plan.
```

### [scenarios/09-agent-sdk-review/](scenarios/09-agent-sdk-review/)

**Problem:** Convert the manual architecture review workflow into a repeatable programmatic automation pattern using the Claude Agent SDK.

**Input files:** References `api-examples/agent-sdk/architecture_review_orchestrator.py`.

**Concepts practiced:** Agent SDK patterns, programmatic orchestration, CI/CD integration, structured output contracts.

**Suggested prompt:**
```text
Read api-examples/agent-sdk/architecture_review_orchestrator.py.
Improve it into a production-ready design. Include logging, identity, output storage,
human approval gates, and failure handling. Mark SDK-specific placeholders clearly.
```

---

## 14. Templates

Templates are blank-but-structured document skeletons. Skills reference them in their output instructions. Claude fills them in during a review.

### [templates/architecture-decision-record.md](templates/architecture-decision-record.md)

Used by the enterprise-architecture-review Skill. Sections: Title, Status, Date, Decision Owner, Business Context, Problem Statement, Options Considered (comparison table), Decision, Rationale, Security/Network/Identity/Operational/Cost Impact, Risks and Mitigations (table), Implementation Plan, Validation Plan, Rollback Plan, Open Questions.

**How to use:**
```text
Use templates/architecture-decision-record.md to format the output ADR for this review.
```

### [templates/incident-runbook.md](templates/incident-runbook.md)

Used by the incident-runbook-generator Skill. Sections: Service, Symptoms, Impact, Severity, Detection, Triage Steps, Logs and Metrics, Safe Remediation, Escalation, Rollback, Communication Template, Post-Incident Actions, Preventive Controls.

**How to use:**
```text
Use templates/incident-runbook.md to write a runbook for the Azure AI Search outage.
```

### [templates/network-dependency-matrix.md](templates/network-dependency-matrix.md)

Used by the network-dependency-mapping Skill. Contains five pre-formatted Markdown tables: flow table, DNS table, firewall/NSG table, UDR table, and a validation commands block.

**How to use:**
```text
Use templates/network-dependency-matrix.md to document the connectivity for this private endpoint intake.
```

### [templates/user-story.md](templates/user-story.md)

A standard user story template with: Title, As a / I want / So that statement, Description, Acceptance Criteria (Given/When/Then), Technical Notes, Dependencies, Risks, and Definition of Done.

**How to use:**
```text
Create user stories for the implementation backlog using templates/user-story.md format.
```

---

## 15. Prompts

Reusable prompt templates in `prompts/` that you can copy, paste, and adapt. They are written as structured prompts referencing the correct Skills, subagents, and output styles.

### [prompts/architecture-board-review.md](prompts/architecture-board-review.md)

A full enterprise ARB simulation prompt. References CLAUDE.md baseline, enterprise-architecture-review Skill, MCP standards, five subagents, enterprise-architect output style. Returns executive summary, target-state recommendation, option comparison, risk register, dependency matrix, implementation backlog, validation/rollback plan, and open ARB decisions.

**Copy and adapt it:**
```text
Run an architecture board review for @your-architecture-brief.md.
[paste content of prompts/architecture-board-review.md, replacing placeholders]
```

### [prompts/network-flow-troubleshooting.md](prompts/network-flow-troubleshooting.md)

A network troubleshooting prompt. References the network-dependency-mapping Skill and network-dns-firewall-specialist subagent. Builds all six tables plus likely root causes.

**Use for:** Any connectivity issue between Azure PaaS services, private endpoints, or on-premises hybrid connectivity.

### [prompts/terraform-module-review.md](prompts/terraform-module-review.md)

A Terraform module review prompt. References the terraform-landing-zone-module Skill plus terraform-module-engineer and security-threat-modeler subagents. Explicitly does not apply changes. Returns design issues, secure default recommendations, refactor plan, variable/output table, state migration notes, and PR checklist.

---

## 16. Docs: Reference Reading

These files are reference documents for building architectural judgment, not just prompts. Read them when you want to understand the "why" behind the lab's design choices.

### [docs/context-engineering.md](docs/context-engineering.md)

Explains where each type of context belongs and introduces the principle of progressive disclosure. The key table:

| Context type | Where it belongs |
|---|---|
| Stable enterprise standards | CLAUDE.md, files, prompt cache |
| Repeatable procedure | Skill |
| Specialist point of view | Subagent |
| Current/live enterprise data | MCP |
| One-time task input | Prompt or @file |
| Output format | Output style/template |

Also explains token economy: keep CLAUDE.md short, put long checklists in Skills, put huge stable documents behind Files API or prompt cache, put current enterprise data behind MCP.

### [docs/anti-patterns.md](docs/anti-patterns.md)

A compact table of nine anti-patterns and their better alternatives. Essential reading before designing your own Claude workflows. Covers: giant prompts, unlimited Bash, copy-pasted standards, unchecked agent decisions, no evidence templates, no source files, no plane separation, no cost model, no operations model.

### [docs/architecture-instincts.md](docs/architecture-instincts.md)

Builds four mental habits every Claude architect should internalize:
1. Always separate planes (control, data, identity, network, observability, governance).
2. Build matrices not paragraphs (force clarity through tables).
3. Ask for failure modes (DNS failure, private endpoint delays, token acquisition failures, regional outages, 2AM operator scenarios).
4. Use Claude as a review board (platform, security, network, data, FinOps, operations).

### [docs/security-guardrails.md](docs/security-guardrails.md)

Documents the complete security guardrail stack across all seven layers (permissions, hooks, Skills, subagents, MCP, CI/CD, human approval). Also lists the minimum deny list and the enterprise approval pattern for production changes (plan → evidence → review → CAB → apply → validate → capture).

---

## 17. Scripts

### [scripts/validate_lab.py](scripts/validate_lab.py)

Validates that the eight critical lab files are present and that the three JSON configuration files parse correctly. Run this whenever you make structural changes to the lab.

```bash
python3 scripts/validate_lab.py
# Expected: Lab validation passed.
```

Use it in CI to verify the lab integrity after modifications.

### [scripts/tree.txt](scripts/tree.txt)

A static snapshot of the directory tree, used for reference and documentation.

---

## 18. Plugins

### [plugins/enterprise-azure-architect-plugin/](plugins/enterprise-azure-architect-plugin/)

A skeleton for packaging the lab's skills, subagents, hooks, and MCP configuration into a distributable plugin that can be installed in other repositories.

**Files:**
- [plugin.json](plugins/enterprise-azure-architect-plugin/plugin.json) — manifest with name, version, description.
- [README.md](plugins/enterprise-azure-architect-plugin/README.md) — production checklist: verify plugin schema, namespace skills, no embedded secrets, decide whether MCP is bundled or separate, add versioning, test in a clean repo.

**Current state:** This is a learning skeleton. Verify the current Claude Code plugin schema before attempting to publish.

---

## 19. Full Learning Path (Day by Day)

This is the recommended sequence for someone working through the lab systematically.

### Day 1 — Context Engineering (Lab 1 + Lab 2)

**Goal:** Feel how CLAUDE.md changes Claude's behavior, then add a Skill.

1. Open the project: `claude`
2. Run the validate script: `make validate`
3. Ask Claude to summarize the architecture standards it will follow (Lab 1).
4. Compare with a Skill-driven review (Lab 2).
5. Read [docs/context-engineering.md](docs/context-engineering.md).

**Key question:** What is the difference in output quality between raw CLAUDE.md and CLAUDE.md + Skill?

### Day 2 — Subagents (Lab 3)

**Goal:** Feel the value of isolated specialist review.

1. Run the secure-rag scenario with five subagents (Lab 3).
2. Ask Claude to explain which parts of the answer came from each subagent.
3. Notice where the specialists disagree or add domain-specific detail that a single prompt would miss.

**Key question:** Would a single prompt have caught what the security-threat-modeler or network-dns-firewall-specialist found?

### Day 3 — Guardrails (Lab 4)

**Goal:** Understand safe agent execution.

1. Run `make hook-demo` — observe the block response.
2. Test the ASK pattern: `terraform apply`.
3. Review [.claude/settings.json](.claude/settings.json) and understand why each permission is in allow/ask/deny.
4. Read [docs/security-guardrails.md](docs/security-guardrails.md).

**Key question:** What would happen if Claude had unrestricted Bash access in a production environment?

### Day 4 — MCP (Lab 5)

**Goal:** Stop copy-pasting standards into every prompt.

1. Build and start the MCP server: `make mcp-build && make mcp-start`
2. Enable it in Claude Code: `/mcp`
3. Ask Claude to list available standards and fetch `private-endpoint`.
4. Apply the standard to Scenario 05.

**Key question:** How does fetching a standard from MCP differ from pasting it into the prompt?

### Day 5 — API Patterns (Labs 6 + 7)

**Goal:** Understand prompt caching and Files API as cost/performance tools.

1. Read [api-examples/prompt-caching/prompt_caching_example.py](api-examples/prompt-caching/prompt_caching_example.py).
2. Ask Claude which parts are cacheable and why.
3. Read [api-examples/files-api/files_api_reference_example.py](api-examples/files-api/files_api_reference_example.py).
4. Ask Claude when you would use Files API vs. prompt caching.

**Key question:** In a scenario where you run 50 architecture reviews per day, what is the cost difference?

### Day 6 — All Scenarios

**Goal:** Apply the lab to nine different real enterprise problems.

Work through Scenarios 02–09, using the suggested prompts from each README. For each one, note which Skills, subagents, and output styles produce the most useful output.

### Day 7 — Build Your Own (Lab 8 + 9)

**Goal:** Design your own skill, adapt the orchestrator, and prepare to apply this to real work.

1. Copy a Skill: `cp -R .claude/skills/enterprise-architecture-review .claude/skills/my-org-review`
2. Edit the SKILL.md to match your organization's review process.
3. Read [api-examples/agent-sdk/architecture_review_orchestrator.py](api-examples/agent-sdk/architecture_review_orchestrator.py).
4. Run the full architecture board simulation (Lab 9).

---

## 20. Decision Guide: What to Use When

| Situation | Use this | Configure here |
|---|---|---|
| Stable project-wide rules Claude should always follow | CLAUDE.md | `CLAUDE.md` |
| A repeatable checklist or workflow | Skill | `.claude/skills/<name>/SKILL.md` |
| A domain expert review (security, network, Terraform, etc.) | Subagent | `.claude/agents/<name>.md` |
| Live enterprise data (standards, tickets, Azure state) | MCP | `.mcp.json` + MCP server |
| Blocking unsafe or destructive commands | Hooks + permissions | `.claude/settings.json` + `.claude/hooks/` |
| Consistent document format across reviews | Output style | `.claude/output-styles/*.md` |
| Programmatic, scheduled, or CI/CD-triggered reviews | Agent SDK | `api-examples/agent-sdk/` |
| Repeated large stable context (cost/latency optimization) | Prompt caching | `api-examples/prompt-caching/` |
| Reusable large reference documents | Files API | `api-examples/files-api/` |
| Distributing skills/agents/hooks across many repos | Plugin | `plugins/` |

---

## 21. Anti-Patterns to Avoid

| Anti-pattern | Why it fails | What to do instead |
|---|---|---|
| One giant prompt with all standards pasted | Token waste, inconsistent, stale | CLAUDE.md + Skills + MCP |
| One mega-agent reviewing everything | Context pollution, weak specialist coverage | Use subagents per domain |
| Copy/paste enterprise standards into every chat | Stale context, maintenance burden | MCP |
| Letting Claude run arbitrary Bash | Operational risk, accidental destruction | Allow/ask/deny + hooks |
| Asking for architecture without source files | Hallucination risk | Attach files with @ references |
| Skipping output templates | Hard to use in governance boards | Use output styles and templates |
| No cache strategy | Cost and latency waste | Cache stable standards, prompt caching example |
| No validation loop | Beautiful but untested output | Hooks + validate_lab.py + CI |
| CLAUDE.md with 50-page standards | Always-on context bloat | Keep CLAUDE.md concise, use Skills for long checklists |
| Using CLAUDE.md for procedures | CLAUDE.md is memory, not a workflow engine | Move procedures into Skills |

---

## 22. The Golden Composition

The highest-value use of this lab is the full architecture board simulation. This is what enterprise-grade Claude usage looks like:

```text
Run an architecture board simulation for @architecture-brief.md.

Use:
- CLAUDE.md baseline standards (always active)
- enterprise-architecture-review skill (defines the review process)
- enterprise-standards MCP server (fetches live control matrix)
- Subagents: azure-platform-architect, security-threat-modeler,
  network-dns-firewall-specialist, data-platform-architect, finops-cost-analyst
- enterprise-architect output style
- templates/architecture-decision-record.md

Return:
1. Final ADR
2. Implementation backlog
3. Risk register
4. Validation checklist
5. Missing decisions for ARB
```

This single prompt composition activates every layer:

| Layer | Active component |
|---|---|
| Memory | CLAUDE.md |
| Workflow | enterprise-architecture-review Skill |
| Specialists | 5 subagents |
| External data | MCP standards server |
| Guardrails | hooks + permissions |
| Output | enterprise-architect style + ADR template |

The result is a Confluence-ready architecture decision package that a real Architecture Review Board can act on — produced in minutes, not days.

---

*Generated from review of all 82 files in the claude-enterprise-architect-lab pack.*
