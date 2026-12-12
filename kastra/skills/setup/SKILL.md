---
name: setup
description: Guides hosted Kastra workspace setup. Use when the user wants to configure Kastra from scratch or combine Gateway onboarding with policy changes.
---

# Set up Kastra

Use the plugin's hosted `kastra` account connector. The `kastra-edge` device connection is for inspection. Never publish a policy or approve a Hold on the user's behalf, including via browser or API. Both require a human in the Kastra dashboard.

1. Establish the intended workspace, exact environment name and goal. If the user needs an account, offer `kastra_start_signup` on `kastra-onboarding` and let them finish signup in the browser. Never ask for credentials in chat.
2. Check which tools the host advertises. For setup, a current admin or owner must explicitly choose **Allow policy drafts**, **Allow Gateway setup**, or both for Gateway access proposals. Existing connections require fresh consent. If a required tool is missing, explain which permission to check and ask the user to reconnect and refresh the catalog. Don't switch environments to work around a refusal.
3. For server setup, follow `/kastra:gateway-setup` first. For rules or grants, follow `/kastra:policy-builder` using the discovered inventory. For an existing submission, use `/kastra:policy-review`. For inspection alone, use `/kastra:policy-check` without requesting setup permissions.
4. Distinguish registered servers from proposed permissions and published rules. Return the dashboard link for any pending review. New Holds deny on timeout.
