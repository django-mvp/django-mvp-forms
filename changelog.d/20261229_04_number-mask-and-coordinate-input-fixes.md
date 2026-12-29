### Fixed

- A number mask whose thousands separator is a full stop drops the separator only where it groups digits by threes. Without IMask running, `12.5` and `1234.5` are no longer read as `125` and `12345`, and are sent to the field as typed.
- `LatitudeField`, `LongitudeField` and `PointField` draw an initial value that has more decimal places than the field takes rounded to the field's places, so a form sent back untouched is valid and reports no change. Zeros that pad a typed number, as in `45.1000000`, no longer count as decimal places.
