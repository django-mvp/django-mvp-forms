# ADR 0079 — The toolbar dropdown is also a Cotton component

**Status:** accepted

## Decision

The package ships its first django-cotton component, `<c-toolbar-dropdown>`, in
`mvp_forms/templates/cotton/toolbar_dropdown.html`, for projects that have django-cotton. It takes
`field` (one bound field) or `fields` (a list or tuple of bound fields of one form), `label`, `size`,
`align`, `apply_on_change` and `id`, and draws exactly what the `ToolbarDropdown` layout object draws.

- The component's name and what it takes are public under Article XI.
- It draws through one internal template tag that builds a `ToolbarDropdown` and draws it as a crispy
  layout is drawn. The tag is internal under ADR 0058 and promised to no one.
- It raises an error that says what it needs when given no bound field, something that is not a bound
  field, or fields of more than one form.
- It adds no form of its own: the fields belong to the form the page puts around them.
- django-cotton is not a dependency and no module of the package imports it. A project without it
  uses `ToolbarDropdown`.

## Why

A list page built from a template rather than a crispy `Layout` needs the same dropdown. One drawing
in one template keeps the layout object and the component identical by construction, and keeps the
list toolbar of a project built on django-mvp from keeping a copy of the markup. Keeping the Python
internal leaves the package free to change it in any release.

## Revisit if

A second component makes a convention for components worth stating, or django-cotton changes how it
names components or scopes their context.
