---
name: integrate-23pass-sdk
description: Install and wire the official 23Pass Route Guard middleware (@23pass/node, pass23 Python, PHP/WordPress, Go, Ruby, .NET, Java) or Action Widget + POST /api/v1/verify using the project package manager without committing secrets.
---

# Integrate 23Pass SDK (Zero-DNS Route Guard & Action Widget)

Use this skill when the user wants to integrate 23Pass into a website, web app, or API—with zero DNS changes and zero reverse proxy cutover.

## Workflow

1. **Fetch site configuration and language quickstart**:
   - Call `get_site(hostname)` to verify the site exists and obtain its publishable `site_key` (`pk_live_...`), `route_strategy`, `protected_routes`, `session_ttl_days`, and `fail_open`.
   - Call `get_sdk_quickstart(hostname, language=<optional>)` to retrieve package-manager install commands and Route Guard / Action Widget code snippets for Node.js, Next.js, Cloudflare Workers/Pages, Browser JS, Python, PHP, WordPress, Go, Ruby, .NET, Java, or REST/cURL.
2. **Install via the project's native package manager**:
   - Node.js / Next.js / Cloudflare Workers & Pages: `npm install @23pass/node` (or `pnpm`/`yarn`/`bun`), plus `@23pass/js` for browser apps. Use `createCloudflareWorkerHandler` / `createCloudflarePagesMiddleware` for customer-owned Workers & Pages Functions (`wrangler secret put PASS23_SECRET_KEY`).
   - Python: `pip install pass23` (or `uv add pass23` / `poetry add pass23`).
   - PHP: `composer require 23pass/pass23-php`; WordPress: pre-configured `.zip` plugin from Dashboard Quick Start or WP-CLI.
   - Go: `go get github.com/23pass/pass23-go`; Ruby: `bundle add pass23`; .NET: `dotnet add package Pass23.AspNetCore`; Java: Maven/Gradle.
3. **Wire Route Guard or Action Widget cleanly**:
   - **Route Guard (Drop-In Route Middleware — Recommended):** Mount the middleware once at app root so routes stay managed live from the 23Pass Dashboard (`GET /api/v1/policy` with `ETag`, stale-forever on outage). Callbacks verify offline via `ML-DSA-87` JWKS and seal local 30-day `AES-256-GCM` cookies verified in `<0.1 ms` (with instant geo-jump revocation on overseas/AU-VPN replay).
   - **Action Widget (Browser JS Widget + Verify API):** Add `<script src="https://auth.23pass.com.au/sdk.js" async defer>` (or `@23pass/js`) on login/signup/checkout forms, then verify submitted tokens server-side via `POST https://auth.23pass.com.au/api/v1/verify` with `Authorization: Bearer ${PASS23_SECRET_KEY}`.
4. **Keep secrets strictly out of git**:
   - Document `PASS23_SITE_KEY=<pk_live_...>` and `PASS23_SECRET_KEY=` (empty placeholder) in `.env.example`.
   - Instruct the user to copy `PASS23_SECRET_KEY` from the Dashboard **Quick Start** tab into their secret manager or deployment env vars.
5. **Add automated tests & verify live wiring**:
   - Verify unverified requests receive `302` / `401`, valid tokens pass once, and replayed one-time tokens are rejected.
   - Ensure `/__23pass/callback` is reachable through your framework router/matcher (e.g. Next.js `config.matcher`).
   - Once deployed, call `check_site_integration(hostname)` (or open the Dashboard **Status** tab at `/admin?tab=status`) to verify policy sync telemetry and the HMAC-SHA256 signed probe proof.

## Safety

- NEVER hardcode or commit a literal `sk_live_...` (`PASS23_SECRET_KEY`) in source code, Terraform, or Dockerfiles.
- Never trust client-supplied verification flags without validating the local `AES-256-GCM` cookie (Route Guard) or calling `POST /api/v1/verify` (Action Widget).
