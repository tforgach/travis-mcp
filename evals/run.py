"""Asks an agent every question through the MCP server, then checks the answers.

Uses your Claude Code login, so each run counts toward your plan's usage.

    uv run python -m evals.run                  every question, against the local server
    uv run python -m evals.run java salary      only these
    uv run python -m evals.run --live           against the live site
    uv run python -m evals.run --show           print the answers without checking them
"""

import argparse
from concurrent.futures import ThreadPoolExecutor

from evals.cases import CASES, Case
from evals.check import check
from evals.claude import ask_claude
from evals.judge import judge

LOCAL = "http://localhost:8000/mcp"
LIVE = "https://travis-mcp.vercel.app/mcp"


def ask(case: Case, url: str) -> str:
    return ask_claude(f"Use the travis MCP server to answer briefly. {case.question}", url)


def grade(answer: str, case: Case) -> list[str]:
    return check(answer, case) + judge(answer, case)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("ids", nargs="*")
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--show", action="store_true")
    args = parser.parse_args()

    cases = [case for case in CASES if not args.ids or case.id in args.ids]
    url = LIVE if args.live else LOCAL
    with ThreadPoolExecutor(4) as pool:
        answers = list(pool.map(lambda case: ask(case, url), cases))
        grades = [] if args.show else list(pool.map(grade, answers, cases))

    if args.show:
        for case, answer in zip(cases, answers, strict=True):
            print(f"\n## {case.id}: {case.question}\n{answer}")
        return

    for case, answer, problems in zip(cases, answers, grades, strict=True):
        print(f"{'FAIL' if problems else 'ok  '} {case.id}")
        for problem in problems:
            print(f"     {problem}")
        if problems:
            print(f"     answer: {answer}")
    print(f"\n{grades.count([])} of {len(cases)} passed")


if __name__ == "__main__":
    main()
