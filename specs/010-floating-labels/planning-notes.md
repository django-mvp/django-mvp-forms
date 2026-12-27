# FS-010 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/planning-notes.md (three of the notes written while specifying: daisyUI's floating label as read from its stylesheet, the frame's `show_labels`, and the formset drawn as a table; the opening, the maintainer's rulings and the other notes are FS-011's)

The notes for research and planning, in their own words, grouped by topic. Each keeps its own references, which are to the old 011 files linked above. The opening and the maintainer's standing rulings, which the source says are paraphrased, not quoted, are in FS-011's planning-notes.md.

## daisyUI's floating label

From 011, its notes written while specifying.

daisyUI 5's floating label was read from its CDN stylesheet. The wrapper is a `<label
class="floating-label">` holding a `<span>` and the input. The span is transparent while an
`input` or `textarea` inside shows its placeholder, and is shown at the edge on focus or once
there is a value. With no placeholder attribute the span is at the edge at all times. With a
disabled input the span is transparent in every state. Check each of these against the daisyUI
version the pack pins before building on them, because FR-006 and FR-007 rest on them.

A formset drawn as a table applies no layout and names each input by `aria-label`, so neither
part of this feature should reach it. Confirm that a form-wide floating label leaves the table
unchanged.

## The frame

From 011, its notes written while specifying.

The frame draws the ordinary label from `drawn.show_labels`, and `InlineField` already offers the
label as a placeholder and keeps one the widget sets. FR-005 and FR-006 probably reuse both.
