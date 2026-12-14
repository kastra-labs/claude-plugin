---
name: verify-audit
description: Checks recent Kastra audit links and reports the scope of verification. Use when the user asks to verify their audit chain or check audit integrity.
---

# Check the Kastra audit chain

Call the read-only `verify_audit_chain` tool on the `kastra` connector with no arguments. It checks a recent window in the default environment. Report `total_checked` and the sequence range when available. Report `pending_count` separately because those records are still waiting to join the chain.

- If the tool fails or returns incomplete data, explain what prevented verification. For authorization errors, ask the user to reconnect in the browser.
- If `state` is `broken` or `ok` is false, report the failure and first broken link if available. Recommend investigation.
- If `total_checked` is zero, say “No audit links were checked.” An empty window can return `state: intact` and `ok: true`.
- If `ok` is true, `state` is `intact` and `total_checked` is positive, say how many links passed. Limit the conclusion to those links. This is not certification of the full history.
