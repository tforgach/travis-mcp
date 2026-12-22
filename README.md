# travis-mcp

A read-only MCP server about Travis Forgach, with a web page built from the same content.

**Live:** https://travis-mcp.vercel.app

`/mcp` answers in two ways:

- **MCP requests** get the tools.
- **Anything else that opens the URL** gets the full profile as plain text.

| File | Contents |
|---|---|
| `app/content.py` | All the content |
| `app/server.py` | The MCP server and its tools |
| `app/tools.py` | The logic behind the tools |
| `app/main.py` | The web app |

```sh
uv run uvicorn app.main:app --reload    # http://localhost:8000
uv run pytest
uv run ruff check
```

To use it from Claude Code:

```sh
claude mcp add --transport http travis https://travis-mcp.vercel.app/mcp
```

## Evals

`evals/` asks a fresh Claude Code session questions people might ask about me, then grades the answers two ways: exact names and numbers in code, and meaning with an LLM judge. It uses your Claude Code login.

```sh
uv run python -m evals.run          # against the local server, which has to be running
uv run python -m evals.run --live   # against the live site
uv run python -m evals.calibrate    # tests the judge on answers with known grades
```
