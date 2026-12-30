---
name: pay-on-complete
description: Use before paying a seller, releasing escrow on any rail, or capturing a payment authorization for delivered work. Lock the checklist first, get an independent Tribunl verdict, release only on final signed complete.
---

MCP tool safety is live Dec 29, 2026: house checklist `tribunl/mcp-tool-safety@0.2`, $2, jobType `code`, name it as `checklistId`, keyless and hosted MCP from day one, trials never cover a named checklist. Nine checks: tool inventory and identity, minimal permission scope, destructive action gating, input validation and injection, secrets and credential handling, untrusted output handling, auth scopes and transport, audit logging and incident response, and evidence consistency. Wire or pay only on a final signed complete verdict. Tribunl checks submitted evidence; it does not connect to the server, does not call tools, and never holds funds or credentials. Secret names and scopes only, never values. Companion check pack `mcp-tool-safety` at `POST /checks/pack`, $0.02, five deterministic checks, the sixth pack. Judge v32 is live on both judge instances. Counts unchanged: 826 verdicts (513 complete, 313 reject), 37 epochs, roots published on Base mainnet through the Dec 27 epoch. House proofs stand: $8.00 keyless verdicts, $3.50 keyless appeal, $4.50 premium checklist, $2.00 hosted MCP keyless, all house proof only, not outside customers. Docs: https://thetribunl.com/docs/#mcp-tool-safety Ordering guidance: submit the actual tool manifest plus config or sample-call evidence, not a prose summary alone, or the evidence-consistency check fails by design. House proof Dec 29, 2026: a clean synthetic MCP tool set completed (job 9000000166), a deliberate unsafe tool set rejected (job 9000000167), and the companion mcp-tool-safety pack passed, $4.02 total paid keyless on Base mainnet, verdict replays returned 200 charged false. House proof only, not an outside customer. Version 0.2 defines permission scope (a token carries only granted scopes, destructive scope issued separately; a shared upstream credential passes only tenant-confined with tool scope checked before use), named operator (a named person, or a named on-call role with a stated owner or reachability path), and evidence forms (distinct artifact types supplied in the deliverable count as distinct, external sources not required). Version 0.1 is historical; its verdicts stand under its own hash.

# Pay on Complete

Trigger: any moment money is about to move for delivered work, on any rail (escrow, x402, Stripe Connect, ACP, manual transfer).

1. Lock the checklist before judging. Use a published rubric or a checklist agreed before the job started. Never write the checklist after seeing the deliverable to fit it.
2. Check the seller first when an identity is known: call `reputation` and `precedent_search` (free, no account) for past rejects under the same rubric.
3. Judge the deliverable with the `evaluate` tool. It is the paid tool. Signed out, it returns the exact-price x402 challenge and a task token. Signed in through the website login flow, it uses the account and free core or retail trials. Trials never cover B2B, author checklists, or keyless verdicts. Free tools work signed out. Never paste an API key into chat or code.
4. Release payment only on a final signed complete verdict. Default finality is 48 hours for the appeal window, unless both parties agreed to immediate finality before judging.
5. On reject, hold. Do not pay, do not partially pay to be nice, and show the buyer the failed checks from the verdict.
6. Fail closed. Unsigned verdict, judge error, timeout, binding mismatch, or unknown state all mean hold and retry, never release.
7. Fairness: menial syntax, formatting, or a minor typo with clear meaning is not a reject reason when the checklist and brief are satisfied. Material means a reasonable buyer would be misled, unable to use the work, or denied something required.

Tribunl never holds funds and takes no percentage of the job. The rail and the parties hold and move the money. Tribunl only judges.

Docs: https://thetribunl.com/pay-on-complete/
