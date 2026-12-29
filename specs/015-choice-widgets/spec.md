# FS-015: Choice widgets: scale, pills, chips and cards

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G9 (daisyUI's other form components, such as rating, range, floating label and joined inputs, are reachable from a layout), G4 (The variant, colour and size of any form component can be set from Python, per form and per field, including toggles and switches), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

A select hides its choices behind a tap and a column of small radios is a poor target for a finger, so many questions read better laid out another way: a 0 to 10 rating as a row of segments with words at each end, a short set as rounded pills, a long set as chips with the rarely used ones kept behind a "More options" button, and choices that need explaining as cards with an icon and a line of description. A developer names one of seven widgets on a choice field, `ScaleSelect`, `PillSelect`, `PillSelectMultiple`, `ChipSelect`, `ChipSelectMultiple`, `CardSelect` or `CardSelectMultiple`, with the settings that layout takes, and the field is drawn with daisyUI's own markup and Tailwind's utilities, with no template, stylesheet or script of the developer's, and cleans exactly as it would with `RadioSelect` or `CheckboxSelectMultiple`. A person filling in the form taps the choice they mean, or several, sees at once which are chosen, clears a single choice through the field's own empty choice, and does all of it by keyboard or screen reader too. A choice they have chosen is never hidden. The widgets take the form's and the field's size and colour, are framed as a group with the field's label, help text and errors, and are drawn the same everywhere the pack draws a field. Only the fold needs a script, named in the chip and card widgets' media; without it every choice is shown.

## User stories

### US-1 — A developer draws a choice field as a scale, pills, chips or cards — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`recommend = forms.ChoiceField(choices=[(n, str(n)) for n in range(11)], widget=ScaleSelect(low="Not at all likely", high="Extremely likely"))`

**Acceptance scenarios**

1. **Given** a `ChoiceField` using `ScaleSelect` with words for the two ends, **When** its form is drawn, **Then** every choice that has a value is one radio input with the field's name, in the field's order, in one row, the words are drawn under the two ends of the row, and the first and last inputs are named by their end's words as well as their own label.
2. **Given** a `ChoiceField` using `PillSelect`, or a `MultipleChoiceField` using `PillSelectMultiple`, **When** its form is drawn, **Then** every choice is one radio input, or one checkbox input, with the field's name, in the field's order, each named by its label.
3. **Given** a field using `ChipSelect` or `ChipSelectMultiple`, **When** its form is drawn, **Then** every choice is one input as for pills, and a label of any length is shown in full.
4. **Given** a single-choice widget whose field has a choice whose value is the empty string, **When** its form is drawn, **Then** that choice is drawn after the others as the way to clear the field, and choosing it submits the field empty. **Given** a multiple widget with such a choice, **When** its form is drawn, **Then** it is drawn in its place among the others.
5. **Given** a form using any of the seven widgets, **When** it is submitted, **Then** `cleaned_data` holds the same value it would hold if the field used `RadioSelect` or `CheckboxSelectMultiple` with the same choices and the same submission, for a `ChoiceField`, a `MultipleChoiceField` and a `ModelChoiceField`.
6. **Given** a bound or initial value, **When** the form is drawn, **Then** the inputs of the chosen choices are checked.
7. **Given** grouped choices, **When** the form is drawn, **Then** the choices are drawn in the field's order and the names of the groups are not drawn.
8. **Given** a widget made with a setting it does not have, **When** it is made, **Then** a `TypeError` names the setting. **Given** a value a setting cannot take, **When** the widget is made, **Then** a `ValueError` names the setting.
9. **Given** a class or another attribute set in the widget's `attrs`, **When** the form is drawn, **Then** it is written on every input, after the layout's own classes.
10. **Given** any of the seven widgets, **When** it is drawn through `{{ form|crispy }}`, `{% crispy form %}`, `|as_crispy_field`, a formset stacked or as a table, or inside a `Row`, a `Fieldset`, a `Tab`, an `AccordionGroup`, a `Modal`, `InlineRadios` or `InlineCheckboxes`, **Then** it is drawn the same, and a host project can replace any of its templates as it replaces any template of the pack.
11. **Given** a form drawn with Django's own form rendering and no crispy-forms, **When** it is drawn, **Then** the widgets draw their inputs, labels, extras and button, without the size, colour and frame the pack adds.
12. **Given** a form using none of the seven widgets, **When** it is drawn, **Then** no class of these widgets is written, and the scale and the pills name no script in the form's media.

### US-2 — A developer explains each card with an icon, a short line and a description — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`plan = forms.ChoiceField(choices=PLANS, widget=CardSelect(descriptions={"basic": "One user."}, icons={"basic": mark_safe(USER_ICON)}, columns=2))`

**Acceptance scenarios**

1. **Given** a field using `CardSelect` or `CardSelectMultiple` with a description, an icon and a short line for some choices, **When** its form is drawn, **Then** every choice is one input inside a card that holds its label and the extras given for that choice, and a choice given none is drawn with its label alone.
2. **Given** a choice whose label is empty, **When** its card is drawn, **Then** it draws no name line, so its description stands alone in the card.
3. **Given** an icon marked safe, **When** the card is drawn, **Then** it is drawn as markup. **Given** a description, a short line or an icon holding an angle bracket and not marked safe, **When** the card is drawn, **Then** it is escaped.
4. **Given** `columns` of 1, 2 or 3, **When** the form is drawn on a wide screen, **Then** at most that many cards sit side by side, and on a narrow screen one does. **Given** no `columns`, **When** the form is drawn, **Then** two sit side by side. **Given** any other number, **When** the widget is made, **Then** a `ValueError` names `columns`.
5. **Given** extras keyed by a value the field does not offer, **When** the form is drawn, **Then** that value is passed over without an error. **Given** a `ModelChoiceField` or a `ModelMultipleChoiceField` with extras keyed by primary key, or a field whose values are not text with extras keyed by text, **When** its form is drawn, **Then** the extras apply to the right choices.
6. **Given** a card, **When** it is drawn, **Then** its input is named by the card's label, which holds the choice's label and its extras, and carries no `aria-label` of its own.

### US-3 — A developer places the mark of a card at its start — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

A list of plans or of permissions, where the radio or checkbox is the first thing a person looks for.

**Acceptance scenarios**

1. **Given** a card widget with `mark="start"`, **When** its form is drawn, **Then** each card holds its input first, then its text, then its icon where one is given.
2. **Given** a card widget with `mark="end"`, or with no `mark`, **When** its form is drawn, **Then** each card holds its icon where one is given, then its text, then its input.
3. **Given** a card widget given a `mark` other than `"start"` or `"end"`, **When** the widget is made, **Then** a `ValueError` names `mark`.

### US-4 — A developer keeps the rarely used choices of a chip or card widget behind a button — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`interests = forms.MultipleChoiceField(choices=INTERESTS, widget=ChipSelectMultiple(show=["cycling", "cooking"]))`

**Acceptance scenarios**

1. **Given** a chip or card widget given the values that stay on show in `show`, **When** its form is drawn, **Then** every choice is drawn in the one row or grid in the field's order, those not named and not chosen are marked as folded, and a button, hidden in the markup, follows the choices in the same row or grid, drawn as a chip for chips and as a card-shaped tile for cards.
2. **Given** a chip or card widget whose `show` is set on the form's own copy of the widget in its `__init__`, or changed there in place, **When** the form is drawn, **Then** the fold follows what was set for that form alone, and another form made from the same class is not affected.
3. **Given** a chip or card widget given `fold_label`, **When** its form is drawn, **Then** the button shows a plus sign and those words. **Given** no `fold_label`, **When** its form is drawn, **Then** it shows a plus sign and the package's translatable "More options".
4. **Given** a chosen choice whose value is not in `show`, **When** the form is drawn, **Then** it is on show and not marked. **Given** every folded choice is chosen, **When** the form is drawn, **Then** no button is drawn.
5. **Given** no `show`, or a `show` that names every choice, **When** the form is drawn, **Then** nothing is marked and no button is drawn. **Given** a `show` that names no choice the field offers and nothing chosen, **When** the form is drawn, **Then** nothing is folded.
6. **Given** a single-choice widget with a choice whose value is the empty string, **When** the form is drawn, **Then** that choice is never folded and is drawn outside the row or grid.
7. **Given** values in `show` that the field does not offer, or a `ModelChoiceField` or a `ModelMultipleChoiceField` whose `show` holds primary keys, **When** the form is drawn, **Then** an unknown value is passed over without an error and the fold applies to the right choices.
8. **Given** a `show` replaced by something that is not a collection of values, **When** the form is drawn, **Then** a `ValueError` names `show`.
9. **Given** a chip or card widget, **When** its media is read, **Then** it names `mvp_forms/choice-fold.js` and nothing else, once for a form of several such widgets.

### US-5 — A developer's choice widgets take the form's size and colour, and are framed as a group — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a form that states a size, **When** a scale, pills or chips are drawn, **Then** every input carries daisyUI's button size modifier, such as `btn-sm`. **Given** the same for cards, **When** they are drawn, **Then** the size is the mark's, as a radio's or a checkbox's.
2. **Given** a form that states a colour, **When** a scale, pills or chips are drawn, **Then** every input carries the colour as Tailwind's `checked:` utilities, such as `checked:bg-primary`. **Given** the same for cards, **When** they are drawn, **Then** the card's edge and tint take it through `has-checked:` utilities and the mark takes it as a radio or checkbox does.
3. **Given** a field that states its own size and colour in a form that states others, **When** it is drawn, **Then** the field's own win.
4. **Given** a form that states no size or colour, **When** a widget is drawn, **Then** no size or colour is written, and a chosen card's edge and tint are drawn in the primary colour.
5. **Given** a field in error, **When** it is drawn, **Then** it takes the error colour in place of the stated one, a card's edge and mark included, keeps its size, and every input is `aria-invalid`; no input of a field that is not in error is.
6. **Given** a variant stated for the form, **When** a widget is drawn, **Then** the variant is passed over. **Given** a variant stated for the field, **When** it is drawn, **Then** `InvalidChoice` is raised with `kind="variant"`. **Given** a drawing stated for the field, **When** it is drawn, **Then** `InvalidChoice` is raised with `kind="drawing"`.
7. **Given** any of the widgets, **When** it is drawn by the pack, **Then** its choices are one fieldset named by a legend holding the field's label and, for a required field, the required marker, with the help text and the errors describing it, every input disabled when the field is, and with labels off the group named by an `aria-label`.
8. **Given** a scale, pills or chips, **When** they are drawn, **Then** no input drawn as a button is also given daisyUI's `radio` or `checkbox` class.

### US-6 — A person answers a question by tapping a choice — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** any of the widgets, **When** a person taps or clicks a choice, **Then** it is shown as chosen and, for a single-choice widget, the choice chosen before is not.
2. **Given** a multiple widget, **When** a person taps a chosen choice, **Then** it is no longer chosen.
3. **Given** a single-choice widget with a way to clear it, **When** a person chooses it and submits, **Then** no other choice is shown as chosen and the form receives the field empty.
4. **Given** any of the widgets, **When** a person uses only a keyboard, **Then** they reach the group with the Tab key, move between the choices of a single-choice widget with the arrow keys, choose and unchoose with the space bar, and see where the focus is at every step.
5. **Given** a screen reader, **When** a person reaches a widget, **Then** it announces the group's label, each choice's label and whether it is chosen, and for a scale the words of its ends with the first and last choices.
6. **Given** a chip with a long label, **When** it is drawn, **Then** the label wraps inside the chip and is the chip's whole name.
7. **Given** a disabled field, **When** a person tries to choose, **Then** no choice can be chosen.
8. **Given** a form drawn again after a failed submission, **When** the page loads, **Then** every choice the person had chosen is shown and chosen, folded or not.
9. **Given** a card with its mark at the start, **When** a person taps the card or uses the keyboard, **Then** it behaves as a card with its mark at the end.
10. **Given** each daisyUI theme the legibility check measures, **When** a widget is drawn, **Then** the text of every choice and the mark that shows a choice is chosen meet the contrast standard against the surface behind them, or are published as known exceptions.

### US-7 — A person finds a choice that is not on show — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a page that loads the form's media and a chip or card widget with folded choices, **When** the page has loaded, **Then** the folded choices that are not chosen are hidden and the "More options" button is shown after the choices.
2. **Given** that button, **When** a person presses it by touch, mouse or keyboard, **Then** the hidden choices are shown in place, in the field's order, the button goes, and the focus moves to the first choice shown.
3. **Given** a choice in the fold that the browser checked before the script ran, **When** the script runs, **Then** it stays on show, and no button is left when every folded choice is chosen.
4. **Given** a chosen choice among those shown, **When** a person changes it, **Then** the change is received by the form.
5. **Given** a page that does not load the script, **When** a person answers a chip or card field with folded choices, **Then** every choice is shown, the button is not, and they can choose any choice and submit the form.
6. **Given** a chip or card field in a formset row added in the browser, or in a form swapped into the page by htmx, **When** it arrives, **Then** its folded choices are hidden and its button works as on a field drawn with the page, independently of the other rows, with no script written by the developer.
7. **Given** a page that includes the script more than once, **When** it loads, **Then** the script acts once on each button and raises no error.
8. **Given** a disabled field with folded choices, **When** a person presses the button, **Then** the folded choices are shown so they can be read, and none can be chosen.

## Behaviour

### The widgets

- `ScaleSelect`, `PillSelect` and `PillSelectMultiple` build on `ChoiceLayout`; `ChipSelect` and `ChipSelectMultiple` on `FoldedChoices`; `CardSelect` and `CardSelectMultiple` on `CardChoices` (`mvp_forms/widgets/choices.py`). The single-choice widgets are subclasses of `forms.RadioSelect` and the multiple ones of `forms.CheckboxSelectMultiple`, so the field validates and cleans as with Django's widget of the same kind. They work on every field Django draws with a radio or checkbox group, `ChoiceField`, `TypedChoiceField`, `ModelChoiceField` and their multiple forms. A scale holds one value, so it has no multiple widget (ADR 0070).
- Each draws with its own template: `mvp_forms/widgets/scale.html`, `pills.html`, `chips.html`, `cards.html`, and `card_option.html` for one card. The three mixins are public for a project that writes a choice widget of its own in the same shape: a subclass of `ChoiceLayout` sets `choice_component` and `input_classes`, and a subclass of one of the seven is drawn as its parent is.
- `ChoiceLayout.get_context` lists the choices in the field's order with the names of groups left out, and for a single-choice widget sets the choice whose value is the empty string apart as `clearing`, drawn after the others; a multiple widget draws it as any other, and a choice whose value is `0` is an ordinary choice. A field with no empty choice offers no way to clear it. Django drops the empty label of a `ModelChoiceField` drawn as a radio group unless the model field has `blank=True`.
- `ChoiceLayout.create_option` writes the layout's `input_classes` before the developer's own classes and, except on a card, an `aria-label` holding the label as plain text (`ChoiceLayout.plain_text`). A scale, the pills and the chips are inputs drawn as daisyUI's `btn`: a scale as `join-item` segments of one `join`, pills as `rounded-full` toggles in a wrapping row, a chosen multiple pill with a tick before its label, chips as taller `rounded-3xl` toggles whose label wraps, and a chip that clears as `btn-dash` with quieter text.
- `ScaleSelect(attrs=None, choices=(), *, low="", high="")` draws its words under the row, hidden from assistive technology, and `ScaleSelect.get_context` names the first and last inputs by them through `aria-labelledby`, by ids built from the widget's `id`. A scale with no words draws none and names its inputs by their labels alone; a scale of one choice is named by both ends; the clearing choice is not an end. A scale draws one row of as many segments as it has choices, and the README recommends it for an ordered set of up to eleven, since segments narrow as their number grows; it and the pills are for short labels, and a long label does not wrap in a pill.
- A field with no choices is drawn with its frame and no inputs, and a chip or card widget then draws no button.
- Every setting is keyword-only. `Check.of_type`, `Check.one_of` and `Check.values` raise a `ValueError` naming the setting for a value it cannot take; a setting a widget does not have raises Python's `TypeError`, which names it.

### Cards

- `CardChoices` takes `descriptions`, `icons` and `meta`, each a mapping from a choice's value to its extra, read by the value as text by `CardChoices.extra_of`, so a `ModelChoiceField` is keyed by primary key and an unknown value is passed over. A text not marked safe is escaped; an icon is drawn as the markup given, so the developer marks it safe, and the package names no icon set.
- A card is a `label` drawn as `card card-border` on `base-100` with a `base-300` edge, holding the input drawn as daisyUI's `radio` or `checkbox` as its round or square mark, a square icon tile, the short line in small capitals, the label in bold where it is not empty, and the description in softer text. A chosen card takes the colour's edge and tint, and its icon tile fills with the primary colour; a card whose input is disabled is faded.
- `columns` (1, 2 or 3, default 2) chooses the grid on a wide screen; on a narrow one a card sits alone. `mark` (`"end"` or `"start"`, default `"end"`) puts the input after the text with the icon first, or before the text with the icon last.

### The fold

- `FoldedChoices` takes `show`, the values that stay on show, read as text, and `fold_label`. A choice is folded when `show` is set, its value is not in it and it is not chosen; when no choice would stay on show, none is; the clearing choice never is. `FoldedChoices.__deepcopy__` and `CardChoices.__deepcopy__` copy `show` and the mappings, so changing them on a form's copy of the widget changes that form alone.
- Every choice is drawn in one row of chips or grid of cards marked `data-choice-row`, a folded one carrying `data-choice-folded`, followed when anything is folded by a `<button type="button">` with `hidden` and `data-choice-more`, holding a plus sign hidden from assistive technology and the words (ADR 0070).
- `mvp_forms/static/mvp_forms/choice-fold.js`, named in the media of the chip and card widgets and nowhere else, hides on load the marked choices that are not chosen and shows the button; a choice already chosen loses its mark, and the button goes when nothing is left folded. A click shows the hidden choices in place, removes the button and moves the focus to the first choice shown. It acts once however often the page includes it, listens for clicks on the document and watches for added content, so a formset row (FS-007) or content swapped in by htmx is folded as it arrives, and it uses no inline script or handler. Without it every choice is shown and the button stays hidden.
- `{% crispy form %}` writes the form's media inside the form; `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write none, so the page renders `{{ form.media }}` or loads the script itself.

### Size, colour and the frame

- `FieldInput.component_of` (`mvp_forms/drawing.py`) reads a choice widget's `choice_component`, `choice-button` or `choice-card`, before it matches by class, so these widgets are never drawn as a `radio` or `checkbox`. `FieldInput.choice_widget` draws a copy whose context `FieldInput.add_choice_context` fills with the classes resolved for each input, the clearing one included, and for a card's label; the field's own widget is not changed.
- The size of a scale, pills and chips is `Modifiers.sizes["choice-button"]`, `btn-xs` to `btn-xl`; their colour is `Modifiers.colors["choice-button"]`, `checked:` utilities, because daisyUI has no modifier that colours a checked button. A card has no size of its own (`FieldInput.own_kinds`): its mark takes the `radio` or `checkbox` size and colour (`FieldInput.mark_component`), and its edge and tint take `Modifiers.colors["choice-card"]`, `has-checked:` utilities, or `CardChoices.edge_classes` in the primary colour when no colour is stated. A field in error takes the error colour and no other (`FieldInput.choice_colors`). The class test accepts these state utilities by name in `LAYOUT_UTILITIES` (`tests/test_pack/test_independence.py`), and a class that is neither daisyUI's nor listed still fails (ADR 0070, extending ADRs 0003 and 0020).
- No variant: a form's variant is passed over and a field's is refused, as for a rating (FS-009). A drawing is refused because `FieldInput.drawings_of` gives no drawing to a widget with a template of its own (FS-006).
- The widgets carry Django's `use_fieldset` as subclasses of `RadioSelect` and `CheckboxSelectMultiple`, so `FieldInput.is_group` frames them as a group: a legend with the label and required marker, the help text and errors describing it, `aria-invalid` and `disabled` on every input (FS-001).
- The legibility catalogue measures a chosen choice button and a chosen card, its mark and the text on its tint, in every colour (FS-026).
- The widgets add no field, model, view, URL, stylesheet or dependency, and a form that uses none of them is drawn as before.
- The demo project shows the widgets on its Choice widgets page, under Custom widgets (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **Seven widgets, not drawings**: each layout has settings of its own, and a widget is where Django puts them; a drawing stated with `Choice` carries none (ADR 0070).
- **Pills and chips are separate widgets**: a pill is for a short set of short labels, a chip shows a long label and can fold.
- **A single choice is cleared by the field's own empty choice**, as a rating is, with no script and nothing a person has to know about.
- **The fold is by named values, set when the widget is made or on the form's copy, and a chosen choice is never folded.**
- **The fold is a button in the row, and the only part that needs a script**; without the script every choice is shown (ADR 0070).
- **A card's icon is markup the developer gives**, so the package names no icon set.
- **Group names are not drawn**: folding, not headings, organises a long list.
- **Size and colour, no variant, no drawing**, resolved into the widget's context from two components the widgets name (ADR 0070).
- **The look is the agreed one, within daisyUI's classes and Tailwind's utilities**, and the package adds no stylesheet.

## Out of scope

- Django's own radio and checkbox groups and their frame: FS-002 and FS-001. `InlineRadios` and `InlineCheckboxes`: FS-004.
- `Choice`, `FormChoices`, size, colour, variant and drawings, and what is refused and passed over: FS-006. The rating: FS-009.
- Formsets: FS-007. Tabs, accordion and modal: FS-005. Replacing a template: FS-027. Legibility under every theme and the check that measures it: FS-026. Tom Select controls for long lists: FS-019. The demo project's Choice widgets page: FS-028.
- A second tap on a chosen single choice that clears it; reordering the choices in the browser; folding by a count rather than by named values; hiding the other choices once one is chosen, as daisyUI's filter does; an icon set, or icons on pills, chips or a scale; headings for grouped choices; a stylesheet of the package's own; fields.

## Code

- `mvp_forms/widgets/choices.py`, `mvp_forms/options.py` (`ChoiceLayout`, `FoldedChoices`, `CardChoices`, `ScaleSelect`, `PillSelect`, `PillSelectMultiple`, `ChipSelect`, `ChipSelectMultiple`, `CardSelect`, `CardSelectMultiple`; `Check.of_type`, `Check.one_of`, `Check.values`)
- `mvp_forms/templates/mvp_forms/widgets/scale.html`, `pills.html`, `chips.html`, `cards.html`, `card_option.html`; `mvp_forms/static/mvp_forms/choice-fold.js`
- `mvp_forms/drawing.py` (`FieldInput.component_of`, `FieldInput.is_choice_layout`, `FieldInput.own_kinds`, `FieldInput.mark_component`, `FieldInput.choice_widget`, `FieldInput.add_choice_context`, `FieldInput.choice_colors`, `FieldInput.choice_input_classes`, `FieldInput.choice_label_classes`, `FieldInput.drawings_of`, `FieldInput.is_group`); `mvp_forms/modifiers.py` (the `choice-button` rows of `Modifiers.sizes` and `Modifiers.colors`, the `choice-card` row of `Modifiers.colors`)
- Tests: `tests/test_widgets.py` (`TestChoiceWidgetSettings`, `TestChoiceWidgetOptions`, `TestScaleSelectContext`, `TestFoldedChoicesContext`, `TestCardChoicesContext`, `TestChoiceWidgetsCleanData`), `tests/test_pack/test_choice_layouts.py` (`TestScaleAndPillInputs`, `TestScaleEnds`, `TestChipAndCardInputs`, `TestCardExtras`, `TestFold`, `TestPackSizeAndColour`, `TestPackErrorState`, `TestPackFramesTheGroup`, `TestPackDrawsTheWidgetAsItIs`, `TestPackMistakes`, `TestScript`), `tests/test_choice_fold_e2e.py` (`TestTapping`, `TestKeyboard`, `TestNames`, `TestLongLabels`, `TestDisabled`, `TestFoldScript`, `TestWithoutTheScript`, `TestDrawnAgain`, `TestAddedLater`, `TestDisabledFold`), `tests/test_legibility/test_catalogue.py` (`TestCatalogueChoiceWidgets`), `tests/test_pack/test_independence.py` (`LAYOUT_UTILITIES`, `TestModifierTables`); fixtures `tests/forms.py` (`ChoiceWidgetsForm`, `ChoiceWidgetLineForm`, `ChoiceFoldLineForm`, `ChoiceLongLabelForm`), `tests/legibility/catalogue.py`, `tests/template_surface.py`
- Demo: `demo/docs/custom-widgets/choice-widgets.md`, `demo/examples/custom_widgets/choice_widgets.py`
- README: "Choice widgets"; `CONTEXT.md`: "Scale", "Pill", "Chip", "Card", "Fold", "Choices on show"
- ADR: `docs/adr/0070-choice-layouts-are-widgets-whose-size-and-colour-the-pack-resolves-into-their-context.md`
