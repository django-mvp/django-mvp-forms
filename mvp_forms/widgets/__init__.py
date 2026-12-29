"""Widgets for IMask masks, Tom Select controls, choice layouts and counts.

Each family of widgets is a module of this package, and every name is imported
here, so ``from mvp_forms.widgets import X`` names any of them. Each mask widget
writes its options on the input as JSON in ``data-imask``, and a Tom Select
widget writes its settings as JSON in ``data-tom-select``; the script named in
the widget's media hands them to IMask or Tom Select. The scale, pill, chip and
card widgets draw the choices of a radio or checkbox group as large toggles.
"""

from mvp_forms.options import Check
from mvp_forms.widgets.choices import (
    CardChoices,
    CardSelect,
    CardSelectMultiple,
    ChipSelect,
    ChipSelectMultiple,
    ChoiceLayout,
    FoldedChoices,
    PillSelect,
    PillSelectMultiple,
    ScaleSelect,
)
from mvp_forms.widgets.counting import (
    CharactersLeft,
    CharactersLeftInput,
    CharactersLeftTextarea,
)
from mvp_forms.widgets.image import (
    DAISYUI_MASKS,
    ImageInput,
)
from mvp_forms.widgets.masks import (
    LETTERS,
    SHAPES,
    CoordinateMaskInput,
    DynamicMaskInput,
    EnumBlock,
    MaskBlock,
    MaskInput,
    NumberMaskInput,
    PartialDateMaskInput,
    PatternBlock,
    PatternMaskInput,
    RangeBlock,
    RegexMaskInput,
)
from mvp_forms.widgets.parts import (
    DateRangeInput,
    DateTimeRangeInput,
    PartialDateInput,
    PartialDateSelect,
    PointInput,
    RangeInput,
)
from mvp_forms.widgets.tomselect import (
    TOM_SELECT_STYLESHEET,
    TimeZoneSelect,
    TomSelect,
    TomSelectMultiple,
)

__all__ = [
    "DAISYUI_MASKS",
    "LETTERS",
    "SHAPES",
    "TOM_SELECT_STYLESHEET",
    "CardChoices",
    "CardSelect",
    "CardSelectMultiple",
    "CharactersLeft",
    "CharactersLeftInput",
    "CharactersLeftTextarea",
    "Check",
    "ChipSelect",
    "ChipSelectMultiple",
    "ChoiceLayout",
    "CoordinateMaskInput",
    "DateRangeInput",
    "DateTimeRangeInput",
    "DynamicMaskInput",
    "EnumBlock",
    "FoldedChoices",
    "ImageInput",
    "MaskBlock",
    "MaskInput",
    "NumberMaskInput",
    "PartialDateInput",
    "PartialDateMaskInput",
    "PartialDateSelect",
    "PatternBlock",
    "PatternMaskInput",
    "PillSelect",
    "PillSelectMultiple",
    "PointInput",
    "RangeBlock",
    "RangeInput",
    "RegexMaskInput",
    "ScaleSelect",
    "TimeZoneSelect",
    "TomSelect",
    "TomSelectMultiple",
]
