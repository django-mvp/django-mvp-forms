### Fixed

- Once a Tom Select control starts, the `<select>` it replaces is hidden from assistive technology with `aria-hidden="true"`. Tom Select moves the field's label to its own combobox, so the select was left in the accessibility tree with no name, and a screen reader reading line by line could land on it. This covers the package's `TomSelect` and `TomSelectMultiple` widgets and the controls django-tomselect starts, such as the country and time zone selects. The select gets its name back if its control is destroyed.
