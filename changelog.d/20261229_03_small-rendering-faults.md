### Fixed

- A floating label now carries the helper's `label_class` on its text.
- The helper's `field_class` now wraps the help text and errors with the input, so they line up under the input in a horizontal form.
- Help text is drawn under any value of the toolbar row's flag other than `True`, as its `aria-describedby` already assumed.
- A fieldset no longer leaves its legend and ids in the context of the layout objects after it.
- `apply_on_change="false"` on the `toolbar-dropdown` component no longer turns the behaviour on. The attribute takes `"true"` or `"false"` in any case and refuses other text.
