"""The class names of a stylesheet are read, and a list is written for a version."""

import json
import runpy
import sys

import pytest

from tests.daisyui_classes.reader import class_list
from tests.daisyui_classes.writer import class_names, write_class_list


class TestClassNames:
    def test_an_escaped_colon_is_undone(self):
        assert class_names(r".md\:flex-row { display: flex }") == {"md:flex-row"}

    def test_an_escaped_leading_digit_is_undone(self):
        assert class_names(r".\32 xl\:btn { display: flex }") == {"2xl:btn"}

    def test_a_number_with_a_decimal_point_in_a_selector_is_not_a_class(self):
        sheet = "@media (min-width: 0.5em) { .wide { top: .5px } }"

        assert class_names(sheet) == {"wide"}

    def test_a_dot_in_a_declaration_is_not_a_class(self):
        sheet = ".logo { background: url(http://www.w3.org/logo.svg) }"

        assert class_names(sheet) == {"logo"}

    def test_a_dotted_name_after_layer_is_not_a_class(self):
        sheet = "@layer daisyui.base.theme { .btn { display: flex } }"

        assert class_names(sheet) == {"btn"}

    def test_a_dotted_name_after_container_is_not_a_class(self):
        sheet = "@container card.body (min-width: 1px) { .q { top: 0 } }"

        assert class_names(sheet) == {"q"}

    def test_every_class_of_a_compound_selector_is_found(self):
        sheet = ".btn.btn-primary:hover > .icon, :where(.menu) li { color: red }"

        assert class_names(sheet) == {"btn", "btn-primary", "icon", "menu"}


class TestWriteClassList:
    def test_a_list_written_for_a_version_is_the_newest_patch_release(self, tmp_path):
        released = ["5.2.99", "5.3.0", "5.3.9", "5.3.10", "5.3.11-beta.1", "5.4.0"]
        registry = {"versions": {version: {} for version in released}}
        sheets = {
            "https://registry.npmjs.org/daisyui": json.dumps(registry),
            "https://cdn.jsdelivr.net/npm/daisyui@5.3.10/daisyui.css": ".newest {}",
            "https://cdn.jsdelivr.net/npm/daisyui@5.3.9/daisyui.css": ".older {}",
        }

        write_class_list("5.3", read=sheets.__getitem__, directory=tmp_path)

        assert class_list("5.3", tmp_path) == {"newest"}

    def test_a_minor_version_the_registry_does_not_know_is_refused(self, tmp_path):
        registry = json.dumps({"versions": {"5.2.0": {}}})

        with pytest.raises(LookupError, match=r"5\.3"):
            write_class_list("5.3", read=lambda url: registry, directory=tmp_path)

    @pytest.mark.parametrize("version", ["5.3.1", "5", "../5.3", "5.x", "5.3\n"])
    def test_a_version_that_is_not_two_numbers_is_refused_before_anything_is_read(
        self, tmp_path, version
    ):
        read = []

        with pytest.raises(ValueError, match="minor version"):
            write_class_list(
                version, read=lambda url: read.append(url), directory=tmp_path
            )

        assert read == []
        assert list(tmp_path.iterdir()) == []

    def test_a_stylesheet_that_cannot_be_encoded_leaves_the_existing_list_as_it_was(
        self, tmp_path
    ):
        path = tmp_path / "daisyui-classes-5.3.txt"
        path.write_text("btn\n")
        registry = json.dumps({"versions": {"5.3.0": {}}})
        sheets = {
            "https://registry.npmjs.org/daisyui": registry,
            "https://cdn.jsdelivr.net/npm/daisyui@5.3.0/daisyui.css": r".\d800 x {}",
        }

        with pytest.raises(UnicodeEncodeError):
            write_class_list("5.3", read=sheets.__getitem__, directory=tmp_path)

        assert path.read_text() == "btn\n"


class TestCommand:
    def test_running_it_without_a_version_prints_a_usage_line_and_exits_with_2(
        self, monkeypatch, capsys
    ):
        monkeypatch.setattr(sys, "argv", ["tests.daisyui_classes"])

        with pytest.raises(SystemExit) as raised:
            runpy.run_module("tests.daisyui_classes", run_name="__main__")

        assert raised.value.code == 2
        assert "usage" in capsys.readouterr().err.lower()
