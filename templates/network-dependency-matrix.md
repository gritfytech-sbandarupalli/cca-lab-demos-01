# Network Dependency Matrix

## Flow table

| Source | Source subnet | Destination FQDN/IP | Port | Protocol | Path | Owner |
|---|---|---|---:|---|---|---|

## DNS table

| FQDN | Expected private IP | Zone | Linked VNets | Resolver path | Validation |
|---|---:|---|---|---|---|

## Firewall / NSG table

| Rule type | Source | Destination | Port | Action | Reason | Owner |
|---|---|---|---:|---|---|---|

## UDR table

| Subnet | Route | Next hop | Reason | Risk |
|---|---|---|---|---|

## Validation commands

```bash
nslookup <fqdn>
curl -v https://<fqdn>
az network private-endpoint show --ids <id>
```
