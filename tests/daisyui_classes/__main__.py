"""Write a class list: ``uv run python -m tests.daisyui_classes 5.8``."""

import sys

from tests.daisyui_classes.writer import write_class_list

print(write_class_list(sys.argv[1]))
