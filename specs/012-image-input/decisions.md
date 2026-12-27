# FS-012 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/002-choice-boolean-file-inputs/spec.md (User Story 8 and FR-024 to FR-026, which the section below checks against the code; none of their text is copied here, and FR-027, the demo page, is FS-028's)

FR numbers below are those of the old specification linked above.

The old folder's research and decisions hold no section on the image input. The story was added to the old specification after the widget was built ("Test and document the image input, and add its story to the file input spec", d115632), and the reasoning behind it is recorded in [ADR 0060](../../docs/adr/0060-an-image-input-draws-its-thumbnail-from-its-options.md), whose decisions are summarised in [spec.md](spec.md). This file records where the code and the old text differ.

## Where the code differs

Checked against the code at the source commit. Each item names the old text that no longer matches, or that the code does not yet bear out, and what the code does.

- **Every scenario of the old story holds.** `ImageInput` (`mvp_forms/widgets.py`), `mvp_forms/templates/mvp_forms/widgets/image.html` and `mvp_forms/static/mvp_forms/image-input.js` do what User Story 8 and FR-024 to FR-026 say, and `tests/test_widgets.py`, `tests/test_pack/test_file_inputs.py` and `tests/test_image_input_e2e.py` pin each scenario.
- **`horizontal` and `align` are refused when given a value they cannot take, and nothing tests what they do** (FR-026: each option "MUST … change only what Story 8 says of it"; the story itself says nothing of either). The template sets the thumbnail beside the input with `flex-row flex-wrap`, so the input falls under it where there is no room, and the alignment with `items-start`, `items-center` or `items-end`; `TestImageInput.test_a_value_an_option_cannot_take_raises_naming_it` covers the refusal only.
- **The thumbnail's size is an inline style** (FR-026's `aspect_ratio` and `height`). It is written into the `style` attribute, as ADR 0060 decided, so a Content-Security-Policy that forbids inline style attributes loses it: https://github.com/django-mvp/django-mvp-forms/issues/339.
- **The status line is shown as it is written** (FR-025: "say that the form must be saved for a change to take effect"). The line is a polite live region that is un-hidden at the moment its text is set, so a screen reader may miss the first announcement: https://github.com/django-mvp/django-mvp-forms/issues/346.
