# Coordinate fields

`LatitudeField` and `LongitudeField` take a position in decimal degrees and
clean it to a `Decimal`. Their input refuses what the field would refuse as it
is typed: a value past 90 or 180, a decimal place too many, a second full stop
or a letter. `PointField` is the two together, and cleans the pair to WKT text
with its spatial reference in front, `SRID=4326;POINT(-0.1278 51.5074)`, longitude
first, which a GeoDjango `PointField` takes.

```{live-example} /examples/coordinate-fields/
:title: Defaults, a narrowed range and a point

../../examples/custom_fields/coordinate_fields.py
```

| Option | What it does |
| --- | --- |
| `min_value`, `max_value` | The narrowest range accepted, inside -90 to 90 or -180 to 180. |
| `decimal_places` | The most decimal places accepted. Six by default. |

The input is masked with IMask, which the host project loads.

## In a formset, and in a modal

A latitude and a longitude work in a row added to a formset in the browser,
with no script of yours. Adding the row is the page's own work, and this page
does it with a few lines of its own.

```{live-example} /examples/coordinate-rows/
:title: Stations, with rows you can add

../../examples/custom_fields/coordinate_rows.py
../../templates/demo/examples/rows_formset.html
```

The same field in a modal opens with the page's button. It is drawn open, with
its error inside, when the form comes back with one.

```{live-example} /examples/coordinate-modal/
:title: A point in a modal

../../examples/custom_fields/coordinate_rows.py
../../templates/demo/examples/modal_form.html
```
