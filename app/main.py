"""The web app: the profile page, and /mcp for agents."""

from pathlib import Path

from fastapi import FastAPI, Request, Response
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from mcp.server.transport_security import TransportSecuritySettings

from app.content import profile
from app.render import SECTIONS, render_full_profile
from app.server import mcp
from app.site import AGENT_PROMPT

ROOT = Path(__file__).parent
templates = Jinja2Templates(ROOT / "templates")

mcp_app = mcp.streamable_http_app(
    stateless_http=True,  # each request stands alone, so it works on serverless functions
    json_response=True,
    max_request_body_size=64 * 1024,
    # This check protects private servers from other websites. Everything here is public and read-only,
    # and with the check on, the SDK refuses requests to any host but localhost.
    transport_security=TransportSecuritySettings(enable_dns_rebinding_protection=False),
)

app = FastAPI(
    lifespan=lambda _: mcp.session_manager.run(),
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request, "index.html", {"profile": profile, "sections": SECTIONS, "agent_prompt": AGENT_PROMPT}
    )


@app.get("/mcp")
def open_mcp_url(request: Request) -> Response:
    # MCP clients may send GET to open an event stream. This server doesn't offer one, and 405 says so.
    if "text/event-stream" in request.headers.get("accept", ""):
        return Response(status_code=405, headers={"Allow": "GET, POST", "Vary": "Accept"})
    # Anyone else, such as a browser or a chat app opening the link, gets the profile as text.
    return PlainTextResponse(render_full_profile(), headers={"Vary": "Accept"})


app.router.routes.extend(mcp_app.routes)

# Vercel serves public/ itself and leaves it out of the function, so this is for running locally.
PUBLIC = ROOT.parent / "public"
if PUBLIC.is_dir():
    app.mount("/", StaticFiles(directory=PUBLIC))
