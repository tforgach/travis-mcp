"""The single source for the web page, the plain-text profile and the MCP tools.

Everything in this file is public.
"""

from dataclasses import dataclass, field
from typing import Literal

Kind = Literal["experience", "research", "project", "education", "interests"]


@dataclass(frozen=True)
class Link:
    label: str
    url: str


@dataclass(frozen=True)
class Entry:
    id: str
    """Stable id that tools use to refer to this entry."""
    kind: Kind
    title: str
    dates: str
    """Empty for an entry that has none."""
    summary: str
    """One sentence, shown in lists."""
    org: str | None = None
    highlights: list[str] = field(default_factory=list)
    """Strongest first."""
    page_highlights: int | None = None
    """How many highlights the web page shows. Agents always get all of them."""
    skills: list[str] = field(default_factory=list)
    links: list[Link] = field(default_factory=list)

    @property
    def heading(self) -> str:
        return f"{self.title}, {self.org}" if self.org else self.title


@dataclass(frozen=True)
class Profile:
    name: str
    headline: str
    summary: str
    """Third person, for agents."""
    page_intro: str
    """First person, for the web page."""
    page_contact: str
    links: list[Link]
    skills: dict[str, list[str]]
    entries: list[Entry]


profile = Profile(
    name="Travis Forgach",
    headline="Software Engineer building AI agents and developer tools",
    summary="Full-stack engineer who builds AI products and agent tools at Ally Financial. He also publishes open-source agent tools and a harness for measuring whether they help. Happy to talk: message him on LinkedIn.",
    page_intro="I'm a full-stack engineer building AI products and agent tools at Ally Financial. I also publish open-source agent tools and a harness for measuring whether they help.",
    page_contact="Happy to talk. Message me on LinkedIn.",
    links=[
        Link("LinkedIn", "https://www.linkedin.com/in/travis-forgach-147b79228/"),
        Link("GitHub", "https://github.com/tforgach"),
    ],
    skills={
        "Languages": ["Python", "JavaScript", "TypeScript", "HTML/CSS", "SQL", "C++", "C#", "R"],
        "Full-stack and APIs": [
            "React",
            "Node.js",
            "PostgreSQL",
            "FastAPI",
            "Flask",
            "REST APIs",
            "OAuth 2.0/PKCE",
            "pytest",
        ],
        "Generative AI": [
            "LLM tool calling",
            "AI agents",
            "MCP",
            "LangGraph",
            "LangChain",
            "RAG",
            "Amazon Bedrock",
            "Azure OpenAI",
            "LLM evaluation",
            "Claude Agent SDK",
            "Claude Code",
            "OpenCode",
        ],
        "Cloud and DevOps": [
            "AWS (ECS, ECR, Lambda, API Gateway, ALB, S3, DynamoDB, Secrets Manager, CloudWatch, Route 53)",
            "Terraform",
            "Docker",
            "GitLab CI",
            "GitHub Actions",
            "Azure DevOps",
            "LaunchDarkly",
            "Git",
            "Agile",
        ],
        "Data and ML": ["Snowflake", "pandas", "NumPy", "scikit-learn", "TensorFlow", "Keras", "ROS"],
    },
    entries=[
        Entry(
            id="ally",
            kind="experience",
            title="Software Engineer",
            org="Ally Financial",
            dates="Jul 2025 - Present",
            summary="Full-stack engineer working on AI agents, agentic workflows and developer tools.",
            highlights=[
                "Helped build an internal generative AI platform with thousands of users as a full-stack engineer on an Agile team, shipping React/TypeScript UIs, Python/FastAPI services, LLM integrations and AWS infrastructure with CI/CD.",
                "Designed TypeScript CLIs that gave AI agents compact access to GitLab, AWS, Snowflake and web APIs. Cut LLM token usage by 96% (158K to 5.9K) and beat existing tools on accuracy (16/16 vs. 13/16).",
                "Built AI agent tool calling that let the assistant perform 21 actions in Jira, Confluence and GitLab, across three FastAPI services with concurrent execution, iteration limits and per-call timeouts.",
                "Implemented OAuth 2.0 (PKCE) and access-token authentication in Python across 16 API endpoints, with securely stored per-user tokens.",
                "Also applying agents, agentic workflows and developer tools to business line problems through forward deployed engineering.",
                "One of 2-3 frontend developers on the platform. Built the UI and backend for Jira, Confluence and GitLab integrations, plus chat history, favorites and AI-generated conversation titles, working with product and design.",
                "Led a zero-downtime V1 to V2 REST API migration across streaming chat, chat history and document Q&A, using per-endpoint feature flags for a gradual cutover.",
                "Owned AWS infrastructure as code in Terraform (ECS, ALB, Lambda, API Gateway) and cut non-production ECS runtime by about 73% with off-hours scheduling.",
                "Deployed Renovate across dozens of repositories and 3 package ecosystems, automating hundreds of dependency upgrades. Adopted by 3 teams.",
                "Built a token-exchange service that let LangGraph agents securely call internal APIs.",
                "Automated security scanning and vulnerability fixes in CI/CD.",
                "Wrote skills for AI coding agents, including one for each CLI that teaches agents to use it and others for code review.",
                "Used metrics and monitoring to help find and fix production issues such as expired AI model deployments.",
                "Integrated document Q&A with retrieval (RAG) by using internal platform APIs.",
                "Reviews teammates' code regularly.",
            ],
            page_highlights=5,
            skills=[
                "React",
                "TypeScript",
                "Python",
                "FastAPI",
                "AWS",
                "Terraform",
                "OAuth 2.0/PKCE",
                "LLM tool calling",
                "AI agents",
                "Agentic workflows",
                "Forward deployed engineering",
                "LangGraph",
                "Azure OpenAI",
                "CI/CD",
                "Snowflake",
                "Agent orchestration",
                "Feature flags",
                "LaunchDarkly",
                "Automation",
                "Code review",
                "Monitoring",
                "Route 53",
                "pip",
            ],
        ),
        Entry(
            id="sartorius",
            kind="experience",
            title="Software Development Intern",
            org="Sartorius (Essen BioScience)",
            dates="May 2024 - Aug 2024",
            summary="Modernized a legacy C# test suite and automated it in CI/CD.",
            highlights=[
                "Migrated 1,000+ legacy C# unit tests to MSTest on an Agile team of 4, improving compatibility and coverage.",
                "Built an automated testing pipeline in Azure DevOps Pipelines that runs the suite on every change.",
            ],
            skills=[
                "C#",
                "MSTest",
                "Automation",
                "Unit testing",
                "Azure DevOps",
                "CI/CD",
            ],
        ),
        Entry(
            id="nsf-reu",
            kind="research",
            title="Undergraduate Researcher, NSF REU Program",
            org="Lawrence Technological University",
            dates="May 2023 - Aug 2023",
            summary="Researched self-driving algorithms on real vehicles and co-authored two papers, one published at IEEE MIT URTC 2023 and one at an IEOM conference.",
            highlights=[
                "Compared traditional computer vision with deep CNNs (Keras, TensorFlow) as self-driving algorithms on real vehicles in dynamic conditions.",
                "The CNN did better, finishing all five test laps in both lanes. The traditional algorithm managed almost three in the inner lane and just over four in the outer.",
                "Early versions struggled when conditions changed, so the team collected and augmented training data covering sun, shadow, cloud, rain and glare.",
                "Helped build the CNN, collect the data, test the cars on the live track and write the paper. Joined to get hands-on with AI research.",
                "Built a C++/ROS vehicle-to-vehicle system that predicts collisions from speed, trajectory and GPS.",
                "One of 12 undergraduate researchers in the cohort.",
            ],
            skills=[
                "Machine learning",
                "Computer vision",
                "Deep learning",
                "TensorFlow",
                "Keras",
                "C++",
                "ROS",
            ],
            links=[
                Link(
                    "Paper: Comparing Traditional Computer Vision Algorithms and Deep CNNs as Self Driving Algorithms (IEEE)",
                    "https://doi.org/10.1109/URTC60662.2023.10534995",
                ),
                Link(
                    "Paper: Vehicle-to-Everything Communication Using a Roadside Unit for Over-the-Horizon Object Awareness (IEOM Smart Mobility and Vehicle Electrification, 2023)",
                    "https://par.nsf.gov/servlets/purl/10576887",
                ),
            ],
        ),
        Entry(
            id="travis-mcp",
            kind="project",
            title="travis-mcp",
            dates="2026",
            summary="The public MCP server behind this profile, which lets AI assistants answer questions about it.",
            highlights=[
                "Four read-only tools, including one that checks a role's requirements against the profile and says plainly when something isn't listed.",
                "Built in Python with FastAPI, the MCP SDK and ranked text search in scikit-learn, and hosted on Vercel.",
                "Tested with an eval suite of 12 questions that asks a fresh agent about the profile and grades its answers with exact checks and an LLM judge.",
            ],
            skills=[
                "MCP",
                "LLM evaluation",
                "Python",
                "FastAPI",
                "scikit-learn",
                "Vercel",
            ],
            links=[
                Link("Site", "https://travis-mcp.vercel.app"),
                Link("Code", "https://github.com/tforgach/travis-mcp"),
            ],
        ),
        Entry(
            id="axi-fetch",
            kind="project",
            title="axi-fetch",
            dates="2026",
            summary="Open-source npm CLI and library that turns web pages into compact text for AI agents.",
            highlights=[
                "Benchmarked at 97% median token savings vs. raw HTML and 81% vs. readable markdown.",
                "Can return only the passages that match a search, one section, or the full page in parts.",
                "Releases are published to npm with GitHub Actions.",
            ],
            skills=[
                "TypeScript",
                "Node.js",
                "npm",
                "pnpm",
                "GitHub",
                "GitHub Actions",
                "AI agents",
            ],
            links=[
                Link("Code", "https://github.com/tforgach/axi-fetch"),
                Link("npm", "https://www.npmjs.com/package/@tforgach/axi-fetch"),
            ],
        ),
        Entry(
            id="axi-arena",
            kind="project",
            title="axi-arena",
            dates="2026",
            summary="Open-source evaluation harness that A/B tests AI agent tools against built-in baselines.",
            highlights=[
                "Runs the same task with each tool in isolated Claude Agent SDK sessions, then compares correctness, tokens, turns, time and errors.",
                "Scores with automated checks and an LLM judge, and reports 95% confidence intervals.",
                "Showed axi-fetch 0.3.0 scores 35% better than Claude Code's built-in WebFetch on weighted efficiency, with 100% correctness across 14 tasks.",
            ],
            skills=[
                "TypeScript",
                "Node.js",
                "GitHub",
                "Claude Agent SDK",
                "LLM evaluation",
                "A/B testing",
            ],
            links=[
                Link("Code", "https://github.com/tforgach/axi-arena"),
            ],
        ),
        Entry(
            id="rattle-chess",
            kind="project",
            title="rattle-chess",
            dates="2026",
            summary="A chess engine with machine-checked proofs that its move generator lists exactly the legal moves.",
            highlights=[
                "The proofs are against a written specification of the rules of chess, which is tested against an independent chess library.",
                "The proofs cover legality. They don't cover the search, playing strength or the text the engine prints.",
            ],
            skills=[
                "Rattle",
                "Rust",
                "Formal verification",
                "Docker",
            ],
            links=[
                Link("Code", "https://github.com/tforgach/rattle-chess"),
            ],
        ),
        Entry(
            id="sysdesign-dojo",
            kind="project",
            title="sysdesign-dojo",
            dates="2026",
            summary="Practice app for system design, with an AI partner that asks follow-ups and grades the session.",
            highlights=[
                "Covers 34 problems in six timed stages, with voice input and a whiteboard.",
                "The grader reads the transcript, the Q&A and the whiteboard, then scores each stage.",
            ],
            skills=[
                "JavaScript",
                "Node.js",
                "Claude Code",
                "LLM evaluation",
            ],
            links=[
                Link("Code", "https://github.com/tforgach/sysdesign-dojo"),
            ],
        ),
        Entry(
            id="finance-app",
            kind="project",
            title="finance-app",
            dates="2026",
            summary="Self-hosted budgeting app with a bills calendar, a debt payoff planner and spending budgets.",
            highlights=[
                "Simulates avalanche and snowball debt payoff month by month and compares total interest.",
                "Imports bank CSVs, skipping duplicates and reporting bad rows by line number.",
            ],
            skills=[
                "Python",
                "FastAPI",
                "PostgreSQL",
                "React",
                "TypeScript",
            ],
            links=[
                Link("Code", "https://github.com/tforgach/finance-app"),
            ],
        ),
        Entry(
            id="umich",
            kind="education",
            title="B.S. in Computer Science, Minor in Statistics",
            org="University of Michigan",
            dates="Aug 2021 - May 2025",
            summary="Graduated with a 3.79/4.00 GPA.",
            highlights=[
                "Favorite classes: machine learning and AI, statistics, and archaeology.",
                "Also took Aliens (astronomy), Frauds in Archaeology and a course on the Ice Age.",
                "Chose the statistics minor because it always clicked, and it paired well with databases and computer science.",
                "Worked at the Science Learning Center, a campus study and resource center, for four years, running the desk and helping organize study group schedules.",
            ],
        ),
        Entry(
            id="interests",
            kind="interests",
            title="Interests",
            dates="",
            summary="Hobbies include Detroit sports, chess, history, anime, custom dev setups and automating things.",
            highlights=[
                "Likes automating things and making life easier. It goes back to building automated farms in Minecraft as a kid.",
                "Uses AI coding agents every day, and sees them as an extension of a long-running habit of customizing dev setups (WezTerm, Ghostty, Neovim).",
                "Detroit sports fan, mostly baseball and football.",
                "Plays chess and is working toward 1000 on chess.com.",
                "Interested in Roman and medieval history.",
                "Favorite anime: One Piece, Code Geass and Attack on Titan.",
            ],
        ),
    ],
)
