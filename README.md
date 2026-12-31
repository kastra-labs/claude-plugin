# Kastra Claude plugin

Use Claude to inspect [Kastra](https://kastra.ai) governance, set up protected
Gateway servers and prepare tested policy drafts for dashboard review.
Inspection is read-only. Setup requires separate consent. The plugin also
guides account signup, local enforcement and optional Agent Builder access
in enabled SaaS pilot workspaces.

## Add Kastra to Claude (claude.ai)

**[Open Claude connectors](https://claude.ai/customize/connectors)**

Add a custom connection named Kastra using `https://api.kastra.ai/mcp/account`
with OAuth. Sign into Kastra and choose a
workspace for read-only governance. Admins and owners can also opt into policy
drafts and Gateway setup for one environment. Agent Builder has its own opt-in
in enabled SaaS pilot workspaces.

A shared Claude directory listing has not been verified. Different OAuth
connections need their own consent and agent permissions.

## Claude Code plugin

```
/plugin marketplace add kastra-labs/claude-plugin
/plugin install kastra@kastra
```

### What you get

**Read-only governance inspection** via the Kastra OAuth connector
(`https://api.kastra.ai/mcp/account`) — 13 read-only governance tools covering
policies, decisions, environments, the tamper-evident audit chain, kill-switch
incidents, API key metadata, and activity/rule stats. Servers that support
request history also offer `get_request_stages` as a 14th read-only tool.
The first time a governance tool
runs, Claude Code opens your browser to authorize once (OAuth 2.1 + PKCE, scope
`kastra.account.read`) — it never sees a pasted API key.

**Governance slash commands** (composed from the read-only tools):

| Command | What it does |
|---|---|
| `/kastra:governance-status` | Snapshot: decision volume, deny rate, latency, active incidents, per-environment enforcement/shadow state |
| `/kastra:policy-check` | Active policy for an environment, which rules are firing, and recent governance changes |
| `/kastra:decision-audit` | Search decision history and explain denials ("why was I blocked?") |
| `/kastra:verify-audit` | Check recent audit links and report how many were verified or are still pending |

For a read-only check, choose `staging` as the OAuth default in a synthetic workspace with another environment. Run `/kastra:governance-status` and check that activity covers staging while incidents cover the workspace. Try `/kastra:decision-audit Show the five latest denied requests in staging`. A request with two audit stages should appear once when request view is available. Run `/kastra:verify-audit`; zero checked links is not a successful verification. None of these checks needs setup consent.

**Onboarding tools** (`kastra_start_signup`, `kastra_signup_status`) start a
signup handoff and check its status. Open the link yourself to finish signup
and confirm your email. The tools do not create an account or send email.

**`/kastra:edge-install` skill** — guides setup of the *local enforcement edge*
(`kastra-edge`) so your agent's tool calls are actually blocked/held against your
policies. See below.

### Set up Kastra with Claude Code

Version 0.3.0 adds four commands on the hosted `kastra` connection:

| Command | What it does |
|---|---|
| `/kastra:setup` | Choose the environment, check consent and coordinate the steps below |
| `/kastra:gateway-setup` | Register a protected server, guide provider sign-in, discover tools and check readiness |
| `/kastra:policy-builder` | Draft rules or access grants, simulate synthetic requests and submit passing changes for review |
| `/kastra:policy-review` | Check a submission from this connection or withdraw it on explicit request |

Try `/kastra:setup In staging, connect our new ticket server. Propose write access for me alone to create_ticket with a Hold for human approval. Test both together with a fictional ticket and send the passing draft for review.`

Reconnect as a current admin or owner and select **Allow policy drafts** or
**Allow Gateway setup** in browser consent. Select both to propose Gateway access.
Existing authorizations gain no rights. Use the exact environment name. If the
tools are missing, refresh Claude's catalog and check plan and server availability.
Review any saved wildcard tool permissions before enabling setup.

Registration saves a protected server, but grants no access. Use a public HTTPS
origin or standard `/mcp` endpoint and OAuth or no authentication. Open the
Kastra link to sign in for discovery. Configure API keys or custom paths in
Kastra, never in chat. Discovery contacts the provider without invoking its tools.

For a new tool, a Hold alone cannot be tested without a grant. Claude gets
`server_id` from `list_gateway_servers`, then `tool_id`, `contract_hash` and
`catalog_version` from `list_gateway_tools` for that server. It uses your
`membership_id` from `get_policy_setup` in both the proposed grant and test.

The assistant tests deterministic rules and each proposed tool grant using
fictional inputs. Classifiers, content scanning and quotas stay in Policy Builder.
Passing submissions appear in the dashboard. Follow the returned review link to
inspect the JSON comparison, risk indicators and test results. Only people in
the dashboard can publish policies and approve Holds. New Holds deny on timeout.

### Improve agents you choose

Builder is a SaaS private pilot, disabled by default and unavailable on the
enterprise appliance. In enabled workspaces, owners and administrators check
**Allow Agent Builder access** during consent (off by default),
then choose agents in **Connections → AI assistants**. Leaving it unchecked keeps
Builder off independently of setup permissions. Every agent starts hidden.
Preview the exact shared fields and choose read, proposal and simulation access.
Credentials stay private. Selected run evidence and detailed simulation results
require explicit release in Kastra.

| Tool | Purpose |
|---|---|
| `list_authoring_agents` | List agents enabled for this connection |
| `get_agent_authoring_context` | Read the latest permitted saved draft |
| `create_agent_proposal` | Propose changes for review in Kastra |
| `get_agent_proposal` | Read proposal status and its review link |
| `compare_agent_proposal` | Run permitted paid simulations within configured limits |
| `get_agent_comparison` | Read simulation status and released results |

After accepting or editing a draft, ask Claude to read its latest context again.
The simulation allowance starts at zero and never resets on reconnect. Simulations
never execute connected tools. Agent creation, Builder permissions, acceptance,
publication and live actions remain in Kastra. Disable Builder access to retain
governance reads; disconnect Kastra to revoke both. Restoring an administrator role
does not restore a revoked Builder delegation.

### Schedule proposals — coming soon

The same connection will support `get_agent_schedule_context`,
`create_agent_schedule_proposal` and `get_agent_schedule_proposal` in enabled
SaaS pilot workspaces. Enable **Share schedules and allow schedule proposals**
for each agent in Kastra; it is off by default. Review the schedule names,
timing and request text, including future updates, before sharing them.

Read schedule context before proposing a one-time, hourly, daily or weekly
schedule. Use the exact published version and a named time zone; ask the user if
the zone is unclear. Missing access or a failed read does not mean no schedule
exists. For edits, preserve omitted or masked fields and the target revision.
Reuse an uncertain request ID only with its original arguments.

Return the Kastra review link. Saving leaves automation off; the assigned member
must consent and an administrator must turn it on. Accepted is not proof of
activation. Proposals expire after 24 hours; accepted schedules remain separate.
Scheduled runs use normal execution budgets, not the simulation allowance.
Execution accounts, credentials and run content stay private. Tool availability
depends on the deployed server and the host refreshing its catalog.

### Inspect vs. enforce

Inspection tools remain **read-only**. Setup can register servers and submit
drafts. Opt-in Builder access can propose changes and run permitted simulations.
To make Kastra actually *enforce* (block
or hold tool calls) on this machine, install the local edge — run
`/kastra:edge-install`, which picks the right command for your platform, or do it
by hand:

```bash
# macOS
brew install kastra-labs/tap/kastra-edge
```

```powershell
# Windows — all three lines; scoop has no inline-tap form, so
# `scoop install kastra-edge` alone fails with "couldn't find manifest"
scoop install git
scoop bucket add kastra https://github.com/kastra-labs/scoop-bucket
scoop install kastra-edge
```

On **Linux**, follow the [Edge installation guide](https://docs.kastra.ai/edge/install#linux) for the amd64 or arm64 bundle. Verify the unsigned archive against a trusted SHA-256 before extracting it. Install the four executables in a user-owned directory on `PATH`. Linux has no desktop installer.

On all three platforms, run `kastra-edge login`, then `kastra-edge install-claude`. Local enforcement runs as a Claude Code hook from the `kastra-edge` CLI.

### Companion release and MCP coexistence

Command availability depends on your installed Edge version. Run `kastra-edge help`
to see supported commands, and only use the removal commands below when they
appear in that help output. Each MCP operation has exactly one tool name
(`get_active_policy`, `list_policy_revisions`); a saved permission that still
names a pre-release tool must be updated.

Claude Code namespaces permissions by how you connect. For the installed
`kastra@kastra` plugin, the hosted `kastra` server uses
`mcp__plugin_kastra_kastra__*` (for example,
`mcp__plugin_kastra_kastra__get_active_policy`). A standalone MCP server
configured as `kastra` uses `mcp__kastra__*` instead. These patterns identify
the namespaces; grant only the tools you intend to allow.

Onboarding stays `kastra-onboarding` at `/mcp`; governance, setup and Builder
use `/mcp/account`. Local Edge uses `kastra-edge`, so both can coexist. Hook
governance and read-only MCP installation are separate:

```sh
kastra-edge install-mcp --target claude
kastra-edge uninstall-mcp --target claude --dry-run
kastra-edge uninstall-claude --dry-run
```

`install-mcp --target claude` moves a pre-release local entry named `kastra`
to `kastra-edge`. Update saved permissions **only for those local tools** from
`mcp__kastra__*` to `mcp__kastra-edge__*`. Leave hosted permissions unchanged.
Removal preserves hosted and unrelated entries. The two inspection surfaces
overlap in capabilities; select the intended server rather than invoking both
for the same operation.

`kastrahook` remains a supported executable name in release archives, Homebrew, Scoop, and desktop bundles. The plugin ID `kastra@kastra` is unchanged.

## Version & docs

**v0.3.0** adds optional setup alongside inspection, onboarding and Edge install.

Builder availability depends on the workspace and host. Marketplace packaging,
hosted connector listings and their review/publication are separate release steps.

For platform guides, see [Kastra documentation](https://kastra.ai/docs).

## License

The Kastra Claude plugin is available under the [MIT License](kastra/LICENSE).
