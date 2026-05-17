# Incident Notes

Issue: App service cannot access Key Vault secret after network hardening.
Recent change: Key Vault public network access disabled and private endpoint added.
Symptoms:
- HTTP 403 from app logs.
- DNS sometimes resolves vault.azure.net to public IP from app subnet.
- Private DNS zone linked to hub, but app spoke link is unclear.
Need: create runbook and change advisory package.
