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

Free tools work signed out. The paid evaluate tool uses website sign-in and approval when called. Verify install by asking Cline to call the status tool, then precedent_search with outcome reject.
