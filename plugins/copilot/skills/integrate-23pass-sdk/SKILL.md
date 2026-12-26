---
name: integrate-23pass-sdk
description: Install and wire official 23Pass Site Guard — Route Guard middleware (@23pass/node, pass23 Python, 23pass-guard WordPress, 23pass-authd reverse-proxy sidecar, PHP, Go, Ruby, .NET, Java, iOS/Android) or Action Guard (browser widget/SDK + POST /api/v1/verify) using the project package manager without committing secrets.
---

# Integrate 23Pass SDK (Site Guard: Zero-DNS Route Guard, Proxy Sidecar & Action Guard)

Use this skill when the user wants to integrate 23Pass website or API protection into a codebase—with zero DNS changes and zero reverse proxy cutover.

## Workflow

1. **Fetch site configuration and language quickstart**:
   - Call `get_site(hostname)` to verify the site exists and obtain its publishable `site_key` (`pk_live_...`), `route_strategy`, `protected_routes`, `require_hardware_key`, `min_age`, `session_ttl_days`, and `fail_open`.
   - Call `get_sdk_quickstart(hostname, language=<optional>)` to retrieve package-manager install commands and Route Guard / Action Guard / Proxy Sidecar / Mobile snippets for `node`, `nextjs`, `cloudflare`, `browser`, `python`, `php`, `wordpress`, `go`, `ruby`, `dotnet`, `java`, `ios`, `android`, `proxy`, or `rest`.
2. **Install via the project's native package manager**:
   - **Node.js / Next.js / Cloudflare Workers & Pages (`@23pass/node` >= 2.5.0):** `npm install @23pass/node` (or `pnpm`/`yarn`/`bun`), plus `@23pass/js` (`>= 2.3.0`) for browser apps. Use `createCloudflareWorkerHandler` / `createCloudflarePagesMiddleware` for customer-owned Workers & Pages Functions (`wrangler secret put PASS23_SECRET_KEY`).
   - **Python (FastAPI / Starlette / Flask / Django — `pass23` >= 2.4.0):** `pip install pass23` (or `uv add pass23` / `poetry add pass23`).
   - **WordPress / WooCommerce (`23pass-guard` >= 2.4.0):** Download `23pass-wordpress.zip` from `https://github.com/23Step/23pass-wordpress/releases` (or Dashboard Quick Start) and install via WP Admin or WP-CLI (`wp plugin install https://github.com/23Step/23pass-wordpress/releases/latest/download/23pass-wordpress.zip --activate`).
   - **Zero-code reverse-proxy sidecar (`23pass-authd` >= 2.5.0):** Run `ghcr.io/23step/23pass-authd:latest` or `npx @23pass/authd` (from `23Step/23pass-authd`) beside NGINX (`auth_request` via `/_23pass_auth_nginx` with `PASS23_PROXY_TYPE=nginx` and `PASS23_LOCK_PROXY_MODE=true`), Traefik (`forwardAuth` on `/check`), Caddy (`forward_auth`), or Envoy/Istio (`ext_authz` with `path_prefix: /check` hitting `/check/*`) on port `2323`, forwarding `/__23pass/callback` directly to the sidecar and wiring `/readyz` for readiness probes.
   - **Native Mobile:** Use `ASWebAuthenticationSession` (`prefersEphemeralWebBrowserSession = false`) on iOS and Chrome Custom Tabs on Android — **never** an embedded WebView — keeping `PASS23_SECRET_KEY` strictly on the backend.
   - **Go / Ruby / .NET / Java:** Use the stack snippets returned by `get_sdk_quickstart`.
3. **Wire Route Guard or Action Guard cleanly**:
   - **Route Guard (Recommended):** Mount middleware once at app root so routes, composable FIDO2 Hardware Key (4FA / AAL3) requirements, age checks (`18+` / custom + `+ID`), and 1-time admin break-glass links stay managed live from the 23Pass Dashboard (`GET /api/v1/policy` with `ETag`, stale-forever on outage). Callbacks verify offline via `ML-DSA-87` JWKS (`requirePqc` supported) and seal local 256-bit `v2pqc.` `AES-256-GCM` cookies verified in `<0.1 ms` (plus `X-23Pass-Token` / `Authorization: Bearer` header tokens for non-browser APIs, `0`-day action-only step-up cookies, edge `X-23Pass-CF-AU-VPN` detection, optional `failClosedOnGeoLookupError`, and instant geo-jump / AU-VPN / profile-clear revocation).
   - **Action Guard (Browser Widget + Verify API):** Add `<script src="https://auth.23pass.com/sdk.js" async defer>` (or `@23pass/js`) on login/signup/checkout forms, then verify submitted tokens server-side via `POST https://auth.23pass.com/api/v1/verify` with `Authorization: Bearer ${PASS23_SECRET_KEY}` (or `verifyPass23Token()` / `verify_token()`).
4. **Keep secrets strictly out of git**:
   - Document `PASS23_SITE_KEY=<pk_live_...>`, `PASS23_AUTH_ORIGIN=https://auth.23pass.com`, and `PASS23_SECRET_KEY=` (empty placeholder) in `.env.example`.
   - Instruct the user to copy `PASS23_SECRET_KEY` from the Dashboard **Quick Start** tab into their secret manager or deployment env vars.
5. **Add automated tests & verify live wiring**:
   - Verify unverified requests receive `302` / `401`, valid tokens pass once, and replayed one-time tokens are rejected.
   - Ensure `/__23pass/callback` is reachable through your framework router/matcher (e.g. Next.js `config.matcher`).
   - Once deployed, call `check_site_integration(hostname)` (or open `/admin?tab=status`) to verify policy sync telemetry and the HMAC-SHA256 signed probe proof.

## Safety

- NEVER hardcode or commit a literal `sk_live_...` (`PASS23_SECRET_KEY`) in source code, Terraform, Dockerfiles, or mobile app binaries.
- Never trust client-supplied verification flags without validating the local `AES-256-GCM` cookie (Route Guard) or calling `POST https://auth.23pass.com/api/v1/verify` (Action Guard).
