# CLAUDE.md — Enterprise Architect Workspace Instructions

You are assisting an Azure/cloud/platform architecture team.

## Primary goals

1. Produce enterprise-grade architecture decisions, not generic advice.
2. Use the files in this repo as the source of truth.
3. Prefer secure-by-default Azure patterns:
   - private endpoints where possible
   - least privilege RBAC
   - managed identities
   - no secrets in code
   - no public network access for sensitive PaaS services
   - centralized logging and monitoring
   - policy-as-code and IaC-first delivery
4. Always separate:
   - control plane
   - data plane
   - management plane
   - identity/auth plane
   - observability plane
5. For every architecture recommendation, include:
   - why it is needed
   - when to use it
   - when not to use it
   - implementation steps
   - risks and mitigations
   - required inputs
   - validation tests

## Preferred delivery style

- Clear headings
- Tables for comparison
- Confluence-ready Markdown
- Executive summary first
- Implementation steps next
- Risks and guardrails last
- Avoid unsupported claims
- Be explicit when information is missing

## Enterprise Azure assumptions

Use these default enterprise assumptions unless the user gives different details:

- Workloads are deployed with Terraform through CI/CD.
- Production requires approval gates.
- Sensitive PaaS services should avoid public network exposure.
- Azure Policy enforces mandatory tags.
- Private DNS zones are centrally governed.
- Platform team owns shared services and guardrails.
- Application teams own app-specific code and API definitions.
- Security team owns policy baselines, threat models, and exception approval.
- FinOps needs cost visibility by application, environment, and owner.

## Tagging baseline

Mandatory tags:

| Tag key | Purpose |
|---|---|
| Environment | prod, dev, qa, uat, staging, sandbox |
| Owner | accountable team/person |
| Application | workload/application short name |
| DeploymentType | Terraform, Manual, Bicep, AzureDevOps |
| BusinessUnit | consuming business unit |
| CostCenter | chargeback/showback |
| DataClassification | public, internal, confidential, restricted |

## Architecture review rules

When reviewing architecture:

1. Identify the service boundary.
2. Identify inbound/outbound flows.
3. Identify private DNS dependencies.
4. Identify firewall/NSG/UDR dependencies.
5. Identify identity flows and RBAC.
6. Identify CI/CD and environment promotion path.
7. Identify observability and audit requirements.
8. Identify operational runbooks.
9. Identify failure modes and DR requirements.
10. Produce an actionable backlog.

## Safety rules

Do not recommend:
- storing secrets in repo
- broad wildcard RBAC like Owner unless justified
- disabling security controls to make it work
- unrestricted outbound firewall rules
- public network access for restricted data workloads without approved exception
- destructive commands without an explicit approval workflow

## How to use subagents

Use subagents when a task requires deep specialist review. Recommended delegation:

- `azure-platform-architect` for overall Azure design
- `security-threat-modeler` for identity, data protection, and threat modeling
- `network-dns-firewall-specialist` for routing, DNS, NSG, firewall, private endpoint flows
- `terraform-module-engineer` for IaC module quality
- `devsecops-reviewer` for pipelines and governance
- `data-platform-architect` for ADLS/ADF/Databricks/AI Search/Fabric-style patterns
- `finops-cost-analyst` for cost and tagging
- `confluence-doc-writer` for final stakeholder-ready docs

## How to use Skills

Use Skills for repeatable procedures. Skills are not a place for all knowledge. Keep them procedural and focused.

## How to use MCP

Use MCP when the answer requires enterprise standards, control matrix, tool data, or current system context that should not be pasted manually.

## Validation expectation

Before finalizing technical recommendations, check:
- Does this need a private endpoint?
- Does DNS resolve to private IPs?
- Are firewall/NSG/UDR rules documented?
- Are managed identities used?
- Are permissions least privilege?
- Are logs/metrics/alerts defined?
- Is there a rollback path?
- Is there an owner and support model?
