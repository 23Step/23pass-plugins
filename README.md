# 23Pass Official Agent Plugins & Skills (`23pass-plugins`)

Official pure-MCP extensions and agentic support skills for **[23Pass](https://23pass.com.au)** — the zero-DNS Australian identity SDK — across **Claude Code**, **GitHub Copilot CLI**, **Cursor**, **OpenAI Codex**, **Gemini CLI**, and **Antigravity**.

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
3. Sign in with your **Google Workspace** or **Microsoft Entra ID** 23Pass Dashboard account and approve the requested scopes (`sites:read`, `sites:write`, `dns:write`, `team:read`, `team:write`, `support:read`).
4. Short-lived 1-hour access tokens rotate automatically using 30-day refresh tokens with replay-family revocation. Revoke any connected agent session anytime via `DELETE /api/admin/oauth/sessions/:familyId` or the 23Pass Dashboard.

### Local Sandbox Testing

When running `npm run dev:sandbox` locally (`http://localhost:8788`), point your MCP client to `http://localhost:8788/mcp` — the OAuth 2.1 discovery endpoints (`/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server`) and inline local dev sign-in work out of the box.

## Included Agentic Support Skills

Synced identically across all 6 harnesses via [`shared/skills/`](shared/skills/):

- **`setup-23pass`** — Verify MCP OAuth 2.1 connectivity (`whoami`), inspect workspace plan/quotas, and guide sign-in or scope upgrades.
- **`onboard-site`** — Inspect a repository's routes, run live `precheck_domain` DNS/stack discovery, onboard a website in `monitor` mode with selective `protected_routes` and safe `bypass_paths`, and verify DNS/SSL readiness.
- **`integrate-23pass-sdk`** — Generate and wire `PASS23_SECRET_KEY` 23Pass SDK & `X-23Pass-Verified` identity middleware (Express, Next.js, WordPress, Nginx, AWS CloudFormation, Terraform ALB, Cloudflared) strictly using environment variables.
- **`audit-route-protection`** — Verify live SDK wiring (`check_site_integration`), review Monitor Mode impact digests (`get_monitor_summary`), audit logs (`query_audit_logs`), and route policies before safely cutting over to `enforce` mode.
- **`23pass-support`** — Grounded agentic support & troubleshooting backed by `search_23pass_docs`, `get_plans_and_pricing`, `get_site`, and `query_audit_logs` (architecture, AU ID + SMS + Passkey verification, APP privacy, PQC ML-DSA-87, pricing/MAVUs, and gateway diagnostics).

## Development & Validation

Sync shared skills and logos across all 6 bundles and validate every manifest:

```bash
python3 scripts/sync_and_validate.py --sync
python3 -W error -m unittest discover -s tests -v
```

## License

[MIT](LICENSE)
