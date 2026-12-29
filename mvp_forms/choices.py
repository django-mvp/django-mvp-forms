"""The old home of the modifiers and the formset panels.

The size, colour, variant, drawing and label a form states are now in
``mvp_forms.modifiers``, the formset panels in ``mvp_forms.formsets``, and the
``Choice`` layout object is in ``mvp_forms.layout``. Every name is still
importable from here for one minor version, with a ``DeprecationWarning``.
"""

import warnings

from mvp_forms.formsets import FormsetPanel, StackedForms, TablePanel
from mvp_forms.modifiers import (
    INHERIT,
    SIZE_PLACEHOLDER,
    Choice,
    FormChoices,
    Inherit,
    InvalidChoice,
    Modifiers,
    UnknownField,
    write_size,
)

__all__ = [
    "INHERIT",
    "SIZE_PLACEHOLDER",
    "Choice",
    "FormChoices",
    "FormsetPanel",
    "Inherit",
    "InvalidChoice",
    "Modifiers",
    "StackedForms",
    "TablePanel",
    "UnknownField",
    "write_size",
]

warnings.warn(
    "mvp_forms.choices has been renamed. Import the modifiers from "
    "mvp_forms.modifiers, Choice from mvp_forms.layout and the formset panels "
    "from mvp_forms.formsets. The old module is removed in the next minor version.",
    DeprecationWarning,
    stacklevel=2,
)
