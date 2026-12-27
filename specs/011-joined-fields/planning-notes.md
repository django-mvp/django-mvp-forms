# FS-011 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/011-floating-labels-and-joined-inputs/planning-notes.md (the opening, the maintainer's rulings and five of the notes written while specifying; the rulings and two of the notes are also FS-010's; the other three notes are FS-010's)

The notes for research and planning, in their own words, grouped by topic. Each keeps its own references, which are to the old 011 files linked above; FR-005, FR-006 and FR-016 are 011's requirements, and #16 and #18 this repository's issues. Three notes on floating labels alone are in FS-010's planning-notes.md.

From 011. Notes for whoever plans and builds this feature. They say things about how, which the
specification does not. The plan answers each one by name.

## From the maintainer

These are standing rulings for this repository. They are paraphrased, not quoted.

Class policy, as ADR 0003 has it: daisyUI component classes and modifiers for every input, button
and component, and plain Tailwind layout utilities only where daisyUI has no component for the
job. The package ships no stylesheet and defines no classes. A host page on daisyUI's documented
CDN install needs no build step.

Pack templates are plain Django templates. They never use django-cotton or daisy-cotton, which
are for the demo project's own pages only. `{% include %}` is fine inside the pack.

The package never depends on django-mvp at runtime and never imports from it.

Size, colour and variant are stated through `FormChoices` on `helper.daisyui` and through the
`Choice` layout object (ADRs 0019 to 0022). A new kind of input takes them by adding its rows to
`Modifiers`.

There is no support for migrating layouts from other packs. Fields and widgets beyond the roadmap
arrive as needed, and not through this feature.

Each feature adds its own demo page or pages where it changes what a person sees, and its own
entry in the README's public surface.

Nothing under `.github/` is changed by this work.

## From writing the specification: the join

From 011.

`floating-label` and `join`, `join-item`, `join-vertical` and `join-horizontal` are already in
`tests/data/daisyui-classes.txt`.

In daisyUI 5 a `join` sets its corner variables on its direct children. A member's input has to
be a direct child of the join for the corners to square off, so a member cannot be drawn inside
a frame of its own within the join. ADR 0026 records the same for a field with buttons.

The existing join in `daisyui/field_body.html` carries `w-full`, and ADR 0007 puts `w-full` on
every text-like input. A select for a country code beside a text input for the number should not
each take half the width. If sharing the width needs a layout utility that is not yet in the class
test, ADR 0003 has it added there by name. #16 and #18 are open on which utilities are allowed.

ADR 0005 keeps Django's ids for help text and errors, and Django writes `aria-describedby` on
each input itself. FR-016 should need no new id, only each member's help text and error element
drawn under the join with the ids they already have.

Decision records are expected for the floating label as a new kind of choice, including the
fallback for a disabled field, and for the joined group as a second layout object the package
defines. `decisions.md` D2, D4, D6 and D7 hold the reasoning.
