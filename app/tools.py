"""The logic behind the MCP tools.

Each function takes plain values and returns the text an agent reads, so you can test it without a server.
"""

import re

from mcp.server.mcpserver.exceptions import ToolError
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.content import profile
from app.render import render_entry

ENTRIES_BY_ID = {entry.id: entry for entry in profile.entries}
DOCUMENTS = [render_entry(entry) for entry in profile.entries]

VECTORIZER = TfidfVectorizer(stop_words="english", token_pattern=r"\w+[+#]*")
ENTRY_VECTORS = VECTORIZER.fit_transform(DOCUMENTS)


def get_details(id: str) -> str:
    """Returns the full text of one entry. The error lists the valid ids so an agent can correct itself."""
    try:
        return render_entry(ENTRIES_BY_ID[id])
    except KeyError:
        raise ToolError(f"No entry has id {id}. Valid ids: {', '.join(ENTRIES_BY_ID)}") from None


def search_background(query: str) -> str:
    """Returns the three entries closest to the query, best first, each with the highlights that match.

    This matches words, not meaning: "robotics" only finds ROS if an entry says "robotics".
    """
    query_vector = VECTORIZER.transform([query])
    scores = cosine_similarity(query_vector, ENTRY_VECTORS)[0]

    matches = [(score, entry) for score, entry in zip(scores, profile.entries, strict=True) if score > 0]
    if not matches:
        return f"Nothing matched {query!r}. Call get_profile for an overview."
    matches.sort(key=lambda match: match[0], reverse=True)

    lines = []
    for _, entry in matches[:3]:
        lines.append(f"[{entry.id}] {entry.heading}: {entry.summary}")

        if entry.highlights:
            bullet_vectors = VECTORIZER.transform(entry.highlights)
            bullet_scores = cosine_similarity(query_vector, bullet_vectors)[0]

            for bullet, bullet_score in zip(entry.highlights, bullet_scores, strict=True):
                if bullet_score > 0:
                    lines.append(f"- {bullet}")

    return "\n".join(lines)


def mentions(term: str, text: str) -> bool:
    """Returns whether the text contains the term as a whole word, so "Java" doesn't match "JavaScript"."""
    if not term:
        return False
    pattern = rf"(?<![\w+#]){re.escape(term)}(?![\w+#])"
    match = re.search(pattern, text, re.IGNORECASE)
    return match is not None


SYNONYMS = {
    "Python": ["py", "python3"],
    "JavaScript": ["js", "es6", "ecmascript"],
    "TypeScript": ["ts"],
    "C++": ["cpp", "cplusplus"],
    "C#": ["csharp"],
    "HTML": ["html5"],
    "CSS": ["css3"],
    "Node.js": ["node", "nodejs"],
    "React": ["reactjs"],
    "FastAPI": ["fastapi"],
    "REST API": ["restapis", "restful", "restfulapi", "restfulapis"],
    "OAuth 2.0": ["oauth2"],
    "PostgreSQL": ["postgres", "postgressql", "psql"],
    "AWS": ["amazonwebservices"],
    "ECS": ["awsecs", "amazonecs"],
    "Lambda": ["awslambda"],
    "DynamoDB": ["dynamo", "dynamodb", "awsdynamodb", "amazondynamodb"],
    "infrastructure as code": ["iac"],
    "CI/CD": ["cicd", "continuousintegration"],
    "GitLab CI": ["gitlabci/cd", "gitlabcicd"],
    "Azure DevOps": ["ado"],
    "LLM": ["llms", "largelanguagemodel", "largelanguagemodels"],
    "generative AI": ["genai"],
    "AI agents": ["aiagent", "agenticai", "aitools", "aitooling"],
    "developer tools": ["developertooling", "devtools", "devtooling"],
    "RAG": ["retrievalaugmentedgeneration"],
    "code review": ["codereviews"],
    "B.S.": ["bachelors", "bachelorsdegree", "bachelordegree", "bsdegree"],
    "tool calling": ["functioncalling", "tooluse"],
    "LLM evaluation": ["evals", "llmevals"],
    "agent orchestration": ["agenticorchestration"],
    "LangGraph": ["langgraph"],
    "MCP": ["modelcontextprotocol", "mcpserver", "mcpservers"],
    "scikit-learn": ["scikitlearn", "sklearn"],
    "machine learning": ["ml"],
    "unit testing": ["unittest", "unittests"],
    "TensorFlow": ["tensorflow"],
    "feature flags": ["featureflag", "featureflagging"],
    "LaunchDarkly": ["launchdarkly"],
    "Route 53": ["route53", "awsroute53"],
    "ROS": ["robotoperatingsystem"],
    "full-stack": ["fullstack"],
    "frontend": ["frontend"],
    "backend": ["backend"],
    "forward deployed engineering": ["fde", "forwarddeployedengineer"],
}
ALIASES = {alias: name for name, aliases in SYNONYMS.items() for alias in aliases}


def full_name(term: str) -> str:
    """Returns the profile's name for a term, such as "Node.js" for "node js", or the term unchanged."""
    return ALIASES.get(re.sub(r"[\s.'’-]", "", term.lower()), term)


def find_evidence(requirements: list[str]) -> str:
    """Returns an answer for every requirement, in order: matching entries, a listed skill, or not listed."""
    res = []
    for req in requirements:
        term = full_name(req)
        ids = []
        points = []
        for entry in profile.entries:
            if (
                mentions(term, entry.title)
                or mentions(term, entry.summary)
                or any(mentions(term, h) for h in entry.highlights)
                or any(mentions(term, s) for s in entry.skills)
            ):
                ids.append(entry.id)
                for point in entry.highlights:
                    if mentions(term, point):
                        points.append(f"- [{entry.id}] {point}")
        if ids:
            res.append(f"{req}: evidence of experience in {', '.join(ids)}")
            res.extend(points)
        else:
            listed = False
            for group in profile.skills.values():
                for skill in group:
                    if mentions(term, skill):
                        listed = True
            if listed:
                res.append(f"{req}: one of Travis's listed skills, not tied to a specific project here")
            else:
                res.append(f"{req}: not listed in this profile, so worth asking Travis")
    return "\n".join(res)
