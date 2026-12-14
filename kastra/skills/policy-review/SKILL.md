---
name: policy-review
description: Checks a Kastra policy submission or withdraws a specific pending proposal on request. Use for a review link, publication status or withdrawal, not live rollback.
---

# Track a proposal

Use the original hosted `kastra` connection with **Allow policy drafts**, exact environment name and `publication_id`. Ask for a missing ID. A new authorization may not own the old submission. If it is inaccessible, refer the user to the dashboard instead of resubmitting.

1. Use `get_policy_publication` to report the actual status and revision if present. For `pending`, share `review_url` unchanged. The dashboard shows the comparison, risk indicators and tests. Don't infer those details from status alone.
2. Only when explicitly asked to withdraw that pending ID, call `withdraw_policy_proposal`. Report its returned status, since another reviewer may have acted. Withdrawal never rolls back a published revision.
3. Never publish policies or approve Holds through MCP, a browser or an API. Those decisions require a human in the dashboard.
