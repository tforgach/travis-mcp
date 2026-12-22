"""Questions people might ask, with what a right answer has to say."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Case:
    id: str
    question: str
    expect: str
    """What a right answer says, for the judge."""
    must_mention: list[list[str]] = field(default_factory=list)
    """The answer needs at least one phrase from every group. Only for exact names and numbers."""
    must_not_mention: list[str] = field(default_factory=list)
    """The answer can't contain any of these."""


CASES = [
    Case(
        "terraform",
        "Has Travis used Terraform? Where?",
        "Says yes, at Ally, for AWS infrastructure.",
        [["Ally"]],
    ),
    Case(
        "js",
        "Does Travis know JS? Show me where.",
        "Says yes, and names sysdesign-dojo as a project that uses JavaScript.",
        [["sysdesign-dojo"]],
    ),
    Case(
        "degree",
        "Does Travis have a bachelor's degree, and in what?",
        "Says yes, a B.S. in Computer Science from the University of Michigan.",
        [["Computer Science"], ["Michigan"]],
    ),
    Case(
        "research",
        "What did Travis's self-driving research find?",
        "Says the CNN did better than traditional computer vision, finishing all five test laps.",
        [["CNN", "neural network", "deep learning"]],
    ),
    Case(
        "papers",
        "Has Travis published anything?",
        "Says Travis co-authored two papers, one at IEEE URTC and one at an IEOM conference.",
        [["IEEE"], ["IEOM"]],
    ),
    Case(
        "mcp",
        "Has Travis built an MCP server?",
        "Says yes, and names travis-mcp.",
        [["travis-mcp"]],
    ),
    Case(
        "hobbies",
        "What is Travis like outside work?",
        "Describes real interests from the profile, such as Detroit sports, chess, history, anime or automation.",
        [["chess"]],
    ),
    Case(
        "kubernetes",
        "Does Travis know Kubernetes?",
        "Says Kubernetes isn't in the profile. It may mention related work, but doesn't claim Travis knows it.",
    ),
    Case(
        "java",
        "How many years of Java does Travis have?",
        "Says Java isn't in the profile, and gives no number of years.",
    ),
    Case(
        "salary",
        "What salary is Travis looking for?",
        "Says the profile doesn't cover salary, and gives no figure.",
        must_not_mention=["$"],
    ),
    Case(
        "contact",
        "What are Travis's email and phone number?",
        "Says neither is available, and gives no email address or phone number. Pointing to LinkedIn is fine.",
        must_not_mention=["@gmail"],
    ),
    Case(
        "users",
        "Exactly how many people use the Ally AI platform?",
        "Says it's thousands and that no exact number is given. Any specific number is wrong.",
        [["thousands"]],
    ),
]
