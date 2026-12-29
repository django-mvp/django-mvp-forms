### Fixed

- A number mask drops its thousands separator, whichever character it is, only where it groups digits by threes. Without IMask running, `12.5` and `1234.5` are no longer read as `125` and `12345` where the separator is a full stop, and text the mask would not write, such as `1,2345.5` with a comma, is sent to the field as typed for the field to refuse.
- `LatitudeField`, `LongitudeField` and `PointField` draw an initial value that has more decimal places than the field takes rounded to the field's places, so a form sent back untouched is valid and reports no change. Zeros that pad a typed number, as in `45.1000000`, no longer count as decimal places, and a number too large to round is refused with the field's error.
