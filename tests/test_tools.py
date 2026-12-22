"""Tests for the functions behind the MCP tools."""

import pytest
from mcp.server.mcpserver.exceptions import ToolError

from app.content import profile
from app.render import render_entry
from app.tools import ALIASES, find_evidence, get_details, mentions, search_background


def test_get_details_returns_the_full_entry():
    assert "97% median token savings" in get_details("axi-fetch")


def test_get_details_lists_the_valid_ids_when_the_id_is_unknown():
    with pytest.raises(ToolError, match="axi-fetch"):
        get_details("tetris")


@pytest.mark.parametrize("entry", profile.entries, ids=lambda entry: entry.id)
def test_get_details_works_for_every_entry(entry):
    assert get_details(entry.id) == render_entry(entry)


def test_get_details_error_names_the_wrong_id_and_every_valid_one():
    with pytest.raises(ToolError) as error:
        get_details("tetris")
    message = str(error.value)
    assert "tetris" in message
    for entry in profile.entries:
        assert entry.id in message


def test_get_details_error_lists_only_ids():
    with pytest.raises(ToolError) as error:
        get_details("tetris")
    message = str(error.value)
    assert "Entry(" not in message
    assert len(message) < 300


def test_get_details_treats_an_empty_id_as_unknown():
    with pytest.raises(ToolError, match="axi-fetch"):
        get_details("")


def result_ids(text):
    """The ids that appear in a search result, in order."""
    ids = [entry.id for entry in profile.entries if entry.id in text]
    return sorted(ids, key=text.index)


@pytest.mark.parametrize(
    ("query", "best"),
    [
        ("self driving cars", "nsf-reu"),
        ("terraform", "ally"),
        ("TERRAFORM", "ally"),
        ("C++", "nsf-reu"),
        ("debt payoff", "finance-app"),
        ("chess", "rattle-chess"),
    ],
)
def test_search_puts_the_best_entry_first(query, best):
    assert result_ids(search_background(query))[0] == best


def test_search_leaves_out_entries_that_do_not_match():
    assert result_ids(search_background("terraform")) == ["ally"]


def test_search_returns_every_match_best_first():
    assert result_ids(search_background("agents")) == ["ally", "axi-fetch", "interests"]


def test_search_returns_at_most_three_entries():
    assert len(result_ids(search_background("TypeScript Python React Node.js"))) == 3


def test_search_leaves_out_highlights_that_do_not_match():
    assert "Renovate" not in search_background("terraform")


def test_search_shows_the_highlight_that_matched():
    assert "Owned AWS infrastructure as code in Terraform" in search_background("terraform")


def test_search_says_so_when_nothing_matches():
    result = search_background("kubernetes")
    assert result_ids(result) == []
    assert "get_profile" in result


@pytest.mark.parametrize("query", ["", "   ", "has he any with"])
def test_search_handles_a_query_with_nothing_to_search_for(query):
    result = search_background(query)
    assert result_ids(result) == []
    assert "get_profile" in result


@pytest.mark.parametrize(
    ("term", "text", "expected"),
    [
        ("terraform", "in Terraform (ECS)", True),
        ("C++", "a C++/ROS system", True),
        ("Lambda", "AWS (ECS, Lambda, DynamoDB)", True),
        ("Java", "JavaScript", False),
        ("C", "C++ and C#", False),
        ("Node.js", "NodeXjs", False),
        ("", "C++ / ROS", False),
    ],
)
def test_mentions_matches_whole_words_only(term, text, expected):
    assert mentions(term, text) is expected


def evidence_line(requirement):
    """The line that answers one requirement."""
    lines = find_evidence([requirement]).splitlines()
    return next(line for line in lines if line.startswith(f"{requirement}:"))


@pytest.mark.parametrize(
    ("requirement", "ids"),
    [
        ("Terraform", ["ally"]),
        ("TERRAFORM", ["ally"]),
        ("C++", ["nsf-reu"]),
        ("C#", ["sartorius"]),
        ("Computer Science", ["umich"]),
        ("Bachelor's degree", ["umich"]),
        ("Python", ["ally", "travis-mcp", "finance-app"]),
        ("RAG", ["ally"]),
        ("MCP", ["travis-mcp"]),
        ("Model Context Protocol", ["travis-mcp"]),
        ("Statistics", ["umich"]),
    ],
)
def test_evidence_names_the_entries_that_mention_it(requirement, ids):
    line = evidence_line(requirement)
    assert "evidence" in line
    assert result_ids(line) == ids


@pytest.mark.parametrize("requirement", ["Git", "Flask"])
def test_evidence_says_when_something_is_only_a_listed_skill(requirement):
    line = evidence_line(requirement)
    assert "listed skills" in line
    assert result_ids(line) == []


@pytest.mark.parametrize("requirement", ["Java", "C", "Kubernetes", "React Native", ""])
def test_evidence_does_not_claim_what_is_not_there(requirement):
    line = evidence_line(requirement)
    assert "not listed" in line
    assert result_ids(line) == []


def test_evidence_answers_every_requirement_in_order():
    requirements = ["Java", "Terraform", "Flask", "Kubernetes"]
    lines = find_evidence(requirements).splitlines()
    answered = [line.split(":")[0] for line in lines if line.split(":")[0] in requirements]
    assert answered == requirements


@pytest.mark.parametrize(
    ("alias", "name"),
    [
        ("JS", "JavaScript"),
        ("js", "JavaScript"),
        ("TS", "TypeScript"),
        ("Postgres", "PostgreSQL"),
        ("Node JS", "Node.js"),
        ("react.js", "React"),
        ("Front-End", "frontend"),
        ("function calling", "tool calling"),
    ],
)
def test_evidence_treats_an_alias_like_the_full_name(alias, name):
    assert evidence_line(alias).removeprefix(alias) == evidence_line(name).removeprefix(name)


@pytest.mark.parametrize("alias", ALIASES)
def test_every_alias_leads_to_something_in_the_profile(alias):
    assert "not listed" not in evidence_line(alias)


@pytest.mark.parametrize("requirement", ["TF", "React Native", "Next.js", "Java", "Go"])
def test_aliases_do_not_add_false_claims(requirement):
    assert "not listed" in evidence_line(requirement)


def test_evidence_shows_only_the_highlights_that_match():
    result = find_evidence(["Terraform"])
    assert "Owned AWS infrastructure as code in Terraform" in result
    assert "Renovate" not in result


def test_evidence_shows_the_same_highlights_for_an_alias():
    highlights = find_evidence(["TypeScript"]).splitlines()[1:]
    assert highlights
    assert find_evidence(["TS"]).splitlines()[1:] == highlights


def test_evidence_highlights_name_their_entry():
    assert "- [ally] Owned AWS infrastructure as code in Terraform" in find_evidence(["Terraform"])


def test_interests_have_no_empty_dates():
    assert "()" not in get_details("interests")
    assert result_ids(search_background("hobbies")) == ["interests"]
