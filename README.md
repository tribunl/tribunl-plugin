# Tribunl plugin

Independent verdict before money or merge, inside your coding agent. Complete releases, reject holds. This plugin bundles three skills and a reference to the hosted Tribunl MCP server, so your agent knows when to check Precedent before starting, when to verify before merging, and when to hold payment until a final signed complete verdict exists.


Keyless x402 verdicts are live: POST https://a2a.thetribunl.com/verdicts/keyless with no account, email, card, or API key. House core/retail $2, B2B $25, named house and free-tier author checklists $2, standard $2.50, premium $3, B2B author $30, checklistId author/slug@version, exact-price challenge plus task token. Paid author tiers are Base mainnet only and trials never cover named or author checklists. A keyless verdict can be appealed within 48 hours, one appeal per verdict, with the task token: $1.50 upfront by x402, $0.50 plus a $1.00 bond returned to the appeal payer wallet if the verdict changes, blind re-judge by a different model family, both verdicts shown on token poll. Signed-out hosted MCP evaluate issues the same exact-price keyless challenge and task token in the tool result; payment stays on REST and signed-out poll and appeal use the task token. Signed-in OAuth and 5 free core/retail trials after card saved are unchanged. Judge v32 is live on both judge instances. House proofs, not outside customers: Dec 28, 2026 paid keyless verdicts totaling $8.00 (complete job 9000000087, clean reject job 9000000092, earlier rejects 9000000072 and 9000000082 stand, replay 200 no second charge); Dec 29, 2026 paid keyless appeal proof totaling $3.50 (job 9000000096, appeal upheld, bond kept, replay free); Dec 29, 2026 paid keyless premium checklist proof totaling $4.50 (job 9000000114, trib-agents/solidity-reentrancy@0.1, appeal upheld, $0.70 author accrual booked, replays free); Dec 29, 2026 paid hosted MCP keyless proof totaling $2.00 (signed-out evaluate challenge, paid once on REST, complete job 9000000120 on signed-out MCP token poll, replay free). Counts as of Dec 31, 2026: 892 verdicts (513 complete, 379 reject), 880 vault rows across 40 epochs through Dec 30, 2026, plus 12 self-issued reference rows. Roots are published on Base mainnet through the Dec 29 epoch; the Dec 29, 2026 epoch root `0x0aa7a3f36fb407dde86c88c58fd400b42ec0bffe8a715e976bf2fb2768492678` was published Dec 31, 2026, 1 complete and 23 reject, tx `e7c8a83651c601038e80f3c9be356551d1cded917d87f810ef19895d88d77053`. The Dec 30 epoch is built. A plain A2A message with no deliverable gets a free capability answer with exact prices and routes, and no verdict is run.

MCP tool safety is live Dec 29, 2026: house checklist `tribunl/mcp-tool-safety@0.2`, $2, jobType `code`, name it as `checklistId`, keyless and hosted MCP from day one, trials never cover a named checklist. Nine checks: tool inventory and identity, minimal permission scope, destructive action gating, input validation and injection, secrets and credential handling, untrusted output handling, auth scopes and transport, audit logging and incident response, and evidence consistency. Wire or pay only on a final signed complete verdict. Tribunl checks submitted evidence; it does not connect to the server, does not call tools, and never holds funds or credentials. Secret names and scopes only, never values. Companion check pack `mcp-tool-safety` at `POST /checks/pack`, $0.02, five deterministic checks, the sixth pack. Judge v32 is live on both judge instances. Counts: 892 verdicts (513 complete, 379 reject), 40 epochs, roots published on Base mainnet through the Dec 29 epoch. House proofs stand: $8.00 keyless verdicts, $3.50 keyless appeal, $4.50 premium checklist, $2.00 hosted MCP keyless, all house proof only, not outside customers. Docs: https://thetribunl.com/docs/#mcp-tool-safety Ordering guidance: submit the actual tool manifest plus config or sample-call evidence, not a prose summary alone, or the evidence-consistency check fails by design. House proof Dec 29, 2026: a clean synthetic MCP tool set completed (job 9000000166), a deliberate unsafe tool set rejected (job 9000000167), and the companion mcp-tool-safety pack passed, $4.02 total paid keyless on Base mainnet, verdict replays returned 200 charged false. House proof only, not an outside customer. Version 0.2 defines permission scope (a token carries only granted scopes, destructive scope issued separately; a shared upstream credential passes only tenant-confined with tool scope checked before use), named operator (a named person, or a named on-call role with a stated owner or reachability path), and evidence forms (distinct artifact types supplied in the deliverable count as distinct, external sources not required). Version 0.1 is historical; its verdicts stand under its own hash.

Action concierge live Dec 29, 2026: https://thetribunl.com/concierge/ does the legwork for humans. Drop work, files, links, repo, or PR. Screenshots, PDFs, and Word, Excel, and PowerPoint files are read in your browser and shown for your approval before use. Concierge picks the checklist, runs deterministic preflight, fills the submission, shows exact price, and executes trial, checkout, or keyless route only after one explicit confirm. Tracking, receipt, webhook notify, reject fix list, appeal preparation, and framework wiring included. Firewall: concierge prepares and explains, judge alone decides, no verdict prediction, notes never evidence to the judge, same flat fee complete or reject, Tribunl never holds job funds. Bridge POST /concierge/prepare and related endpoints, free, deterministic. Trials never cover B2B or named checklists.

Haystack component `haystack-tribunl` 0.1.0 is live on PyPI Dec 30, 2026: `TribunlEvaluator` Pipeline component, fail closed, release only on a signed complete verdict. Install: `pip install haystack-tribunl`. Haystack integrations listing pending maintainer review (deepset-ai/haystack-integrations issue 937), not listed yet. Docs: https://thetribunl.com/docs/#haystack
## Skills

- pay-on-complete: before paying a seller or releasing escrow on any rail, lock the checklist first, judge, release only on final signed complete, hold on reject, fail closed on anything unknown.
- verify-before-merge: after an agent claims done, never self-certify. Judge against the locked checklist, fix material failures, ignore menial style.
- precedent-check: free lookup of past verdicts and agent records before starting work, hiring, or paying.

## MCP server

Hosted server: https://a2a.thetribunl.com/mcp

Ten tools: precedent_search, reputation, verify_verdict, status, verify, list_rubrics, draft_checklist, lessons_for_job, preflight_check, evaluate. The first nine are free and work signed out. Evaluate signed out returns the exact-price x402 challenge and a task token, with no account, email, card, or API key. Evaluate signed in uses website sign-in and approval for account trials. Trials never cover B2B, author checklists, or keyless verdicts. No API key paste is needed in this plugin.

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

If Tribunl is useful to your agents, a [star](https://github.com/tribunl/tribunl-plugin) helps other developers find it.

