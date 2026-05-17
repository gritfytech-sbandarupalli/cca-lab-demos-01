# Secure RAG Architecture Brief

## Business need

Build an internal AI assistant for architecture, security, and cloud standards. Users should ask questions about approved standards and receive cited answers.

## Proposed services

- Azure AI Foundry project
- Azure OpenAI/Claude access through approved AI platform
- Azure AI Search
- ADLS Gen2 storage for policy documents
- Azure Key Vault
- Azure API Management
- Azure Monitor / Log Analytics

## Current idea

1. Documents are uploaded to ADLS Gen2.
2. A pipeline chunks and indexes content into Azure AI Search.
3. The assistant retrieves relevant chunks and sends them to the model.
4. APIM controls access from internal apps.
5. Logs are sent to Log Analytics.

## Constraints

- Restricted internal documents must not be exposed publicly.
- Private endpoint should be used where supported and practical.
- Managed identities preferred.
- All resources must have mandatory tags.
- CI/CD must deploy infrastructure through Terraform.
- Production requires approval.

## Unknowns

- Final identity model for end-user authorization.
- Whether document-level permissions must be preserved in search index.
- Target regions.
- DR requirement.
