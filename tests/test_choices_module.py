"""The old home of the modifiers, kept for one minor version."""

import importlib
import sys

import pytest

from mvp_forms import formsets, modifiers


class TestTheDeprecatedChoicesModule:
    def load(self):
        sys.modules.pop("mvp_forms.choices", None)
        with pytest.warns(DeprecationWarning, match="mvp_forms.modifiers"):
            return importlib.import_module("mvp_forms.choices")

    def test_importing_it_warns_naming_where_each_name_went(self):
        with pytest.warns(DeprecationWarning) as caught:
            sys.modules.pop("mvp_forms.choices", None)
            importlib.import_module("mvp_forms.choices")

        message = str(caught[0].message)
        assert "mvp_forms.modifiers" in message
        assert "mvp_forms.formsets" in message

    def test_every_name_it_lists_is_the_object_that_moved(self):
        old = self.load()

        for name in old.__all__:
            moved = getattr(modifiers, name, None) or getattr(formsets, name)
            assert getattr(old, name) is moved, name

    def test_the_names_the_package_documented_are_all_still_there(self):
        old = self.load()

        for name in (
            "Choice",
            "FormChoices",
            "Modifiers",
            "InvalidChoice",
            "INHERIT",
            "write_size",
            "StackedForms",
            "TablePanel",
            "FormsetPanel",
        ):
            assert name in old.__all__
