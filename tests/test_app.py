import re
import subprocess
import sys

import pytest
from fastapi.testclient import TestClient

from app.content import profile
from app.main import app
from app.render import render_entry


@pytest.fixture(scope="module")
def client():
    # A host other than localhost, as in production.
    with TestClient(app, base_url="https://travis.example.com") as client:
        yield client


def rpc(client, method, params=None):
    """Calls the server the way an agent with only curl would."""
    response = client.post(
        "/mcp",
        headers={"Accept": "application/json, text/event-stream"},
        json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}},
    )
    assert response.status_code == 200, response.text
    return response.json()["result"]


def call_tool(client, name, **arguments):
    return rpc(client, "tools/call", {"name": name, "arguments": arguments})


def test_lists_tools_without_a_handshake(client):
    tools = {tool["name"]: tool for tool in rpc(client, "tools/list")["tools"]}
    assert set(tools) == {"get_profile", "search_background", "get_details", "find_evidence"}
    assert all(tool["description"] for tool in tools.values())


def test_search_then_details(client):
    found = call_tool(client, "search_background", query="self driving cars")["content"][0]["text"]
    assert found.startswith("[nsf-reu]")
    details = call_tool(client, "get_details", id="nsf-reu")["content"][0]["text"]
    assert "https://doi.org/" in details


def test_find_evidence_answers_each_requirement(client):
    text = call_tool(client, "find_evidence", requirements=["TS", "Java"])["content"][0]["text"]
    assert "TS: evidence" in text
    assert "Java: not listed" in text


@pytest.mark.parametrize("requirements", [[], ["x"] * 31, ["x" * 101]])
def test_find_evidence_limits_its_input(client, requirements):
    assert call_tool(client, "find_evidence", requirements=requirements)["isError"]


def test_an_unknown_id_tells_the_agent_the_valid_ones(client):
    result = call_tool(client, "get_details", id="tetris")
    assert result["isError"]
    assert "axi-fetch" in result["content"][0]["text"]


def test_oversized_input_is_refused(client):
    assert call_tool(client, "search_background", query="x" * 201)["isError"]
    assert call_tool(client, "get_details", id="x" * 51)["isError"]


def test_get_profile_mentions_every_entry(client):
    text = rpc(client, "tools/call", {"name": "get_profile", "arguments": {}})["content"][0]["text"]
    for entry in profile.entries:
        assert f"[{entry.id}]" in text


def test_opening_the_url_returns_the_full_profile_as_text(client):
    response = client.get("/mcp", headers={"Accept": "text/html"})
    assert response.headers["content-type"].startswith("text/plain")
    for entry in profile.entries:
        assert render_entry(entry) in response.text


def test_event_stream_requests_are_refused(client):
    assert client.get("/mcp", headers={"Accept": "text/event-stream"}).status_code == 405


def test_home_page_and_its_files_load(client):
    page = client.get("/")
    assert "Ask your AI assistant about me" in page.text
    for path in re.findall(r'(?:href|src)="(/[^"]+)"', page.text):
        assert client.get(path).status_code == 200, path


def test_entry_ids_are_unique():
    ids = [entry.id for entry in profile.entries]
    assert len(set(ids)) == len(ids)


def test_no_email_address_or_phone_number_is_published():
    assert not re.search(r"[\w.]+@[\w-]+\.\w+", repr(profile))
    assert not re.search(r"\b\d{3}[-. ]\d{3}[-. ]\d{4}\b", repr(profile))


def test_an_unknown_page_is_a_404_even_without_the_public_folder():
    # On Vercel the public folder isn't there, which used to make this a 500.
    code = (
        "import pathlib; real = pathlib.Path.is_dir;"
        "pathlib.Path.is_dir = lambda p, **k: False if p.name == 'public' else real(p, **k);"
        "from fastapi.testclient import TestClient; from app.main import app;"
        "print(TestClient(app).get('/nope').status_code)"
    )
    result = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert result.stdout.strip() == "404", result.stderr
