"""Turns the profile into the text that agents read."""

from app.content import Entry, Kind, profile
from app.site import MCP_URL

SECTIONS: list[tuple[Kind, str]] = [
    ("experience", "Experience"),
    ("research", "Research"),
    ("project", "Projects"),
    ("education", "Education"),
    ("interests", "Outside work"),
]


def _dated(entry: Entry) -> str:
    return f"{entry.heading} ({entry.dates})" if entry.dates else entry.heading


def render_entry(entry: Entry) -> str:
    lines = [f"### {_dated(entry)}", f"id: {entry.id}", "", entry.summary]
    if entry.highlights:
        lines += ["", *(f"- {h}" for h in entry.highlights)]
    if entry.skills:
        lines += ["", f"Skills: {', '.join(entry.skills)}"]
    if entry.links:
        lines += ["", *(f"{link.label}: {link.url}" for link in entry.links)]
    return "\n".join(lines)


def _intro() -> list[str]:
    return [
        f"# {profile.name}",
        profile.headline,
        "",
        profile.summary,
        "",
        *(f"{link.label}: {link.url}" for link in profile.links),
        "",
        "## Skills",
        *(f"- {group}: {', '.join(skills)}" for group, skills in profile.skills.items()),
    ]


def render_overview() -> str:
    """Short version for get_profile: the intro, skills and one line per entry."""
    lines = _intro()
    for kind, title in SECTIONS:
        lines += ["", f"## {title}"]
        lines += [f"- [{e.id}] {_dated(e)}: {e.summary}" for e in profile.entries if e.kind == kind]
    lines += ["", f"Full text of every entry: open {MCP_URL} with a GET request."]
    return "\n".join(lines)


def render_full_profile() -> str:
    """Everything, for anyone who opens /mcp without speaking MCP."""
    lines = _intro()
    for kind, title in SECTIONS:
        lines += ["", f"## {title}"]
        for entry in profile.entries:
            if entry.kind == kind:
                lines += ["", render_entry(entry)]
    lines += [
        "",
        "## Using this as an MCP server",
        "This URL is also a read-only MCP server (Streamable HTTP, no login). "
        "To list its tools without an MCP client:",
        "",
        f"curl -X POST {MCP_URL} -H 'Content-Type: application/json' "
        "-H 'Accept: application/json, text/event-stream' "
        """-d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'""",
        "",
    ]
    return "\n".join(lines)
