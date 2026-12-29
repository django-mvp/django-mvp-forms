"""The README's list of the widgets the pack draws names every one it draws."""

import re
from pathlib import Path

from django import forms

from mvp_forms.drawing import FieldInput

README = Path(__file__).parents[2] / "README.md"
INTRODUCTION = "These inputs are drawn as daisyUI components"
BACKTICKED = re.compile(r"`([A-Za-z]+)`")
# Widgets the list names in words, as the kind of input they draw.
IN_WORDS = {
    forms.TextInput: "text",
    forms.EmailInput: "email",
    forms.URLInput: "URL",
    forms.NumberInput: "number",
    forms.PasswordInput: "password",
    forms.Textarea: "textareas",
}
# Widgets the list names that the pack draws without a daisyUI component.
WITHOUT_COMPONENT = {forms.HiddenInput, forms.MultipleHiddenInput, forms.MultiWidget}


def listed_bullets():
    """Return the bullets of the list, one string each."""
    text = README.read_text(encoding="utf-8")
    after = text.split(INTRODUCTION, 1)[1]
    bullets = []
    for line in after.splitlines()[2:]:
        if not line.startswith("- "):
            break
        bullets.append(line)
    return bullets


class TestReadmeWidgetList:
    def test_it_names_every_widget_the_pack_draws_as_a_component(self):
        bullets = " ".join(listed_bullets())
        named = set(BACKTICKED.findall(bullets))

        unlisted = []
        for widget in FieldInput.components:
            word = IN_WORDS.get(widget)
            if word is None:
                is_named = widget.__name__ in named
            else:
                is_named = re.search(rf"\b{word}\b", bullets) is not None
            if not is_named:
                unlisted.append(widget.__name__)

        assert unlisted == []

    def test_every_widget_it_names_is_one_the_pack_draws(self):
        bullets = " ".join(listed_bullets())
        listed = [getattr(forms, name, None) for name in BACKTICKED.findall(bullets)]
        widgets = [
            widget
            for widget in listed
            if isinstance(widget, type) and issubclass(widget, forms.Widget)
        ]

        undrawn = [
            widget.__name__
            for widget in widgets
            if widget not in WITHOUT_COMPONENT
            and not issubclass(widget, tuple(FieldInput.components))
        ]

        assert widgets
        assert undrawn == []
