.PHONY: validate hook-demo mcp-build mcp-start

validate:
	python3 scripts/validate_lab.py

hook-demo:
	python3 .claude/hooks/guard_bash.py <<'JSON'
	{"tool_name":"Bash","tool_input":{"command":"terraform destroy -auto-approve"}}
	JSON

mcp-build:
	cd mcp/enterprise-standards-server && npm install && npm run build

mcp-start:
	cd mcp/enterprise-standards-server && npm start
