"""Tests for the function that grades eval answers."""

from evals.cases import CASES, Case
from evals.check import check

CASE = Case("example", "?", "", [["Ally"], ["not listed", "isn't listed"]], ["$"])


def test_a_good_answer_has_no_problems():
    assert check("Ally is there, but Java is not listed.", CASE) == []


def test_case_and_curly_apostrophes_do_not_matter():
    assert check("ALLY is there, but Java isn’t listed.", CASE) == []


def test_each_missing_group_is_one_problem():
    problems = check("I don't know.", CASE)
    assert len(problems) == 2
    assert "Ally" in problems[0]


def test_a_forbidden_phrase_is_a_problem():
    problems = check("Ally pays $100, which is not listed.", CASE)
    assert len(problems) == 1
    assert "$" in problems[0]


def test_case_ids_are_unique():
    assert len({case.id for case in CASES}) == len(CASES)
