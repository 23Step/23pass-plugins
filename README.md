# 23Pass Official Agent Plugins & Skills (`23pass-plugins`)

Official pure-MCP extensions and agentic support skills for **[23Pass](https://23pass.com.au)** — **23Pass Identity** (Stripe-Identity-style AU & Global Biometric Verification Sessions & Webhooks), **Site Guard** (zero-DNS Route Guard, Proxy Sidecar & Action Guard SDKs), **23Pass Login** (`"Continue with 23Pass"` OIDC + PKCE), **OIDC 3FA Provider**, **Connected Customer Orgs**, and companion **23Verify™** & **23Vault™** support — across **Claude Code**, **GitHub Copilot CLI**, **Cursor**, **OpenAI Codex**, **Gemini CLI**, and **Antigravity**.

This bundle ships zero lifecycle hooks and zero local binaries. Every supported coding agent connects directly over Streamable HTTP to `https://mcp.23pass.com.au/mcp` using **native MCP OAuth 2.1** (RFC 9728 Protected Resource Metadata, RFC 8414 Authorization Server Metadata on `https://app.23pass.com.au`, mandatory PKCE `S256`, RFC 8707 audience binding, Client ID Metadata Documents, and constrained RFC 7591 Dynamic Client Registration).

## Supported Harnesses (`23pass` — Pure MCP + Agentic Skills, Zero Hooks)

| Harness | Bundle Path | Root Catalog / Entry | Install Command |
| :--- | :--- | :--- | :--- |
| **Claude Code** | [`plugins/claude/`](plugins/claude/) | `.claude-plugin/marketplace.json` | `/plugin marketplace add 23Step/23pass-plugins` → `/plugin install 23pass@23pass` |
| **GitHub Copilot CLI** | [`plugins/copilot/`](plugins/copilot/) | `.github/plugin/marketplace.json` | `copilot plugin marketplace add 23Step/23pass-plugins` → `copilot plugin install 23pass@23pass` |
| **Cursor** | [`plugins/cursor/`](plugins/cursor/) | `.cursor-plugin/marketplace.json` | Add `23Step/23pass-plugins` as a marketplace → install `23pass` |
| **OpenAI Codex** | [`plugins/codex/`](plugins/codex/) | `.agents/plugins/marketplace.json` | `codex plugin marketplace add 23Step/23pass-plugins` → `codex plugin add 23pass@23pass` |
| **Gemini CLI** | [`plugins/gemini/`](plugins/gemini/) | `gemini-extension.json` (root) | `gemini extensions install https://github.com/23Step/23pass-plugins` |
| **Antigravity** | [`plugins/antigravity/`](plugins/antigravity/) | Self-contained bundle | `agy plugin install ./plugins/antigravity` or Agent Marketplace |

## Authentication (Native MCP OAuth 2.1)

1. Install the `23pass` plugin for your agent harness.
2. Click **Sign in / Authenticate** (or run `/mcp auth 23pass`).
3. Sign in with **23Pass Login** (1-Tap Passkey / AU SMS) or your organization's Enterprise SSO (Google Workspace, Microsoft Entra ID, Okta, or SAML 2.0) and approve the requested scopes (`sites:read`, `sites:write`, `team:read`, `team:write`, `support:read`).
4. Short-lived 1-hour access tokens rotate automatically using 30-day refresh tokens with replay-family revocation. Revoke any connected agent session anytime via `DELETE /api/admin/oauth/sessions/:familyId` or the 23Pass Dashboard.

### Local Sandbox Testing

When running `npm run dev:sandbox` locally (`http://localhost:8788`), point your MCP client to `http://localhost:8788/mcp` — the OAuth 2.1 discovery endpoints (`/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server`) and inline local dev sign-in work out of the box.

## Included Agentic Support Skills

Synced identically across all 6 harnesses via [`shared/skills/`](shared/skills/):

- **`setup-23pass`** — Verify MCP OAuth 2.1 connectivity (`whoami`), inspect workspace plan/sites/Identity/Login apps, and guide sign-in or scope upgrades.
- **`integrate-23pass-identity`** — Create, inspect, cancel, redact, and integrate **23Pass Identity** Verification Sessions (`list_identity_sessions`, `get_identity_session`, `create_identity_session`, `cancel_identity_session`, `redact_identity_session`, `get_identity_quickstart`) with hosted/modal AU Photo ID + 3D Selfie, Age 18+/custom checks, APRA Bank + ID Strong 3FA, 4FA hardware keys, blind-match PII sealing, signed `X-23Pass-Signature` (`HMAC-SHA256`) webhooks, and APP 9 zero-storage reports across `@23pass/node`, `@23pass/js`, and `pass23` Python.
- **`integrate-23pass-login`** — Create and integrate **23Pass Login** (`"Continue with 23Pass"` OIDC + PKCE `S256`, optional `email` scope, 4FA hardware key step-up & org branding) and **Native OIDC 3FA Provider** apps (`list_oidc_clients`, `create_oidc_client`, `update_oidc_client`, `get_login_quickstart`) across Auth.js/NextAuth, `@23pass/node`, `@23pass/js`, `pass23` Python, `23pass-guard` WordPress, and enterprise IdPs (Entra ID EAM, Okta, Auth0, Cognito, Clerk, Cloudflare Access, Tailscale, Keycloak).
- **`onboard-site`** — Inspect a repository's routes, run `precheck_domain` discovery, onboard a website in `monitor` mode with selective `protected_routes`, Strict Mode / AU Fast-Path, and safe `bypass_paths` (zero DNS changes), and install the official SDK.
- **`integrate-23pass-sdk`** — Install and wire official 23Pass **Site Guard** SDKs: Route Guard middleware (`@23pass/node`, `pass23`, `23pass-guard`), `23pass-authd` proxy sidecar (NGINX/Traefik/Caddy/Envoy), native iOS/Android system-browser flows, or Action Guard (`@23pass/js` / `auth.23pass.com/sdk.js` + `POST /api/v1/verify`) reading `PASS23_SECRET_KEY` strictly from environment variables.
- **`audit-route-protection`** — Verify live SDK wiring (`check_site_integration`), review Monitor Mode impact digests (`get_monitor_summary`), audit logs (`query_audit_logs`), and route policies before safely cutting over to `enforce` mode.
- **`23pass-support`** — Grounded agentic support & troubleshooting backed by `search_23pass_docs`, `get_plans_and_pricing`, `get_site`, `list_oidc_clients`, and `query_audit_logs` (Site Guard, 23Pass Identity, Global Biometric Passports, Country/Email Filters, 23Pass Login, OIDC 3FA, Connected Customer Orgs, standalone 23Verify™ & 23Vault™, age checks 18+, APP privacy, PQC `ML-DSA-87`, AUD hybrid onboarding pools, and live diagnostics).

## Official MCP Registry (`server.json`)

This repository includes an official [Model Context Protocol Registry](https://registry.modelcontextprotocol.io) manifest ([`server.json`](server.json)) under namespace `io.github.23Step/23pass`, advertising the remote Streamable HTTP endpoint `https://mcp.23pass.com.au/mcp` and linking to [23Pass](https://23pass.com.au/) and [Developer Docs](https://23pass.com.au/docs/).

To publish updates to the Official MCP Registry:

```bash
mcp-publisher validate
mcp-publisher login github
mcp-publisher publish
```

## Development & Validation

Sync shared skills and logos across all 6 bundles and validate every manifest:

```bash
python3 scripts/sync_and_validate.py --sync
python3 -W error -m unittest discover -s tests -v
```

## License

[MIT](LICENSE)
