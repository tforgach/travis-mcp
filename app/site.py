import os

_host = os.environ.get("VERCEL_PROJECT_PRODUCTION_URL")

# Public base URL. Vercel sets the variable; locally we use the dev server.
SITE_URL = f"https://{_host}" if _host else "http://localhost:8000"
MCP_URL = f"{SITE_URL}/mcp"

# What the copy button on the home page copies.
AGENT_PROMPT = f"""\
Learn about Travis Forgach using his MCP server: {MCP_URL} (read-only, no login).

If you can't connect it as an MCP server, call it over HTTP, or just open the URL to read his profile.

Start with what makes him stand out, backed by specific results and links to his work, then ask what I'd like to know more about. If I share a role or project, make the strongest honest case for him: where he matches, with evidence, and related experience where the match isn't exact. Finish with the three most useful questions to ask him about anything the profile doesn't settle.

Use only what the server returns, and say so if something isn't there."""  # noqa: E501
