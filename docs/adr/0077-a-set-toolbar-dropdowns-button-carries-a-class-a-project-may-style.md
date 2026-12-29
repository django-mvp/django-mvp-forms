# ADR 0077 — A set toolbar dropdown's button carries a class a project may style

**Status:** accepted; amended by [ADR 0083](0083-the-chosen-class-of-a-toolbar-dropdown-carries-the-mvp-prefix.md): the class is `mvp-toolbar-dropdown-chosen`

## Decision

The button of a toolbar dropdown that holds a field drawn with a value carries the class
`toolbar-dropdown-chosen`. The package draws nothing from it: no stylesheet of the package's names it.
A project styles a set filter its own way through it, and the package keeps the name for as long as it
keeps the toolbar dropdown's template.

The class is part of the markup contract under Article XI, alongside the template's path. The
README names it. Every other class in the dropdown's markup stays inside the markup and may change in
any release.

## Why

A set filter must be recognisable from the closed row. The package marks it with daisyUI's active
button state and daisyUI's indicator dot, and goes no further: a tinted or soft look for a set filter
is the project's to choose. A project can only choose it through a class that stays put, and Article
XI says class names inside the markup are otherwise not promised.

## Revisit if

A project needs the state itself rather than a class, such as an attribute, to style the whole
dropdown, or daisyUI gives the active state a name of its own for a button holding a value.
