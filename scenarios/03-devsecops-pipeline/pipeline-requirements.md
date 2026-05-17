# Enterprise Pipeline Requirements

- Use workload identity federation, not long-lived secrets.
- Run terraform fmt/validate/plan before apply.
- Publish plan as artifact.
- Require approval before production apply.
- Run IaC security scan.
- Enforce tags and naming.
- Store logs and evidence.
- Never apply directly from feature branch.
