# ADR 0078 — A toolbar dropdown's panel sends the form through inline handlers

**Status:** superseded by [ADR 0084](0084-the-pack-writes-no-inline-handler.md): what the panel does stands, and is done by `mvp_forms/toolbar-dropdown.js` instead of inline handlers

## Decision

A toolbar dropdown's panel opens, closes on Escape and closes on a press outside it through the
`popover` attribute, with no script. Three things beyond that have no mechanism in HTML, and the
panel does them with inline handlers on its own elements, each written once:

- Closing the panel with different values in its own fields from those it opened with sends the
  form. Closing it with the same values sends nothing, whatever another panel holds.
- Clear empties the fields of its own panel, a Tom Select control's chosen values included, and sends
  the form.
- Apply is a submit button and sends the form.

Clear and Apply act when the pointer goes down, and the same handler serves the click, so a keyboard
press acts once. There is no script file.

This is the one place a control the pack draws sends the form. ADR 0014's rule that a pack control
never submits the form stands for tabs, accordions and modals, whose controls only show and hide.

Under a Content Security Policy that forbids inline handlers the panel still opens and closes, and
sending the form on Apply still works as a submit button does. Closing with a change, Clear and the
pointer-down action are lost, and the README says how a host project restores them, as
[ADR 0041](0041-a-policy-that-forbids-inline-handlers-is-the-host-projects-to-open.md) says for the
modal and the alert.

## Why

A filter row is for sending a form. A panel that applied nothing when a person chose a value and
pressed outside it would leave a filter that looks chosen and was never applied. HTML has no way to
send a form when a popover closes or to empty some of a form's fields. A script file would break the
promise that daisyUI alone is enough. Acting on pointer-down matters because an open floating list
closes on the same press and the panel's scroller returns under the pointer, so the release could
land elsewhere.

## Revisit if

Browsers gain an attribute that sends a form when a popover closes, or a project needs a policy that
forbids inline handlers and the loss in the paragraph above is not acceptable.
