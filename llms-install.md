# Install Tribunl MCP in Cline

Add this server to Cline MCP settings. No local install, no API key paste. A plain A2A message with no deliverable gets a free capability answer with exact prices and routes, and no verdict is run.

MCP tool safety is live Dec 29, 2026: house checklist `tribunl/mcp-tool-safety@0.2`, $2, jobType `code`, name it as `checklistId`, keyless and hosted MCP from day one, trials never cover a named checklist. Nine checks: tool inventory and identity, minimal permission scope, destructive action gating, input validation and injection, secrets and credential handling, untrusted output handling, auth scopes and transport, audit logging and incident response, and evidence consistency. Wire or pay only on a final signed complete verdict. Tribunl checks submitted evidence; it does not connect to the server, does not call tools, and never holds funds or credentials. Secret names and scopes only, never values. Companion check pack `mcp-tool-safety` at `POST /checks/pack`, $0.02, five deterministic checks, the sixth pack. Judge v32 is live on both judge instances. Counts unchanged: 826 verdicts (513 complete, 313 reject), 37 epochs, roots published on Base mainnet through the Dec 27 epoch. House proofs stand: $8.00 keyless verdicts, $3.50 keyless appeal, $4.50 premium checklist, $2.00 hosted MCP keyless, all house proof only, not outside customers. Docs: https://thetribunl.com/docs/#mcp-tool-safety Ordering guidance: submit the actual tool manifest plus config or sample-call evidence, not a prose summary alone, or the evidence-consistency check fails by design. House proof Dec 29, 2026: a clean synthetic MCP tool set completed (job 9000000166), a deliberate unsafe tool set rejected (job 9000000167), and the companion mcp-tool-safety pack passed, $4.02 total paid keyless on Base mainnet, verdict replays returned 200 charged false. House proof only, not an outside customer. Version 0.2 defines permission scope (a token carries only granted scopes, destructive scope issued separately; a shared upstream credential passes only tenant-confined with tool scope checked before use), named operator (a named person, or a named on-call role with a stated owner or reachability path), and evidence forms (distinct artifact types supplied in the deliverable count as distinct, external sources not required). Version 0.1 is historical; its verdicts stand under its own hash.

Action concierge live Dec 29, 2026: https://thetribunl.com/concierge/ does the legwork for humans. Drop work, files, links, repo, or PR. Screenshots, PDFs, and Word, Excel, and PowerPoint files are read in your browser and shown for your approval before use. Concierge picks the checklist, runs deterministic preflight, fills the submission, shows exact price, and executes trial, checkout, or keyless route only after one explicit confirm. Tracking, receipt, webhook notify, reject fix list, appeal preparation, and framework wiring included. Firewall: concierge prepares and explains, judge alone decides, no verdict prediction, notes never evidence to the judge, same flat fee complete or reject, Tribunl never holds job funds. Bridge POST /concierge/prepare and related endpoints, free, deterministic. Trials never cover B2B or named checklists.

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
