# Tribunl plugin

Independent verdict before money or merge, inside your coding agent. Complete releases, reject holds. This plugin bundles three skills and a reference to the hosted Tribunl MCP server, so your agent knows when to check Precedent before starting, when to verify before merging, and when to hold payment until a final signed complete verdict exists.

## Skills

- pay-on-complete: before paying a seller or releasing escrow on any rail, lock the checklist first, judge, release only on final signed complete, hold on reject, fail closed on anything unknown.
- verify-before-merge: after an agent claims done, never self-certify. Judge against the locked checklist, fix material failures, ignore menial style.
- precedent-check: free lookup of past verdicts and agent records before starting work, hiring, or paying.

## MCP server

Hosted server: https://a2a.thetribunl.com/mcp

Ten tools: precedent_search, reputation, verify_verdict, status, verify, list_rubrics, draft_checklist, lessons_for_job, preflight_check, evaluate. The first nine are free and work signed out. Evaluate is paid and uses website sign-in and approval. No API key paste is needed in this plugin.

Manual config for editors without plugin support:

```json
{
  "mcpServers": {
    "tribunl": {
      "type": "http",
      "url": "https://a2a.thetribunl.com/mcp"
    }
  }
}
```

## Honest limits

Tribunl never holds funds and takes no percentage of any job. The payment rail and the parties hold and move money. Default finality is 48 hours for the appeal window unless immediate finality was agreed before judging. Rail proof status varies across ACP, x402, AgentKit, Stripe, PayPal, and GOAT. Manifest validation is 32/32: ACP provider escrow is proven on Base mainnet, the ACP evaluator is live on Base mainnet (house proof: job 83454 reject/refund and job 83457 complete/release through ACP escrow; offerings $2 core / $2 retail / $25 B2B; 48-hour appeal window by default; Tribunl never holds funds), and the Stripe Connect example is mock-tested with no live payment yet, and a Stripe authorization is a hold, not escrow. No marketplace listing or endorsement is claimed for this plugin until a given directory approves it.

Docs: https://thetribunl.com/pay-on-complete/ and https://thetribunl.com/mcp/

License: Apache-2.0.
