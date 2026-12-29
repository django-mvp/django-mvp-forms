"""Widgets for IMask masks, Tom Select controls, choice layouts and counts.

Each family of widgets is a module of this package, and every name is imported
here, so ``from mvp_forms.widgets import X`` names any of them. Each mask widget
writes its options on the input as JSON in ``data-imask``, and a Tom Select
widget writes its settings as JSON in ``data-tom-select``; the script named in
the widget's media hands them to IMask or Tom Select. The scale, pill, chip and
card widgets draw the choices of a radio or checkbox group as large toggles.
"""

from mvp_forms.options import Check as Check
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
    DAISYUI_MASKS as DAISYUI_MASKS,
)
from mvp_forms.widgets.image import (
    ImageInput,
)
from mvp_forms.widgets.masks import (
    LETTERS as LETTERS,
)
from mvp_forms.widgets.masks import (
    SHAPES as SHAPES,
)
from mvp_forms.widgets.masks import (
    CoordinateMaskInput,
    DynamicMaskInput,
    EnumBlock,
    NumberMaskInput,
    PartialDateMaskInput,
    PatternBlock,
    PatternMaskInput,
    RangeBlock,
    RegexMaskInput,
)
from mvp_forms.widgets.masks import (
    MaskBlock as MaskBlock,
)
from mvp_forms.widgets.masks import (
    MaskInput as MaskInput,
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
    TOM_SELECT_STYLESHEET as TOM_SELECT_STYLESHEET,
)
from mvp_forms.widgets.tomselect import (
    TimeZoneSelect,
    TomSelect,
    TomSelectMultiple,
)

__all__ = [
    "CardChoices",
    "CardSelect",
    "CardSelectMultiple",
    "CharactersLeft",
    "CharactersLeftInput",
    "CharactersLeftTextarea",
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
