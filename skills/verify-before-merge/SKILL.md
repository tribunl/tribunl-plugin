---
name: verify-before-merge
description: Use after an agent claims work is done and before merging, shipping, or marking a task complete. Never self-certify. Get an independent Tribunl verdict against a locked checklist.
---

# Verify before merge

Trigger: an agent, including you, says the work is done and the next step is merge, ship, deploy, or close the task.

1. Restate the locked checklist or brief requirements exactly as agreed before the work started. If none exists, write one from the brief before looking at the result, and say so.
2. Call `list_rubrics` to pick a published rubric when one fits, or submit the checklist with the deliverable to `evaluate`.
3. Read every failed check. Fix material failures and re-judge. Do not argue with a reject by rewording the deliverable summary; change the work.
4. Fairness: harmless style, formatting, or a minor typo with clear meaning does not block merge. A syntax error that breaks execution, a failed explicit format requirement, or a wrong figure, date, name, or negation does.
5. In CI, the GitHub Action tribunl/tribunl-action v1.1.0 exposes a releasable output with the same rule: true only on final signed complete.
6. Never mark work complete on your own say-so when a verdict was requested and came back reject, unsigned, or unknown. Unknown means hold.

Docs: https://thetribunl.com/docs/
