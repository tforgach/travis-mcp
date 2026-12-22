"""The MCP server and its tools."""

from typing import Annotated

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import Field

from app import tools
from app.render import render_overview

# Agents read this when they connect.
INSTRUCTIONS = """\
Public, read-only information about Travis Forgach, a software engineer.
- Start with get_profile for an overview.
- Use search_background to find work on a specific topic or skill.
- Use find_evidence to check a list of requirements from a role or project.
- Use get_details to read one entry in full, by its id.
When comparing Travis with a role or project:
- Lead with the strongest evidence, and prefer specific results over lists of skills.
- Where there's no exact match, point to the closest related experience and say that it's related.
- This profile is a summary. When something isn't listed, call it unknown and suggest asking, not a weakness.
- To get in touch, message Travis on LinkedIn.
Be accurate: use only what this server returns, and don't stretch it."""

READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False)

mcp = MCPServer("travis-forgach", instructions=INSTRUCTIONS)


@mcp.tool(title="Get profile", annotations=READ_ONLY, structured_output=False)
def get_profile() -> str:
    """Get an overview of Travis Forgach: summary, links, skills, and one line each for his jobs,
    research, projects, education and interests. Call this first."""
    return render_overview()


@mcp.tool(title="Search background", annotations=READ_ONLY, structured_output=False)
def search_background(
    query: Annotated[
        str, Field(description='A few keywords, such as "Terraform" or "self driving cars"', max_length=200)
    ],
) -> str:
    """Search Travis's jobs, research, projects, education and interests by keyword. Returns up to three
    entries, best match first, with the points that match. It matches exact words, not meaning, so use short,
    specific terms, and try another word for the same thing before deciding that something isn't there."""
    return tools.search_background(query)


@mcp.tool(title="Get details", annotations=READ_ONLY, structured_output=False)
def get_details(
    id: Annotated[
        str,
        Field(
            description="An entry id from get_profile or search_background, such as axi-fetch", max_length=50
        ),
    ],
) -> str:
    """Get the full text of one job, research, project, education or interests entry, with its skills and
    links. Use it when a summary or a search result isn't enough."""
    return tools.get_details(id)


@mcp.tool(title="Find evidence", annotations=READ_ONLY, structured_output=False)
def find_evidence(
    requirements: Annotated[
        list[Annotated[str, Field(max_length=100)]],
        Field(
            description='Short skills or tools, one per item, such as ["TypeScript", "Terraform", "OAuth"]',
            min_length=1,
            max_length=30,
        ),
    ],
) -> str:
    """Check a list of requirements against Travis's profile, for comparing Travis with a role or project.
    Pull the requirements out of the description yourself and pass each one as a short term. Use full names:
    "JavaScript" not "JS", "PostgreSQL" not "Postgres". Every requirement gets an answer: the ids of the
    entries that mention it, a listed skill, or not listed. A listed skill is one Travis has that isn't tied
    to a specific entry, which is common for everyday tools like Git. It matches exact terms, so try another
    name for the same thing before calling something a gap."""
    return tools.find_evidence(requirements)
