# ADR 0085 — A field whose errors are hidden is not announced as invalid, and a container asks the form

**Status:** accepted. Amends [ADR 0005](0005-the-ids-around-a-field-are-djangos.md),
[ADR 0016](0016-a-modal-holding-an-invalid-field-is-drawn-open.md) and
[ADR 0081](0081-every-tab-and-group-holding-an-error-is-marked.md).

## Decision

- With the helper's `form_show_errors` off, the pack removes the `aria-invalid="true"` Django
  writes on a field with errors. This is a fourth case beside the three in ADR 0005.
- A tab, an accordion group or a modal decides whether it holds an error by asking the form about
  the fields it holds, never by searching its drawn fields for `aria-invalid`. The pack's own
  `Tab`, `AccordionGroup`, `Accordion` and `Modal` ask the form they are drawn in. The originals
  from django-crispy-forms draw their template with no form, so the `{% daisyui_field %}` tag
  records the form of each field it draws, in a context variable that belongs to the thread or
  task, and the container's template asks that form, whose fields it has just drawn.
- A container still holds an error when the form does not show errors, so a modal still opens and
  a tab or group is still marked.

## Why

Issue #346: with errors off, a screen reader heard "invalid" on an input and nothing on the page
said why. The pack had already dropped the error element, the error modifier and the error id from
the description, so `aria-invalid` was the one trace left.

ADR 0016 and ADR 0081 read the attribute from the drawn markup because django-crispy-forms hands a
container's template its drawn fields and no form. Once the attribute can be removed, it is no
longer evidence of an error, so the containers need the form. The pack's own subclasses already
had it. For the originals, the form of the fields drawn last is the form of the container's own
fields, because django-crispy-forms draws a container's fields immediately before its template. A
container that holds no field asks about no field and holds no error, whatever form was drawn
before it.

## Revisit if

django-crispy-forms passes the form to a container's template, which would make the context
variable unnecessary.
