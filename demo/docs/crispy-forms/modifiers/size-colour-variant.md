# Size, colour and variant

daisyUI gives every input a size, a colour and a variant. State one for the
whole form in `FormChoices`, and every input that has it takes it. A `Choice`
for one field overrides the form.

All three examples draw the same five fields from `base.py`.

## Size

`xs`, `sm`, `md`, `lg` or `xl`. Buttons follow the form's size. Here the notes
and the preview button each take a size of their own, in a `Choice`.

```{live-example} /examples/size/
:title: A small form with large notes and a large button

../../../examples/modifiers/size.py
../../../examples/modifiers/base.py
```

## Colour

`neutral`, `primary`, `secondary`, `accent`, `info`, `success`, `warning` or
`error`. Buttons take a colour of their own with `button_color`. `None` for one
field takes the form's colour off it.

```{live-example} /examples/colour/
:title: Primary inputs and a secondary button

../../../examples/modifiers/colour.py
../../../examples/modifiers/base.py
```

## Variant

Inputs have one variant, `ghost`. Buttons have `outline`, `soft`, `dash`,
`ghost` and `link`, stated with `button_variant`.

```{live-example} /examples/variant/
:title: Ghost inputs and an outline button

../../../examples/modifiers/variant.py
../../../examples/modifiers/base.py
```

## Every choice

Each size, each colour and each variant, stated in a `Choice` around one input
and around one button.

```{live-example} /examples/every-size/
:title: Each size on an input and a button

../../../examples/modifiers/every_choice.py
```

```{live-example} /examples/every-colour/
:title: Each colour on an input and a button

../../../examples/modifiers/every_choice.py
```

```{live-example} /examples/every-variant/
:title: The input's variant and each button variant

../../../examples/modifiers/every_choice.py
```
