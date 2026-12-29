"""The toolbar dropdown's stylesheet styles only its own parts, in theme colours."""

import re
from pathlib import Path

import mvp_forms
from tests.tomselect_stylesheet import (
    COLOUR_FUNCTION,
    COMMENT,
    HEX_COLOUR,
    NAMED_COLOURS,
    QUOTED,
    WORD,
)

STYLESHEET = (
    Path(mvp_forms.__file__).parent / "static" / "mvp_forms" / "toolbar-dropdown.css"
)
OWN_CLASS = re.compile(r"\.mvp-toolbar-dropdown(?![\w-])|\.mvp-toolbar-dropdown-")
CLASS = re.compile(r"\.(-?[a-zA-Z_][\w-]*)")
VARIABLE = re.compile(r"--[\w-]+")
PROMISED = "mvp-toolbar-dropdown-chosen"


def stylesheet_text():
    return COMMENT.sub("", STYLESHEET.read_text())


def selector_lists(text):
    """Every selector list that is followed by a declaration block."""
    flat = re.sub(r"@[\w-]+[^{;]*\{", "", text)
    return re.findall(r"([^{}]+)\{", flat)


def declaration_values(text):
    return re.findall(r":\s*([^;{}]+)(?=;|\})", text)


class TestTheStylesheet:
    def test_the_package_ships_one_stylesheet_for_the_dropdown(self):
        assert STYLESHEET.is_file()

    def test_every_selector_starts_from_a_class_of_its_own(self):
        selectors = [
            selector.strip()
            for prelude in selector_lists(stylesheet_text())
            for selector in prelude.split(",")
        ]

        assert selectors
        assert [s for s in selectors if not OWN_CLASS.search(s)] == []

    def test_every_class_of_its_own_starts_with_the_prefix(self):
        text = stylesheet_text()
        own = {
            name
            for prelude in selector_lists(text)
            for name in CLASS.findall(prelude)
            if "mvp-toolbar-dropdown" in name
        }

        assert own
        assert [
            name for name in own if not name.startswith("mvp-toolbar-dropdown")
        ] == []

    def test_it_names_no_class_that_daisyui_or_tailwind_defines(self):
        named = {
            name
            for prelude in selector_lists(stylesheet_text())
            for name in CLASS.findall(prelude)
        }

        assert named
        assert [
            name for name in named if not name.startswith("mvp-toolbar-dropdown")
        ] == []

    def test_it_styles_nothing_with_the_class_a_project_styles(self):
        assert PROMISED not in stylesheet_text()

    def test_it_writes_no_colour_of_its_own(self):
        found = []
        for value in declaration_values(stylesheet_text()):
            bare = VARIABLE.sub("", QUOTED.sub("", value))
            words = {word.lower() for word in WORD.findall(bare)}
            if (
                HEX_COLOUR.search(bare)
                or COLOUR_FUNCTION.search(bare)
                or words & NAMED_COLOURS
            ):
                found.append(value)

        assert found == []
