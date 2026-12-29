---
name: audit-route-protection
description: Audit 23Pass Site Guard Monitor Mode impact digests, privacy-preserving audit logs, and selective route rules to tune bypass paths, Strict Mode, Biometric/Country/Email filters, age checks, 4FA hardware key requirements, and safely cut over from monitor to enforce mode.
---

# Audit Route Protection & Monitor Cutover

Use this skill when reviewing a protected site's traffic impact, tuning `protected_routes` or `bypass_paths`, investigating blocked/redirected requests, or preparing to switch from `monitor` to `enforce`.

## Workflow

1. **Progressive disclosure inspection**:
   - Call `get_site(hostname)` to review current `mode`, `route_strategy`, `action_guard_enabled`, `gate_policy` (`foreign_only` vs `all_traffic` Strict Mode), `min_identity_strength`, `allow_biometric`, `biometric_only`, `allowed_countries` (document/ID countries), `allowed_physical_countries` (physical IP countries), `require_hardware_key` (FIDO2 / AAL3 / 4FA), `min_age`, `age_require_id`, `protected_routes` (including per-route `require_hardware_key`, `allow_biometric`, `biometric_only`, `min_age`, Document/Physical Country & Email filters, and `required_scopes`), `bypass_paths`, `ip_allowlist`, `session_ttl_days`, `block_au_vpns`, `allow_verified_bots`, and `fail_open`.
   - Call `check_site_integration(hostname)` to inspect live SDK telemetry (`GET /api/v1/policy`, `GET /api/v1/sdk/check`, `POST /api/v1/verify`) and run the HMAC-SHA256 signed callback & route enforcement probe.
   - Call `get_monitor_summary(hostname)` to inspect Monitor Mode would-gate volume, top countries/ASNs, and cutover readiness.
   - Call `query_audit_logs(hostname, limit=50)` to inspect concrete recent decisions (`sdk_token_verified`, `sdk_domestic_fastpath`, `sdk_monitor_would_gate`, `enforce_redirect`, `enforce_json_401`, `monitor_would_gate`).
2. **Check for common misconfigurations**:
   - **Broken API/XHR redirects**: ensure `POST`/`PUT`/`DELETE` API routes use `unauth_action: "json_401"` (or `"auto"`) rather than `"redirect"`.
   - **Blocked webhooks or crawlers**: ensure webhook callbacks (`/api/webhooks/*`) and health probes (`/health`) are in `bypass_paths`, and `allow_verified_bots: true` is enabled on public-facing marketing sites.
   - **Over-broad gating**: verify whether `route_strategy: "protect_listed"` with targeted prefixes (`/admin/*`, `/portal/*`, `/checkout/*`) gives better UX than `protect_all`.
   - **Admin portal lock-down**: confirm sensitive `/admin/*` rules override `gate_policy: "all_traffic"` (**Strict Mode**), enable `require_hardware_key: true` for 4FA break-glass/treasury routes, and consider `session_ttl_days: 0` (action-only step-up) even when the site default is `"foreign_only"`.
   - **Fail-open cutover check**: Monitor Mode defaults `fail_open: true` for safe onboarding; switching to `enforce` defaults to fail-closed (`fail_open: false`) unless explicitly opted in.
   - **Path canonicalization note**: 23Pass SDKs normalize percent-encoding, `//`, `\`, `;` matrix parameters, and `/..` before route matching, so focus rules on canonical paths.
3. **Apply agreed updates**:
   - Present proposed rule changes and Monitor Mode risk summary to the user.
   - Apply approved updates via `update_site(...)` — connected Route Guard middleware and `23pass-authd` sidecars pick up the updated policy automatically via `GET /api/v1/policy` (`ETag`) within 60 seconds.

## Safety

- Never flip a live site from `monitor` to `enforce`, or delete a site via `delete_site`, without explicit user confirmation.
- Before calling `delete_site`, remind the user to remove Site Guard (Route Guard / Action Guard) from their codebase first so fail-closed middleware does not return HTTP 503 (`23pass_policy_unavailable`). `delete_site` requires exact `confirm_hostname` matching.
