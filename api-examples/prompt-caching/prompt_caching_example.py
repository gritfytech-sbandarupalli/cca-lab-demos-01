"""
Prompt caching example for repeated enterprise architecture reviews.

Use case:
- You have a large enterprise standards document.
- You run many reviews against different projects.
- The standards are stable, but project inputs change.
- Cache the stable standards block and send only the changing project brief each time.

Install:
  pip install anthropic

Environment:
  export ANTHROPIC_API_KEY="..."

Run:
  python prompt_caching_example.py
"""
import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

ENTERPRISE_STANDARDS = """
Enterprise standards:
- Prefer private endpoints for restricted PaaS workloads.
- Use managed identities over secrets.
- Enforce mandatory tags.
- Enable diagnostics.
- Separate control plane, data plane, identity plane, and observability plane.
"""

PROJECT_BRIEF = """
Project: Secure RAG for internal policy documents.
Services: Azure AI Foundry, Azure AI Search, ADLS Gen2, Key Vault, APIM.
Need: review target architecture, risks, and implementation plan.
"""

response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=2000,
    system=[
        {
            "type": "text",
            "text": ENTERPRISE_STANDARDS,
            "cache_control": {"type": "ephemeral"}
        }
    ],
    messages=[
        {
            "role": "user",
            "content": f"Review this project brief against the standards:\n\n{PROJECT_BRIEF}"
        }
    ]
)

print(response.content[0].text)
