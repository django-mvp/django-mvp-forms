### Changed

- A mask widget now refuses, when the form class is defined, a `lazy`, `pad_fractional_zeros` or `normalize_zeros` that is not `True` or `False`, an `autofix` that is not `True`, `False` or `"pad"`, a `scale` that is a boolean, and a `PatternBlock` `repeat` that is not a whole number of at least one. Each was written to the page as given and read differently by IMask.
