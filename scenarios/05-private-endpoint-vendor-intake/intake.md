# Vendor Private Endpoint Intake

Vendor: Example Financial Data Provider
Vendor service: Private Link Service
Service alias/resource ID: pending
Required ports: 443, 8081, 8082
Consumer VNet: shared-services-vnet
Consumer subnet: snet-private-endpoints
Application VNet: app-spoke-vnet
DNS zone: privatelink.example.vendor.com
Traffic source: app subnet and self-hosted integration runtime subnet

Open questions:
- Vendor approval process
- DR endpoint
- FQDN list
- Whether TLS SNI is required
- Expected source IP allowlist
