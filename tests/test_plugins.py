import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Test23PassPlugins(unittest.TestCase):
    def test_sync_and_validate_check_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "sync_and_validate.py"), "--check"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 0, f"Validation failed:\n{proc.stdout}\n{proc.stderr}")
        self.assertIn("all 6 pure-MCP plugins (23pass) validated cleanly", proc.stdout)

    def test_all_seven_agentic_support_skills_present_everywhere(self) -> None:
        expected_skills = {
            "23pass-support",
            "audit-route-protection",
            "integrate-23pass-identity",
            "integrate-23pass-login",
            "integrate-23pass-sdk",
            "onboard-site",
            "setup-23pass",
        }
        targets = [
            ROOT / "shared" / "skills",
            ROOT / "skills",
            ROOT / "plugins" / "claude" / "skills",
            ROOT / "plugins" / "copilot" / "skills",
            ROOT / "plugins" / "cursor" / "skills",
            ROOT / "plugins" / "codex" / "skills",
            ROOT / "plugins" / "gemini" / "skills",
            ROOT / "plugins" / "antigravity" / "skills",
        ]
        for target in targets:
            found = {p.name for p in target.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()}
            self.assertEqual(found, expected_skills, f"Skill mismatch in {target}")

    def test_all_harnesses_target_production_oauth2_mcp_url(self) -> None:
        expected = "https://mcp.23pass.com.au/mcp"
        checks = [
            (ROOT / "plugins" / "claude" / ".mcp.json", ["mcpServers", "23pass", "url"]),
            (ROOT / "plugins" / "copilot" / "mcp.json", ["mcpServers", "23pass", "url"]),
            (ROOT / "plugins" / "cursor" / "mcp.json", ["mcpServers", "23pass", "url"]),
            (ROOT / "plugins" / "codex" / ".mcp.json", ["mcpServers", "23pass", "url"]),
            (ROOT / "plugins" / "antigravity" / "mcp_config.json", ["mcpServers", "23pass", "url"]),
            (ROOT / "plugins" / "gemini" / "gemini-extension.json", ["mcpServers", "23pass", "httpUrl"]),
            (ROOT / "gemini-extension.json", ["mcpServers", "23pass", "httpUrl"]),
        ]
        for path, keys in checks:
            data = json.loads(path.read_text(encoding="utf-8"))
            cur = data
            for k in keys:
                cur = cur[k]
            self.assertEqual(cur, expected, f"Unexpected MCP URL in {path}")

    def test_official_mcp_registry_server_json_valid(self) -> None:
        server_json = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(
            server_json["$schema"],
            "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
        )
        self.assertEqual(server_json["name"], "io.github.23Step/23pass")
        self.assertLessEqual(len(server_json["description"]), 100)
        self.assertEqual(server_json["websiteUrl"], "https://23pass.com.au/")
        self.assertEqual(
            server_json["remotes"],
            [{"type": "streamable-http", "url": "https://mcp.23pass.com.au/mcp"}],
        )


if __name__ == "__main__":
    unittest.main()
