# ADR 0082 — The widget scripts share one start-up, and the templates write no inline style

**Status:** accepted, amends [ADR 0008](0008-layouts-use-django-crispy-forms-own-layout-objects.md) for the id subclasses, [ADR 0045](0045-mask-widgets-bring-one-script-that-acts-once.md), [ADR 0051](0051-the-three-part-widgets-bring-a-script-that-needs-no-imask.md), [ADR 0054](0054-the-tom-select-widgets-bring-one-script-that-starts-controls.md), [ADR 0060](0060-an-image-input-draws-its-thumbnail-from-its-options.md) and [ADR 0062](0062-a-range-is-one-widget-with-three-layouts.md), and the tab group name in [ADR 0015](0015-a-tabs-radio-is-drawn-with-its-pane.md)

## Decision

**One start-up.** The six widget scripts no longer each carry a ready check, a document-wide
`MutationObserver` and an htmx hook. `mvp_forms/controls.js` holds them once and offers
`mvpForms.whenAdded(selector, start, stop)`: `start` is called for each matching element on the
page once it is parsed, and for each one added later, with an element inside an unsettled htmx swap
held back until it settles; `stop` is called for each one that leaves the page. Each script keeps
its own logic and registers a callback. A widget's media lists `controls.js` before its own
script, and Django's media merging puts it on the page once. A script that finds no `mvpForms`
logs one error naming `controls.js` and does nothing.

Each widget still brings its own script, as ADRs 0045, 0051 and 0054 decided; what changes is that
the scripts depend on the shared one, and a page that loads one by hand loads `controls.js` first.
The package's scripts, and the copy of Tom Select it ships, are `django.forms.Script(..., defer=True)`, so
a form's media written inside the form no longer stops the page being parsed.

**Tom Select starts once the page is parsed.** It started on `window.load`, so a select showed as a
stock select until every image had loaded. Every classic and deferred script has run by
`DOMContentLoaded`, so the control is started with the `TomSelect` the page holds then, which is
the reason ADR 0054 gave for waiting. With no `TomSelect` by `load`, one warning goes to the console.

**No inline style.** The range, the image input and the toolbar dropdown wrote `style` attributes
(ADR 0060, 0062 and the dropdown's anchor), which a Content Security Policy with no
`style-src-attr 'unsafe-inline'` blocks. The range's fixed values are Tailwind classes the package's
source lists. The thumbnail's height and ratio are written as `data-height` and `data-ratio`, and
`image-input.js` sets them with the CSSOM, which a policy does not block. The dropdown's panel is
anchored through the popover's implicit anchor, which `toolbar-dropdown.css` places it against.

**The id subclasses.** `Tab`, `TabHolder`, `AccordionGroup`, `Accordion` and `Modal`, which `mvp_forms.layout` exports in place of django-crispy-forms' own, are subclasses of them (amending ADR 0008) that draw a copy of themselves under the ids described next, so a layout shared by every request is never written. A project that imports the originals from `crispy_forms.bootstrap` is drawn as before, with the ids crispy-forms makes.

**A tab holder's radio group** is named from the form's prefix and a count over the drawing, and so
is each id a tab, accordion group, accordion, modal or collapsible fieldset makes up. It was a random
token, so a row cloned from a formset's empty form joined the radio group of the rows before it.

## Why

A page using every widget ran six document-wide observers, and a fix to one copy of the start-up had
to be made six times. A Content Security Policy that blocks inline styles is the default of
django-csp, and a package a project installs should not need it opened for markup that a class or the
CSSOM can carry.

## Consequences

A project that loads a widget script with `{% static %}` instead of the form's media loads
`controls.js` before it. A browser without anchor positioning draws a toolbar dropdown's panel
unanchored, as it did when the inline style was blocked. The thumbnail of an image input has no set
size until its script has run.
