"""The Tailwind file a project imports lists every class the pack writes."""

import os
import re
import shutil
import subprocess
from os.path import relpath
from pathlib import Path

import pytest
from django.apps import apps

import mvp_forms
from mvp_forms import widgets
from mvp_forms.drawing import FieldInput
from mvp_forms.modifiers import Modifiers
from tests.states import STATES, TOOLBAR_DROPDOWN, classes_in

TAILWIND_VERSION = "4.3.2"
COLOURS = [
    "neutral",
    "primary",
    "secondary",
    "accent",
    "info",
    "success",
    "warning",
    "error",
    "base-100",
    "base-200",
    "base-300",
    "base-content",
]
# daisyUI's theme names every colour twice: the colour and the text that sits on it.
THEME = "".join(
    f"--color-{name}: #888; --color-{name}-content: #888; " for name in COLOURS
)
TEMPLATES = Path(mvp_forms.__file__).parent / "templates"
TEMPLATE_CLASS = re.compile(r"""\bclass=(["'])(.*?)\1""", re.DOTALL)
CLASS_SELECTOR = re.compile(r"\.((?:\\.|[^\s\\.,:{}>+~\[\]()])+)")
ESCAPE = re.compile(r"\\([0-9a-fA-F]{1,6}) ?|\\(.)", re.DOTALL)
TEMPLATE_CODE = re.compile(r"\{%.*?%\}|\{\{.*?\}\}|\{#.*?#\}", re.DOTALL)
# A template writes this where the pack puts the size class before it returns.
PLACEHOLDERS = {"daisyui-size"}
# Written on markup so a project can style it, or so a script can find it. Tailwind
# makes no rule for them. `peer` and `group` mark an element for a variant of another.
MARKERS = re.compile(r"(peer|group)(/\S+)?")
HOOKS = TOOLBAR_DROPDOWN | {"country-select-flag"}
# The attributes of a widget that hold classes it joins into its markup.
WIDGET_CLASS_ATTRIBUTES = ("input_classes", "clearing_classes", "edge_classes")


def python_classes():
    """Return every class the pack builds in Python rather than writes in a file."""
    written = [
        modifier
        for table in Modifiers.tables.values()
        for modifiers in table.values()
        for modifier in modifiers.values()
    ]
    written += [
        *Modifiers.labels.values(),
        *FieldInput.error_modifiers.values(),
        *FieldInput.star_classes,
        FieldInput.clearing_class,
    ]
    written += [
        getattr(widget, attribute, "")
        for widget in vars(widgets).values()
        if isinstance(widget, type)
        for attribute in WIDGET_CLASS_ATTRIBUTES
    ]
    return {name for classes in written for name in classes.split()}


def template_classes():
    """Return every class a template writes outside a tag or a variable."""
    return {
        name
        for path in TEMPLATES.rglob("*.html")
        for match in TEMPLATE_CLASS.finditer(
            TEMPLATE_CODE.sub(" ", path.read_text(encoding="utf-8"))
        )
        for name in match.group(2).split()
    }


def selector_names(stylesheet):
    """Return the class names a stylesheet has a rule for."""
    return {
        ESCAPE.sub(unescaped, escaped) for escaped in CLASS_SELECTOR.findall(stylesheet)
    }


def unescaped(match):
    """Return the character a CSS escape stands for."""
    hexadecimal = match.group(1)
    return chr(int(hexadecimal, 16)) if hexadecimal else match.group(2)


@pytest.fixture(scope="session")
def produced(tmp_path_factory):
    """Build the file the app names with Tailwind, as a project's build imports it."""
    config = apps.get_app_config("mvp_forms")
    source = Path(config.path) / config.tailwind_css
    npm = shutil.which("npm")
    if npm is None:
        message = "Node is not installed, and the Tailwind build runs on it"
        if os.environ.get("CI"):
            pytest.fail(message)
        pytest.skip(message)
    root = tmp_path_factory.mktemp("tailwind")
    install = [
        npm,
        "install",
        "--silent",
        "--no-audit",
        "--no-fund",
        f"tailwindcss@{TAILWIND_VERSION}",
        f"@tailwindcss/cli@{TAILWIND_VERSION}",
    ]
    subprocess.run(install, cwd=root, check=True, capture_output=True)  # noqa: S603
    (root / "entry.css").write_text(
        f'@import "tailwindcss" source(none);\n'
        f"@theme {{ {THEME} }}\n"
        f'@import "{relpath(source, root)}";\n',
        encoding="utf-8",
    )
    build = [root / "node_modules" / ".bin" / "tailwindcss", "-i", "entry.css"]
    built = subprocess.run(  # noqa: S603
        [*build, "-o", "out.css"], cwd=root, capture_output=True, text=True, check=False
    )
    assert built.returncode == 0, built.stderr
    return selector_names((root / "out.css").read_text(encoding="utf-8"))


def unbuilt(written, produced, daisyui_classes):
    """Return the classes written that neither daisyUI nor the file makes a rule for."""
    return {
        name
        for name in written - PLACEHOLDERS - HOOKS
        if name not in produced
        and name not in daisyui_classes
        and not name.startswith("mvp-")
        and not MARKERS.fullmatch(name)
    }


class TestTailwindSource:
    def test_every_class_in_the_templates_gets_a_rule(self, produced, daisyui_classes):
        written = template_classes()

        assert written
        missing = unbuilt(written, produced, daisyui_classes)
        assert not missing, (
            f"The templates write classes with no rule: {sorted(missing)}"
        )

    def test_every_class_built_in_python_gets_a_rule(self, produced, daisyui_classes):
        written = python_classes()

        assert "has-checked:border-primary" in written
        missing = unbuilt(written, produced, daisyui_classes)
        assert not missing, f"Python builds classes with no rule: {sorted(missing)}"

    def test_every_class_in_a_drawn_form_gets_a_rule(
        self, draw, produced, daisyui_classes
    ):
        written = set()
        for state in STATES:
            source, build, supplied = state.values
            written |= classes_in(draw(source, form=build())) - supplied

        missing = unbuilt(written, produced, daisyui_classes)
        assert not missing, f"A drawn form has classes with no rule: {sorted(missing)}"
