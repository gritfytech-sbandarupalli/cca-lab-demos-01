# MCP in this lab

The local MCP server exposes enterprise standards and control matrix data to Claude.

Use this when you want Claude to fetch standards instead of pasting them into chat.

## Start

```bash
cd mcp/enterprise-standards-server
npm install
npm run build
npm start
```

## Claude Code

The project-level `.mcp.json` points Claude Code to the compiled server.

Inside Claude Code:

```text
/mcp
```

Approve the project server when prompted.

## Example prompt

```text
Use the enterprise-standards MCP server to fetch the private-endpoint baseline and compare it to scenarios/05-private-endpoint-vendor-intake/intake.md.
```
