# Install Tribunl MCP in Cline

Add this server to Cline MCP settings. No local install, no API key paste.

```json
{
  "mcpServers": {
    "tribunl": {
      "type": "streamableHttp",
      "url": "https://a2a.thetribunl.com/mcp",
      "disabled": false,
      "alwaysAllow": ["precedent_search", "reputation", "verify_verdict", "status", "verify", "list_rubrics"]
    }
  }
}
```

Free tools work signed out. Evaluate signed out returns the exact-price x402 challenge and a task token. Evaluate signed in uses website sign-in and approval for account trials. Trials never cover B2B, author checklists, or keyless verdicts. Verify install by asking Cline to call the status tool, then precedent_search with outcome reject.
