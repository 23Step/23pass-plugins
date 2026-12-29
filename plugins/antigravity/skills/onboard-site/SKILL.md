---
name: onboard-site
description: End-to-end zero-DNS onboarding for a Site Guard website on 23Pass — inspect repo routes, discover public links, configure selective route protection (including 4FA hardware key, Global Biometric/Country/Email filters, age checks & Action Guard) in Monitor Mode, and install the official Route Guard, Proxy Sidecar, or Action Guard SDK via package manager.
---

# Onboard a Website to 23Pass

Use this skill when the user wants to protect a website, app, API, or subdomain with 23Pass Site Guard (zero DNS changes required).

## Workflow

1. **Verify workspace context** with `whoami` and `list_sites` so you know the organization's plan limits and whether the hostname is already onboarded.
2. **Inspect the user's codebase (when available)** to discover:
   - High-value routes to protect selectively (e.g. `/admin/*`, `/portal/*`, `/checkout/*`, `POST /api/*`, `/apply`).
   - Machine-to-machine or public paths that **must** stay in `bypass_paths` (e.g. `/api/webhooks/*`, `/health`, `/robots.txt`, `/.well-known/*`).
   - Language, framework, and package manager (`npm`/`pnpm`/`yarn`/`bun`, `pip`/`uv`, `composer`, `go`, `bundle`, `dotnet`, `maven`/`gradle`, WordPress, iOS/Android, or NGINX/Traefik/Caddy/Envoy reverse proxy for `23pass-authd`).
3. **Run read-only site discovery** via `precheck_domain(hostname, discover_site=true)` to inspect public links and suggested routes.
4. **Create the site safely in Monitor Mode** using `create_site`:
   - Start with `mode: "monitor"` (which defaults `fail_open: true` for zero-risk onboarding until Enforce) so zero live traffic is disrupted while the SDK and route rules are validated.
   - Prefer `route_strategy: "protect_listed"` with explicit `protected_routes` and method-aware `unauth_action` (`"auto"`, `"redirect"` for GET pages, `"json_401"` for POST/XHR APIs), and toggle `action_guard_enabled` when also using Action Guard on forms/actions.
   - Use `gate_policy: "foreign_only"` for Australian residential fast-path, or `"all_traffic"` (**Strict Mode**) on high-value staff/admin portals (per-route overrides supported).
   - Choose `min_identity_strength` (`"lite"` SMS/Bank, `"standard"` +ID & 3D Selfie, or `"strong"` 3-factor SMS + APRA Bank + ID on Business+), optional `allow_biometric` / `biometric_only` (Global Biometric ID + 3D Selfie mode), separate Document (`allowed_countries`) & Physical IP (`allowed_physical_countries`) Country Filters, Email Filters, optional `require_hardware_key: true` (FIDO2 / AAL3 / 4FA) site-wide or per-route, optional `min_age` + `age_require_id` (18+ / custom age gates with zero stored DOBs), and `session_ttl_days` (default `30` days with instant geo-jump revocation, or `0` for action-only browser-session step-up).
   - Set a tenant-owned `fallback_url` and `fallback_label` when the user has a customer support or existing-account fallback channel.
5. **Install the official SDK or Proxy Sidecar**:
   - Call `get_sdk_quickstart(hostname, language=<detected>)` and follow `integrate-23pass-sdk` to install via the project's package manager (or `23pass-authd` container) and configure `PASS23_SITE_KEY` + `PASS23_SECRET_KEY` via environment variables.
   - If the user also wants passwordless `"Continue with 23Pass"` user authentication for this site, link a bundled A$0 **23Pass Login** app via `create_oidc_client(tenant_id=..., provider_preset="pass23_login")` and follow `integrate-23pass-login`.
6. **Verify live wiring after deploy**:
   - Call `check_site_integration(hostname)` to confirm passive SDK telemetry (`GET /api/v1/policy`, `GET /api/v1/sdk/check`, `POST /api/v1/verify`) and run the HMAC-SHA256 signed probe on `GET /__23pass/callback` (works even in Monitor Mode).
7. **Before cutting over to `enforce`**: run `check_site_integration(hostname)` and `get_monitor_summary(hostname)` and confirm with the user before calling `update_site(hostname, mode="enforce")` (which automatically transitions default `fail_open` to `false` unless explicitly opted in).

## Safety

- Always start new production hostnames in `monitor` mode unless the user explicitly asks for immediate `enforce`.
- Never put payment/SaaS webhook endpoints in `protected_routes` without confirming — include them in `bypass_paths`.
- Never commit literal `PASS23_SECRET_KEY` (`sk_live_...`) values into source files.
