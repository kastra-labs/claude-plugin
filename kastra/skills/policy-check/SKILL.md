---
description: Review the active Kastra governance policy for an environment — its deny rules, which rules are actually firing, and recent governance changes. Use when the user asks "what's my policy", "show prod policy", "which rules are active/firing", "what changed in governance recently", or wants to audit their Kastra policy configuration.
---

# Kastra policy check

Summarize the active Kastra governance policy for an environment using the
read-only `kastra` MCP tools (Kastra OAuth connector, provided by this plugin).
The first `kastra` tool call triggers a one-time browser authorization.

## Steps

1. Use the requested environment name within the authorized workspace. Resolve a UUID with `list_environments`. If the environment is unclear, ask or state that you are using the connection default. Inspection can span environments; setup is limited to the environment selected at consent.
2. Call `get_active_policy` for that environment → the full active policy document
   (deny rules, scoping, lifecycle metadata) and its revision number.
3. Call `get_rule_stats` for the same environment → per-rule decision and denial
   counts, so you can show which rules are actually firing vs. dormant.
4. For revision history, call `list_policy_revisions` with the active policy's ID. Hosted `list_policies` lists only the default environment. Never substitute a different environment's policy if the requested one has no active policy.
5. Call `list_audit_events` for recent workspace changes. Attribute a change to the requested environment only when the event identifies it.

## Output

- **Active policy** — name + revision, environment, and a readable list of deny
  rules (what each blocks/holds, effect, priority). Don't dump raw JSON; describe
  the rules.
- **Firing rules** — rank rules by denial count; call out rules with zero hits as
  candidates to review.
- **Recent changes** — a few most-recent audit events with who/what/when.

Close with one takeaway about the policy's health (e.g. "3 of 8 rules account for
all denials; 2 rules haven't fired in the window.").

## Notes

Keep inspection read-only. For a requested change use `/kastra:policy-builder`. If
the tools error on auth, tell the user to approve the browser authorization (or
sign up via `kastra_start_signup` if they have no account). Never fabricate rules.
