# mcp-guard-agent

Lightweight MCP security scanner for detecting prompt-injection patterns, sensitive secret hints, and dead GitHub repositories in `manifest.json` files.

## What It Checks
- **Prompt injection hints** (`ignore previous`, override instructions)
- **Sensitive secret exposure** (`.env`, `api_key`)
- **Missing or invalid GitHub repository links**

## How to Run
```bash
python agent.py manifest.json
