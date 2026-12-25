### Added

- `ToolbarDropdown` and `<c-toolbar-dropdown>` take `apply_on_change=True`, which sends the form and closes the panel as soon as a value is chosen in a select, a single-value Tom Select or a radio group. Clearing a single-value Tom Select sends the form too. A multiple-choice Tom Select, a text box and a range keep Apply. It is off by default.
