---
name: setup-23pass
description: Verify 23Pass MCP OAuth 2.1 connectivity, inspect the signed-in workspace, plan tier, and scopes, and guide initial authentication or SDK setup.
---

# Setup & Verify 23Pass MCP

Use this skill when the user asks to connect, verify, or troubleshoot their 23Pass MCP integration, or wants an overview of their 23Pass workspace.

## Workflow

1. **Check authentication & workspace identity** by calling `whoami`.
   - If the MCP call fails with `401 Unauthorized`, instruct the user to trigger OAuth 2.1 login in their harness (click **Sign in / Authenticate** or run `/mcp auth 23pass`) and sign in with their Google Workspace or Microsoft Entra ID 23Pass Dashboard account.
2. **Summarize workspace readiness** by calling `get_workspace_stats` and `list_sites`.
   - Report the organization name, plan tier (`free`, `pro`, `business`, `agency`, `enterprise`), active sites count, monthly fresh verification usage vs. allowance, and granted OAuth scopes.
   - Note any sites in `monitor` mode that are ready for review before switching to `enforce`.
3. **Route to the right next step**:
   - Onboarding a new website or subdomain → use the `onboard-site` skill.
   - Installing Route Guard middleware or Action Widget + `/api/v1/verify` → use the `integrate-23pass-sdk` skill.
   - Auditing Monitor Mode digests before switching to `enforce` → use the `audit-route-protection` skill.
   - Questions on Australian Privacy Principles (APP), PQC ML-DSA-87, pricing/MAVUs, or debugging 302/401 responses → use the `23pass-support` skill.

## Safety

- Never print, log, or commit `p23o_`, `p23or_`, `p23oc_` OAuth tokens or raw `sk_live_...` (`PASS23_SECRET_KEY`) values into source control.
- Revoke compromised or stale MCP OAuth sessions via the 23Pass Dashboard (`DELETE /api/admin/oauth/sessions/:familyId`).
