"""Read the class lists kept in ``tests/data``."""

from pathlib import Path

DIRECTORY = Path(__file__).parents[2] / "tests" / "data"


def numbers(version):
    """Read a dotted version as a tuple of numbers, so 5.10 sorts after 5.9."""
    return tuple(int(part) for part in version.split("."))


def versions(directory=DIRECTORY):
    """List the daisyUI minor versions that have a class list, oldest first."""
    found = (
        path.stem.removeprefix("daisyui-classes-")
        for path in directory.glob("daisyui-classes-*.txt")
    )
    return sorted(found, key=numbers)


def newest(directory=DIRECTORY):
    """Name the newest daisyUI minor version that has a class list."""
    return versions(directory)[-1]


def class_list(version, directory=DIRECTORY):
    """Read the class names kept for a daisyUI minor version, such as ``5.7``."""
    path = directory / f"daisyui-classes-{version}.txt"
    if not path.is_file():
        raise LookupError(f"daisyUI {version} has no class list")
    lines = path.read_text(encoding="utf-8").splitlines()
    return {line for line in lines if line and not line.startswith("#")}
