---
name: pay-on-complete
description: Use before paying a seller, releasing escrow on any rail, or capturing a payment authorization for delivered work. Lock the checklist first, get an independent Tribunl verdict, release only on final signed complete.
---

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
