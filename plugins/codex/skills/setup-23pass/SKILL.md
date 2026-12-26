---
name: setup-23pass
description: Verify 23Pass MCP OAuth 2.1 connectivity, inspect the signed-in workspace, plan tier, protected Site Guard sites, 23Pass Identity sessions, and 23Pass Login / OIDC 3FA apps, and guide authentication or setup.
---

# Setup & Verify 23Pass MCP

Use this skill when the user asks to connect, verify, or troubleshoot their 23Pass MCP integration, or wants an overview of their 23Pass workspace.

## Workflow

1. **Check authentication & workspace identity** by calling `whoami`.
   - If the MCP call fails with `401 Unauthorized`, instruct the user to trigger OAuth 2.1 login in their harness (click **Sign in / Authenticate** or run `/mcp auth 23pass`) and sign in with **23Pass Login** (1-Tap Passkey / AU SMS) or their organization's Enterprise SSO (Google Workspace, Microsoft Entra ID, Okta, or SAML 2.0).
2. **Summarize workspace readiness** by calling `get_workspace_stats`, `list_sites`, `list_identity_sessions`, and `list_oidc_clients`.
   - Report the organization name, plan tier (`free`, `pro`, `business`, `agency`, `enterprise` — hybrid monthly onboarding pools with A$0 returning Passkey verifications, 5 free seats / unlimited paid seats, and 24/7 support on Business+), active Site Guard websites, active **23Pass Login** & **OIDC 3FA** apps, recent **23Pass Identity** sessions, and granted OAuth scopes.
   - Note any sites in `monitor` mode that are ready for review before switching to `enforce`.
3. **Route to the right next step**:
   - Adding programmable Australian or global biometric verification sessions & signed webhooks → use the `integrate-23pass-identity` skill.
   - Adding passwordless `"Continue with 23Pass"` sign-in or Native OIDC 3FA / 4FA to an app/IdP → use the `integrate-23pass-login` skill.
   - Onboarding a new website or subdomain (zero DNS changes) → use the `onboard-site` skill.
   - Installing Site Guard (Route Guard middleware, `23pass-authd` proxy sidecar, mobile system-browser flow, or Action Guard + `/api/v1/verify`) → use the `integrate-23pass-sdk` skill.
   - Auditing Monitor Mode digests before switching to `enforce` → use the `audit-route-protection` skill.
   - Questions on 23Pass Identity, Site Guard, Global Biometric Passports, Country/Email Filters, 23Pass Login, Connected Customer Orgs, standalone 23Verify™ / 23Vault™, Australian Privacy Principles (APP), age checks (18+), 4FA hardware keys, PQC `ML-DSA-87`, AUD pricing, or debugging 302/401 responses → use the `23pass-support` skill.

## Safety

- Never print, log, or commit `p23o_`, `p23or_`, `p23oc_` OAuth tokens, raw `sk_live_...` (`PASS23_SECRET_KEY`), `whsec_23p_...` (`PASS23_IDENTITY_WEBHOOK_SECRET`), or `PASS23_CLIENT_SECRET` values into source control.
- Revoke compromised or stale MCP OAuth sessions via the 23Pass Dashboard (`DELETE /api/admin/oauth/sessions/:familyId`).
