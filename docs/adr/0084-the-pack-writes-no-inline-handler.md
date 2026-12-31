# ADR 0084 — The pack writes no inline handler

**Status:** accepted, supersedes [ADR 0041](0041-a-policy-that-forbids-inline-handlers-is-the-host-projects-to-open.md) and [ADR 0078](0078-a-toolbar-dropdowns-panel-sends-the-form-through-inline-handlers.md), amends [ADR 0014](0014-interactive-layout-objects-need-only-daisyui.md): the pack's templates link a script where HTML has no mechanism

## Decision

No template the package ships writes an inline event handler (an `on…` attribute). A test reads
every template and fails on one. A page whose Content Security Policy is `script-src 'self'` keeps
every control the pack draws working.

Where HTML has no mechanism of its own, the behaviour is a static script of the package's, which
the template that needs it links straight after what it draws:

- `mvp_forms/dismiss.js`: an `Alert`'s dismiss button, marked `data-mvp-dismiss`, removes the alert.
- `mvp_forms/toolbar-dropdown.js`: what ADR 0078 decides a toolbar dropdown's panel does beyond
  opening and closing. Closing it after a change sends the form, Clear empties its fields and sends
  the form, a single-choice field sends it at once under `apply_on_change`, and Clear and Apply act
  as the pointer goes down. The panel and the two buttons are found by `data-mvp-toolbar-dropdown`,
  `data-mvp-apply-on-change`, `data-mvp-toolbar-clear` and `data-mvp-toolbar-apply`. The first
  dropdown of a render links it beside the stylesheet, and no other does.

A `Modal`'s close button closes its dialog through `command="close"` and `commandfor`, with no
script. `<form method="dialog">` is not an option: the modal sits inside the form it belongs to,
and a form cannot hold another. The modal also links `mvp_forms/dismiss.js`, which closes the dialog
in a browser that has no `command` attribute, and does nothing in one that has it.

Each script listens on the document, so content added later works with no start-up, and acts once
however often a page includes it.

## Why

A project serving its pages under a Content Security Policy that forbids inline script, as
security guidance recommends, lost the modal's close button, the alert's dismiss button
and most of the toolbar dropdown. ADR 0041 left that to the host project: allow the handlers by
hash, or replace the templates. In practice a project had to work out and maintain hashes that
change with any release, or keep copies of three templates.

ADR 0014 and ADR 0041 kept the handlers so that a page loading daisyUI and nothing else would be
enough. A script the template links itself keeps that promise: the project adds nothing to its
pages, and the files come with the package's static files, which a toolbar dropdown's stylesheet
already needs.

The modal keeps a script for browsers without `command`, because a modal drawn open for an error
is not closed by Escape and has no other way to close, which is the risk ADR 0041 weighed.

## Revisit if

Every browser daisyUI supports has the `command` attribute, which lets the modal stop linking a
script, or HTML gains a way to remove an element, empty a set of fields or send a form when a
popover closes with no script.
