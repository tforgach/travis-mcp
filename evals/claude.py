"""Runs one prompt in a fresh Claude Code session. Uses your Claude Code login."""

import json
import subprocess
import tempfile


def ask_claude(prompt: str, mcp_url: str | None = None) -> str:
    """Returns the reply. The only tools it gets are the ones at mcp_url, if you give one."""
    servers = {"travis": {"type": "http", "url": mcp_url}} if mcp_url else {}
    command = [
        *("claude", "-p", "--model", "sonnet", "--output-format", "json", "--no-session-persistence"),
        *("--setting-sources=", "--strict-mcp-config", "--mcp-config", json.dumps({"mcpServers": servers})),
        *("--tools", "", "--allowedTools", "mcp__travis"),
    ]
    # An empty folder, so the session can't pick up anything from this project.
    with tempfile.TemporaryDirectory() as folder:
        done = subprocess.run(
            command, input=prompt, capture_output=True, text=True, cwd=folder, timeout=120, check=True
        )
    return json.loads(done.stdout)["result"]
