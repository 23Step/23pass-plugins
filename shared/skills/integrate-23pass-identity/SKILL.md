---
name: integrate-23pass-identity
description: Create, inspect, cancel, redact, and integrate 23Pass Identity (Stripe-Identity-style Australian & Global Biometric Verification Sessions API, Photo ID + 3D Selfie, Age 18+/custom checks, APRA Bank + ID Strong 3FA, 4FA hardware keys, Connected Customer Orgs, subject lock, blind-match PII sealing, and HMAC-SHA256 webhooks) using @23pass/node, @23pass/js, and pass23 Python.
---

# Integrate 23Pass Identity (Verification Sessions API & Webhooks)

Use this skill when the user wants to add programmable Australian or global biometric identity verification (**23Pass Identity**) to onboarding, marketplace seller checks, age assurance (`18+` / custom), Connected Customer Org KYB flows, or high-assurance account verification — with zero stored raw IDs under Australian Privacy Principle 9 (APP 9) and A$0 returning Passkey verifications.

## Workflow

1. **Inspect existing sessions, workspace plan & quickstart snippets**:
   - Call `whoami` and `list_identity_sessions(limit=20)` to inspect workspace plan entitlements (Free sandbox: 25 sessions/mo; paid plans include monthly onboarding pools with **A$0 returning Passkey verifications**), verification tier (`standard`, `kyb_verified`, `regulated_enterprise`), and recent Verification Sessions.
   - Use `get_identity_session(session_id)` to inspect one session's status, checks, and webhook delivery state (MCP automatically strips `disclosed_claims` and masked end-user PII hints from AI transcripts).
   - Use `cancel_identity_session(session_id)` to cancel an open session or `redact_identity_session(session_id, confirm_session_id=...)` to immediately purge ephemeral PII/metadata (requires explicit user confirmation).
   - Call `get_identity_quickstart(stack=<node|browser|python|curl>)` to fetch live, stack-tailored API and webhook verification snippets.
2. **Create a test or live Verification Session (optional via MCP)**:
   - Call `create_identity_session(...)` with:
     - `type`: `"document_selfie"` (Photo ID + 3D Selfie), `"age_check"` (ID-verified age with `min_age: 18` or `1–120`), `"bank_and_id"` (Strong 3FA: SMS + APRA Bank + Photo ID + Selfie, Business+), or `"australian_human"` (Lite AU SMS/Bank).
     - Optional `return_url` (HTTPS redirect after completion), `webhook_url` (public HTTPS endpoint for signed events), `client_reference_id`, `require_hardware_key` (4FA / FIDO2), `allow_biometric` / `biometric_only` (Global Biometric ID + 3D Selfie mode), `allowed_countries` (accepted document issuing countries), `allowed_physical_countries` (accepted physical IP location countries), `require_medicare`, `max_id_age_days`, `dvs_consent`, `disclosed_claims_ttl_minutes`, `required_scopes` (strictly scope-gates report metadata including `location:country`, `identity:country`, `email:match`), `expected_pairwise_sub` (subject lock ensuring returning Passkey matches an existing account), `on_behalf_of` (Connected Customer Org ID), `options.allow_returning_passkey` (default `true`; set `false` explicitly to force a fresh document check), `expires_in_minutes`, `metadata`, and blind-match verification fields (`expected_full_name`, `expected_mobile`, `expected_email`, `expected_bsb`, `expected_account_number` — sealed/hashed server-side).
3. **Wire backend session creation & signed webhook verification**:
   - **Node.js / TypeScript (`@23pass/node` >= 2.7.0):**
     - Call `createIdentitySession({ secretKey: process.env.PASS23_SECRET_KEY!, type, returnUrl, webhookUrl, clientReferenceId, expectedPairwiseSub, onBehalfOf })` on your backend (defaults to `https://app.23pass.com.au`; ships dual ESM + CommonJS builds).
     - For multi-tenant B2B platforms, manage Connected Customer Orgs and Enterprise SSO/SCIM via `createCustomerOrganization()`, `createCustomerSsoSetupLink()`, `rotateCustomerScimToken()`, and `configurePlatformWebhook()`.
     - Verify `X-23Pass-Signature` (`t=<unix>,v1=<hex>` HMAC-SHA256) on your raw unparsed webhook request body using `verify23PassWebhookSignature({ rawBody, signatureHeader, webhookSecret: process.env.PASS23_IDENTITY_WEBHOOK_SECRET! })` (also exported as `verifyPass23WebhookSignature` for standalone **23Verify™** `verify.*` webhooks), then `JSON.parse(rawBody)` when `verified.valid` is true (`event.type === "identity.session.verified"`).
     - Retrieve full Verification Reports (including any 15-minute ephemeral `disclosed_claims` for `kyb_verified`+ workspaces) via authenticated `getIdentitySession()`, or purge early via `redactIdentitySession()`.
   - **Python (`pass23` >= 2.6.0):**
     - Use `create_identity_session(...)`, `get_identity_session(...)`, `cancel_identity_session(...)`, `redact_identity_session(...)`, and unpack the tuple `ok, reason = verify_webhook_signature(raw_body, signature_header, webhook_secret)` before parsing `json.loads(raw_body)`.
   - **REST API (any language):**
     - `POST https://app.23pass.com.au/api/v1/identity/sessions` with `Authorization: Bearer $PASS23_SECRET_KEY` (`sk_live_...` — Verify/Vault scoped keys `sk_verify_...`/`sk_vault_...` are rejected).
4. **Launch the hosted or embedded modal verification flow**:
   - **Browser / SPA (`@23pass/js` >= 2.5.0):** Pass the backend-returned `{ sessionId: session.id, clientSecret: session.client_secret }` to `verifyIdentityWith23Pass({ sessionId, clientSecret })` (transmits `client_secret` via URL fragment `#client_secret=...`, opens a centered popup modal with origin/source checks, and falls back to full-page redirect if popups are blocked), or redirect directly to `session.url` (`https://auth.23pass.com/id/ids_...`).
   - Returning 23Pass users complete verification in 1 tap via Passkey reuse across the network (unless `options.allow_returning_passkey: false` is explicitly requested).

## Safety

- NEVER trust client-side browser modal completion alone — always confirm final session `status === "verified"` and `last_verification_report` via `GET /api/v1/identity/sessions/:id` or a cryptographically verified `X-23Pass-Signature` webhook.
- NEVER hardcode or commit `PASS23_SECRET_KEY` (`sk_live_...`) or `PASS23_IDENTITY_WEBHOOK_SECRET` (`whsec_23p_...`) into source control or browser bundles; only pass the per-session `client_secret` (`ids_secret_...`) to frontend code.
- Obtain your org's `whsec_23p_...` webhook secret from Dashboard → **23Pass Identity** (`https://app.23pass.com.au/admin/identity`) and store it in your secret manager.
- Confirm with the user before calling `redact_identity_session` (irreversible purge requiring exact `confirm_session_id`).
