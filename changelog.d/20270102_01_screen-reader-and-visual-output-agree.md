### Fixed

- A required checkbox group, and any required group in a form that sets `use_required_attribute = False`, now tells assistive technology it is required, with a visually hidden "required" in its legend, or ", required" at the end of its `aria-label` when labels are off.
- Each help text and error message under a joined group of several fields now starts with its member's label, so a sighted person can tell which box it belongs to.
- With the helper's `form_show_errors` off, an input with errors is no longer marked `aria-invalid`, since nothing on the page says why. Tabs, accordion groups and modals still mark or open for the error, because they now ask the form rather than read the drawn fields.
- Every input in a table formset row is now described by the row's form-wide errors. The description used to sit on the `<tr>`, where screen readers do not announce it.
- The image input's status line stays on the page, empty until there is something to say, so a screen reader hears its first message.
