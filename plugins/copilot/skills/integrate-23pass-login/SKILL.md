---
name: integrate-23pass-login
description: Create and integrate 23Pass Login ("Continue with 23Pass" passwordless OIDC + PKCE sign-in, optional email scope, Global Biometric passports, Country & Email Filters, 4FA hardware key step-up & org branding) and Native OIDC 3FA Provider apps across Auth.js/NextAuth, @23pass/node, @23pass/js, pass23 Python, WordPress, and enterprise IdPs (Entra ID EAM, Okta, Auth0, Cognito, Clerk, Cloudflare Access, Tailscale, Keycloak).
---

# Integrate 23Pass Login ("Continue with 23Pass") & OIDC 3FA

Use this skill when the user wants to add passwordless Australian or global biometric user sign-in (**23Pass Login**) or account-bound **OIDC 3FA / 4FA** to a web, SaaS, mobile, or workforce application.

## Workflow

1. **Inspect existing apps & workspace plan**:
   - Call `whoami` and `list_oidc_clients()` to see existing 23Pass Login / OIDC apps, active plan tier, and live OIDC endpoints on `https://auth.23pass.com` (`/.well-known/openid-configuration`, `/oidc/authorize`, `/oidc/token`, `/oidc/userinfo`, `/.well-known/oidc-jwks.json`).
   - Check `list_sites()` if the app belongs to an already-protected website — linking `tenant_id` bundles the 23Pass Login / OIDC app at **A$0** extra.
2. **Create or update the 23Pass Login / OIDC app**:
   - Call `create_oidc_client(...)` or `update_oidc_client(...)` with:
     - `provider_preset: "pass23_login"` for `"Continue with 23Pass"` app login (or `entra_eam`, `okta`, `auth0`, `cognito`, `cloudflare_access`, `tailscale`, `clerk`, `keycloak`, `custom` for OIDC 3FA).
     - Exact allowed HTTPS (or localhost) `redirect_uris`.
     - `min_identity_strength`: `"lite"` (AU SMS/Bank), `"standard"` (+ID & 3D Selfie), or `"strong"` (3-factor SMS + APRA Bank + ID, Business+).
     - `require_hardware_key`: `true` to require a verified Physical Security Key (FIDO2 USB/NFC — AAL3 / 4FA).
     - Optional Global Biometric & policy filters: `allow_biometric` (global ICAO TD3 passports), `biometric_only`, `allowed_countries` (document issuing countries), `allowed_physical_countries` (physical IP countries), and `email_filter` (domain/disposable email rules).
     - Optional `brand_logo_url` (HTTPS logo URL) and `brand_message` for the hosted consent & verification screen.
     - `require_pkce: true` (mandatory `S256`).
     - `is_public_client: true` for browser SPAs or native mobile apps (no `client_secret`), or `false` for confidential server apps.
   - Note: for confidential apps, MCP intentionally redacts raw `client_secret` from transcripts. Direct the user to open `https://app.23pass.com.au/admin/login` (or `/admin/login?view=oidc_3fa`) and click **Rotate Secret** to copy `PASS23_CLIENT_SECRET` into their env vars / secret manager.
3. **Fetch stack-tailored snippets**:
   - Call `get_login_quickstart(client_id=<p23oidc_...>, stack=<nextauth|node|browser|python|wordpress|html|discovery>)`.
   - Use official SDK helpers where available:
     - **Node.js / Next.js / Express / Hono / Cloudflare Workers (`@23pass/node` >= 2.7.0):** `createPass23LoginRequest({ ..., scope: 'openid profile email pass23:assurance', requireHardwareKey })`, `exchangePass23LoginCode({ ..., requireHardwareKey })`, `verifyPass23LoginIdToken()` (cached classical `RS256` JWKS verification with key-rotation retry), and `fetchPass23LoginUserInfo()`.
     - **Browser / SPA (`@23pass/js` >= 2.5.0):** `create23PassLoginRequest({ ..., requireHardwareKey })` / `generate23PassPkcePair()`.
     - **Python (`pass23` >= 2.6.0):** `create_login_request(..., require_hardware_key=...)`, `exchange_login_code(..., require_hardware_key=...)`, and `fetch_login_userinfo()`.
     - **WordPress (`23pass-guard` >= 2.6.0):** `[pass23_login_button]` shortcode plus `pass23_generate_pkce_pair()`, `pass23_build_login_url()`, and `pass23_exchange_login_code()` (supports `require_hardware_key` and `email` scope).
     - **Auth.js / NextAuth v5 or standard OIDC libraries:** Point issuer to `https://auth.23pass.com`, enable `pkce`, `state`, and `nonce`, request `scope: "openid profile pass23:assurance"` (or add `email` for verified `email` / `email_verified` claims), pass `acr_values: "urn:23pass:strength:<lite|standard|strong>"` (append `:hwk` or use `urn:23pass:aal:3` for 4FA hardware key), and pass `prompt=login` when forcing fresh re-authentication.
4. **Verify claims & key users safely**:
   - Always verify CSRF `state` (constant-time comparison), OIDC `nonce`, `iss === "https://auth.23pass.com"`, `aud === client_id`, `kyc_verified === true`, `kyc_strength`, and (when required) `hardware_key_verified === true`. Strong bank-verified claims may also include `records_match_status` (Confirmation of Payee).
   - Key user accounts by the stable org-scoped privacy-preserving pairwise `sub` claim (`p23u_...`) — never require storing DOBs or raw ID documents.

## Safety

- NEVER hardcode or commit `PASS23_CLIENT_SECRET` into source control, client bundles, or mobile binaries.
- For SPAs and native mobile apps, always set `is_public_client: true` and enforce PKCE `S256` (and use system browsers — `ASWebAuthenticationSession` / Chrome Custom Tabs — never embedded WebViews).
- Confirm with the user before calling `delete_oidc_client` (requires exact `confirm_client_id`).
