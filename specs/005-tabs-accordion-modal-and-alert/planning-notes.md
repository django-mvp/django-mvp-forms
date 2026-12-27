# FS-005 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/005-container-layout-objects/planning-notes.md (all of it)

The maintainer's notes for research and planning, in his words, grouped by topic: each note was written on one topic and keeps its own heading. Each keeps its own references, which are to the old 005 files linked above; FS-001 there names the specification that is now FS-001 (the template pack), and #16, #18, #46 and #47 are this repository's issues.

From 005. Rulings given when the specification was approved on 2026-10-03. They say how to build the feature, which `spec.md` deliberately does not. The plan for the build has to answer each note by name.

## Script-free mechanisms first, an inline handler only where there is none

Build each of these from daisyUI's script-free mechanisms wherever one exists: radio-driven tabs, a radio or `details` accordion, and the `dialog` element closed by a form with the dialog method. Use an inline handler only where no script-free mechanism exists, and say so in the decision record written with the build. This is the working answer to issue #47, which stays open for the maintainer to confirm.

The notes for planning in `decisions.md` list the places already known to have no script-free answer: dismissing an alert, and closing a modal that sits inside the form it belongs to, where a second form cannot be nested.

## daisyUI classes for everything daisyUI has, Tailwind layout utilities for the rest

Use daisyUI's own classes for tabs, collapse, modal, alert and every other part daisyUI covers. Plain Tailwind layout utilities are allowed only where daisyUI has nothing for the job, because daisyUI's documented CDN install loads Tailwind's browser build beside the stylesheet. This is the working answer to issues #16 and #18.

## The pack is named daisyui

The template pack's name is `daisyui`, as FS-001 decided. Templates this feature adds live under that name, and the demo pages and README use it.

## Marking every tab or group with an error stays out

Issue #46 stays open. The build opens the first tab or group holding an error and marks nothing else.
