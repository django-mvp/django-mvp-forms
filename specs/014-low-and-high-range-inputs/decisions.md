# FS-014 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/010-rating-and-range-inputs/spec.md (User Story 4 and FR-027 to FR-030, which the section below checks against the code; none of their text is copied here, and FR-030's demo page is FS-028's)

FR numbers below are those of the old specification linked above.

The old folder's research, decisions and planning notes hold no section on the range inputs. The story was added to the old specification after the widgets were built ("Test and document range inputs and selects that show their label with labels off", a8ec14b), and the reasoning behind them is recorded in [ADR 0062](../../docs/adr/0062-a-range-is-one-widget-with-three-layouts.md), whose decisions are summarised in [spec.md](spec.md). This file records where the code and the old text differ.

## Where the code differs

Checked against the code at the source commit.

- **With labels off, the two frames do not stack** (FR-028: "side by side on a wide screen and one above the other on a narrow one"). In a form that draws no labels, the default layout is `<div class="grid gap-2" style="grid-template-columns: 3fr 2fr">` at every width, and the first frame, which holds the field's label, takes three parts of the row (`mvp_forms/templates/mvp_forms/widgets/range.html`, the `widget.unlabelled` branch). A joined range gives its first frame `flex: 3 1 0%` and its second `flex: 2 1 0%` in the same case. Both came with the labels-off story in a8ec14b. The stacking FR-028 describes holds when labels are drawn.
- **Sizes are written in `style` attributes** (ADR 0062). The template holds five: `contain: inline-size` on a compact frame and on a joined row, the 3 to 2 grid with labels off, the share of the row each joined frame takes, and the margin and border around a compact range's separator. A Content Security Policy whose `style-src` forbids inline styles drops them, and the parts lose their proportions and their separator (https://github.com/django-mvp/django-mvp-forms/issues/339, which counts four).
- **"Range" names two things.** The glossary in `CONTEXT.md` defines a range as the drawing of a number field as daisyUI's slider (FS-009) and has no entry for these widgets, while the README's "Range inputs", the README's row for `mvp_forms/widgets/range.html` ("A range drawn by `RangeInput` …") and ADR 0062's title ("A range is one widget with three layouts") call the widget of two ends a range.
- **No test passes the widgets to django-filter** (US4 and FR-027: "so it can be passed to django-filter's `RangeFilter` and `DateFromToRangeFilter`"). `tests/test_widgets.py::TestRangeInput::test_decompress_reads_a_pair_a_slice_or_nothing` reads a `slice`, and no test builds a `FilterSet`, submits one end empty or draws the README's example, although django-filter is installed with the development dependencies (the demo project's settings load it). The default en dash and the names "From" and "To" are drawn and not asserted either.
- **The point input's ends and the range's have drifted** (ADR 0062: "The point input already draws two ends in two frames that show their names, so the default layout is that one"). `RangeInput.get_context` and `PointInput.get_context` each move a part's classes onto its frame, and the range writes its ends' names in `text-base-content` while the point input writes them in daisyUI's faded label colour (https://github.com/django-mvp/django-mvp-forms/issues/348).
