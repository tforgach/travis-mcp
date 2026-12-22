"""Decides whether an answer passes."""

from evals.cases import Case


def check(answer: str, case: Case) -> list[str]:
    """Returns what's wrong with an answer, one line per problem. An empty list is a pass.

    This only covers exact names and numbers. The judge covers meaning.
    """
    text = answer.lower().replace("’", "'")
    problems = []
    for group in case.must_mention:
        if not any(phrase.lower() in text for phrase in group):
            problems.append(f"missing: {group}")
    for phrase in case.must_not_mention:
        if phrase.lower() in text:
            problems.append(f"contains: {phrase}")
    return problems
