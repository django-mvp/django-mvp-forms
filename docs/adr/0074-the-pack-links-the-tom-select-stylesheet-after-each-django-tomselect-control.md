# ADR 0074 — The pack links the Tom Select stylesheet after each django-tomselect control

**Status:** accepted, supersedes part of [ADR 0055](0055-one-stylesheet-draws-tom-select-controls-from-either-source.md)

## Decision

When the pack draws a django-tomselect control, or a multi-widget with one among its parts, it
writes `<link rel="stylesheet" href="…/mvp_forms/tomselect.css">` straight after what
django-tomselect draws. It writes none for any other field. The package's own Tom Select widgets
still bring the stylesheet through their media.

Everything else ADR 0055 decided still holds. The stylesheet styles only Tom Select controls, names
no colour of its own, and is never shared with another package. The pack's own templates still
define no class.

Article XIV of the constitution was amended in the same change.

## Why

A page that drew django-tomselect's controls and did not load the stylesheet was broken, not
merely plain. daisyUI's `select` sets `overflow: hidden`, Tom Select builds its dropdown inside
the wrapper that carries that class, so no result could be seen or clicked. A single control drew
two carets, and the line django-tomselect announces a choice in showed on the page. The pack wrote
the class that caused all three, so it has to bring the rules that undo it.

Packages that draw their fields with django-tomselect's widgets, such as
django-controlled-vocabularies, made the gap wider: a developer using one of them may never know
django-tomselect is involved, so an instruction to load our stylesheet for django-tomselect
never reaches them.

The link is written after the control, inside the field, so it reaches a page however the form is
drawn, including in content htmx swaps in. A browser fetches the file once however many links a
page holds. A link inside `<body>` is allowed by HTML for a stylesheet.

## Revisit if

django-tomselect stops building its dropdown inside the element that carries daisyUI's `select`
class, or daisyUI stops hiding what overflows a select, so that a control works without the file.
