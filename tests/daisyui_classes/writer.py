"""Write the class list of a daisyUI minor version from the stylesheet it publishes."""

import json
import re
from urllib.request import urlopen

from tests.daisyui_classes.reader import DIRECTORY, numbers

TIMEOUT = 30
MINOR = re.compile(r"[0-9]+\.[0-9]+")
PATCH = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
COMMENT = re.compile(r"/\*.*?\*/", re.S)
LITERAL = re.compile(r"\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|url\([^)\"']*\)")
PRELUDE_START = re.compile(r"[};]")
NAMED_AT_RULE = re.compile(r"\s*@(?:layer|container)\b")
CLASS_SELECTOR = re.compile(r"\.(?![0-9])((?:\\[0-9a-fA-F]{1,6}\s?|\\.|[\w-])+)")
HEX_ESCAPE = re.compile(r"\\([0-9a-fA-F]{1,6})\s?")
ESCAPE = re.compile(r"\\(.)")


def class_names(stylesheet):
    r"""List the class selectors of a stylesheet with CSS escapes undone.

    Only the selector in front of each ``{`` is read, so a dot in a number, a string or
    an address in a declaration is never taken for a class, and the name after
    ``@layer`` or ``@container`` is not one either. ``.\32 xl\:btn`` reads ``2xl:btn``.
    """
    text = LITERAL.sub("", COMMENT.sub("", stylesheet))
    names = set()
    for chunk in text.split("{")[:-1]:
        prelude = PRELUDE_START.split(chunk)[-1]
        if NAMED_AT_RULE.match(prelude):
            continue
        for escaped in CLASS_SELECTOR.findall(prelude):
            unescaped = HEX_ESCAPE.sub(lambda m: chr(int(m.group(1), 16)), escaped)
            names.add(ESCAPE.sub(r"\1", unescaped))
    return names


def fetch(url):
    """Read the text at a fixed https address."""
    with urlopen(url, timeout=TIMEOUT) as response:  # noqa: S310 fixed https address
        return response.read().decode("utf-8")


def write_class_list(version, read=fetch, directory=DIRECTORY):
    """Write the class list of the newest patch release of a daisyUI minor version."""
    if not MINOR.fullmatch(version):
        raise ValueError(f"{version!r} is not a daisyUI minor version such as 5.8")
    releases = json.loads(read("https://registry.npmjs.org/daisyui"))["versions"]
    patches = [
        patch
        for patch in releases
        if PATCH.fullmatch(patch) and patch.rpartition(".")[0] == version
    ]
    if not patches:
        raise LookupError(f"daisyUI {version} has no release")
    release = max(patches, key=numbers)
    address = f"https://cdn.jsdelivr.net/npm/daisyui@{release}/daisyui.css"
    names = sorted(class_names(read(address)))
    header = (
        f"# Every class selector in daisyUI {release}'s CDN stylesheet, one per line.\n"
        f"# Source: {address}\n"
        f"# Written by: uv run python -m tests.daisyui_classes {version}\n"
    )
    path = directory / f"daisyui-classes-{version}.txt"
    path.write_bytes((header + "\n".join(names) + "\n").encode("utf-8"))
    return path
