# FS-003 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/003-structure-and-button-layout-objects/planning-notes.md (all of it)

The maintainer's notes for research and planning, in his words, grouped by topic: each note was written on one topic and keeps its own heading. Each keeps its own references, which are to the old 003 files linked above; FS-001 there names the specification that is now FS-001 (the template pack), and #8 and #18 are this repository's issues.

From 003. Rulings given when the specification was approved on 2026-10-03. They say how to build the feature, which `spec.md` deliberately does not. The plan for the build has to answer each note by name.

## Rows and columns may use Tailwind layout utilities

daisyUI has no grid component. Its documented CDN install loads Tailwind's browser build beside the stylesheet, and that provides layout utilities with no build step. So where daisyUI has no component for the job, which here means laying columns side by side, plain Tailwind layout utilities are allowed. Inputs, buttons and every other part that daisyUI does have a component for stay on daisyUI classes only. This is the working answer to issue #18, which stays open for the maintainer to confirm.

## StrictButton, Hidden and MultiField stay in this feature

All three are drawn here. If the specification for issue #8 also claims `StrictButton`, that specification drops it and this one keeps it.

## The pack is named daisyui

The template pack's name is `daisyui`, as FS-001 decided. Templates this feature adds live under that name, and the demo pages and README use it.
