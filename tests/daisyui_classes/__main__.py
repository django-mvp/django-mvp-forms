"""Write a class list: ``uv run python -m tests.daisyui_classes 5.8``."""

import sys

from tests.daisyui_classes.writer import write_class_list

if len(sys.argv) != 2:
    print(
        "usage: python -m tests.daisyui_classes <daisyUI minor version, e.g. 5.8>",
        file=sys.stderr,
    )
    raise SystemExit(2)

print(write_class_list(sys.argv[1]))
