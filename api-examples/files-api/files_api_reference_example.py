"""
Files API starter example.

Use case:
- Upload architecture standards once.
- Reference the file in later API calls instead of repeatedly sending the full content.

Install:
  pip install anthropic

Environment:
  export ANTHROPIC_API_KEY="..."

Run:
  python files_api_reference_example.py
"""
import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# Example only: replace with your local enterprise standards PDF/MD path.
file_path = "enterprise-standards.md"

uploaded = client.beta.files.upload(
    file=open(file_path, "rb")
)

print("Uploaded file id:", uploaded.id)

response = client.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=1500,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "document",
                    "source": {
                        "type": "file",
                        "file_id": uploaded.id
                    }
                },
                {
                    "type": "text",
                    "text": "Summarize this enterprise standard as an architecture review checklist."
                }
            ]
        }
    ]
)

print(response.content[0].text)
