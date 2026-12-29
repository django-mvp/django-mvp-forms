# ADR 0083 — The chosen class of a toolbar dropdown carries the `mvp-` prefix

**Status:** accepted, amends [ADR 0077](0077-a-set-toolbar-dropdowns-button-carries-a-class-a-project-may-style.md): the class is `mvp-toolbar-dropdown-chosen`

## Decision

The button of a toolbar dropdown that holds a field drawn with a value carries the class
`mvp-toolbar-dropdown-chosen`, which the package never styles and promises to projects as ADR 0077
decided. It also carries the former name, `toolbar-dropdown-chosen`, for one minor version, and a
release after that removes it. The README names the new class and says the old one is deprecated.

## Why

The README promises that the classes of the package's own a project may style are named `mvp-…`,
and the one class it documented was not. A project that styles the chosen button through the new name
never needs to change it again, and one that styled the old name has a minor version to move.

## Revisit if

A second class of the package's own is promised to projects, in which case the prefix is the rule it
follows.
