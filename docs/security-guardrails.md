# Security Guardrails

## Guardrail layers

| Layer | Example |
|---|---|
| Permissions | deny `.env`, private keys, destructive commands |
| Hooks | block risky Bash commands |
| Skills | include secure defaults in workflows |
| Subagents | security reviewer checks the design |
| MCP | central control matrix prevents stale standards |
| CI/CD | scans and approval gates |
| Human approval | production changes require CAB/ARB |

## Minimum deny list

- `.env`
- private keys/certificates
- secret folders
- `terraform destroy`
- `rm -rf`
- `az group delete`
- `kubectl delete`
- piping remote scripts into shell

## Enterprise approval pattern

For production:
1. Plan only
2. Attach plan evidence
3. Security/platform review
4. CAB approval
5. Apply through pipeline
6. Validate
7. Capture evidence
