# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in `23pass-plugins` (manifests, skills, rules, or MCP OAuth 2.1 configuration), please **do not** open a public GitHub issue.

Instead, report it privately via:
- **Email:** [security@23pass.com.au](mailto:security@23pass.com.au)
- **GitHub Private Vulnerability Reporting:** Use the **Security → Advisories → Report a vulnerability** button on this repository.

We aim to acknowledge reports within 24 hours and provide a remediation timeline within 72 hours.

## Security Model & Guardrails

- **Zero hooks & zero local binaries:** All 6 harness bundles (`claude`, `copilot`, `cursor`, `codex`, `gemini`, `antigravity`) are pure-MCP extensions connecting directly to `https://mcp.23pass.com.au/mcp` over Streamable HTTP with native OAuth 2.1 + PKCE (`S256`).
- **No static credentials:** Manifests never embed API keys, OAuth tokens, or static `Authorization` headers; CI (`scripts/sync_and_validate.py --check`) enforces zero hooks, production MCP URL pinning, and secret/dev-URL rejection across every file.
- **Revoking agent sessions:** Short-lived 1-hour access tokens rotate using 30-day refresh tokens with replay-family revocation and can be revoked anytime via the 23Pass Dashboard or `DELETE /api/admin/oauth/sessions/:familyId`.
