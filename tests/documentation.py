"""The documentation as one text, for tests that read the examples and tables in it."""

import re
from pathlib import Path

ROOT = Path(__file__).parents[1]
README = ROOT / "README.md"
GUIDES = ROOT / "docs" / "developer"
HEADING = re.compile(r"^(#{1,4}) ", re.M)


def deepen(text: str) -> str:
    """Return a guide with every heading two levels deeper, outside code fences.

    A guide's title is a first-level heading and the README's sections are
    third-level, so the tests that find an example by its heading read both the
    same way.
    """
    lines = []
    fenced = False
    for line in text.split("\n"):
        if line.startswith("```"):
            fenced = not fenced
        if not fenced and HEADING.match(line):
            line = "##" + line
        lines.append(line)
    return "\n".join(lines)


def documentation() -> str:
    """Return the guides, then the README, as one text."""
    guides = (deepen(path.read_text()) for path in sorted(GUIDES.glob("*.md")))
    return "\n".join([*guides, README.read_text()])
