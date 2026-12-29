### Fixed

- A disabled `PartialDateField` whose initial value is a `datetime` is valid and cleans to the date.
- `PartialDateField(empty_value=None)` cleans an empty value to `None`.
- The shape shown in a partial date input (`YYYY-MM-DD`) can be translated, and the mask shows the letters of the translation in the positions still open.
