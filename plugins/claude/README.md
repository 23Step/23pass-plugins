# 23Pass Plugin for Claude Code

Connects Claude Code to `https://mcp.23pass.com.au/mcp` via Streamable HTTP and native MCP OAuth 2.1 (PKCE `S256`).

## Install

```text
/plugin marketplace add 23Step/23pass-plugins
/plugin install 23pass@23pass
```

Then run `/mcp auth 23pass` to sign in with **23Pass Login** (1-Tap Passkey / AU SMS) or your organization's Enterprise SSO (Google Workspace, Microsoft Entra ID, Okta, or SAML 2.0).
