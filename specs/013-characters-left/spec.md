# FS-013: Characters left under a text field

**Serves**: G11 (The package offers its own fields and widgets, for needs no third-party package meets, where the maintainers judge one worth sharing across projects, and each looks native beside the pack's own inputs), G3 (Labels, help text and errors are tied to their inputs the way current Django expects, so forms work with assistive technology)

Django writes a field's `max_length` on its input as the browser's `maxlength`, so a person cannot type past it, but nothing tells them how close they are: their text stops taking characters without a word, or a textarea's text holding line breaks is refused after they submit, because the browser counts a line break as one character and the form submits it as two. A developer names `CharactersLeftInput` or `CharactersLeftTextarea` as the widget of a text field with a `max_length`, and a line under the field says how many characters are left, from the start or, when the developer states `show_from`, once only that many are left. It counts down as the person types and up as they delete, shows a value already over the limit as a negative number in the error colour without cutting it, and is announced to a screen reader politely at a few moments, never on every key. The limit is the field's own `max_length` and nothing else, the textarea reads line breaks as the browser counts them, so a text the line says fits is accepted, and the line's words are the package's, translated with the plural forms of the page's language. The widgets bring one script in their media, which follows fields added to the page later; without it the field still stops at its limit. The developer writes no script, template or stylesheet, and a field that does not use the widgets is drawn as before.

## User stories

### US-1 — A developer shows how many characters are left under a field — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

`title = forms.CharField(max_length=80, widget=CharactersLeftInput)`, or `CharactersLeftTextarea(show_from=40)` for a summary.

**Acceptance scenarios**

1. **Given** a `CharField` with a `max_length` using `CharactersLeftInput`, **When** its form is drawn, **Then** the input carries the field's `max_length` as `maxlength`, and `data-characters-left-words`, which holds one sentence for each count from 0 up to the smaller of the limit and 199.
2. **Given** the same field using `CharactersLeftTextarea`, **When** its form is drawn, **Then** the textarea carries the same attributes.
3. **Given** a form with a field using one of the widgets, **When** its media is rendered, **Then** it names `mvp_forms/characters-left.js` once. **Given** a form with no such field, **When** its media is rendered, **Then** it names no script.
4. **Given** a widget made with `show_from`, **When** its form is drawn, **Then** the control carries that number as `data-characters-left-from`. **Given** a widget made without it, **When** its form is drawn, **Then** no number is written and the line is shown from the start.
5. **Given** a field with no `max_length` using one of the widgets, **When** its form is drawn, **Then** a `ValueError` is raised that names the field.
6. **Given** a `show_from` that is not a whole number above zero, or a `maxlength` in the widget's `attrs`, **When** the widget is made, **Then** a `ValueError` is raised that names `show_from` or `maxlength`.
7. **Given** a field using one of the widgets, **When** it is drawn through `{{ form|crispy }}`, `{% crispy form %}`, `|as_crispy_field` or Django's own form rendering, **Then** the same attributes are written.
8. **Given** a subclass of either widget, or a widget of the developer's own that lists `CharactersLeft` before its Django base, **When** its form is drawn and submitted, **Then** it writes the same attributes and reads line breaks as its parent does.
9. **Given** a field that does not use the widgets, **When** its form is drawn, **Then** it is drawn with the same markup as before the feature.
10. **Given** a textarea using `CharactersLeftTextarea` with a `max_length` of 5, **When** `ab`, a line break submitted as `\r\n`, and `cd` is posted, **Then** the form is valid and the cleaned value holds `ab\ncd`. **Given** a longer text, **When** it is posted, **Then** the field refuses it with its `max_length` message.

### US-2 — A person sees how many characters are left as they type — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a field drawn with the line and no `show_from`, **When** the page has loaded, **Then** a line under the field says how many characters remain.
2. **Given** such a field, **When** a person types or deletes a character, **Then** the number follows.
3. **Given** a field with `show_from`, **When** more characters than that are left, **Then** no line is shown. **When** a person types until that number or fewer are left, **Then** the line is shown. **When** they delete until more are left, **Then** it is hidden again.
4. **Given** a field with no characters left, **When** a person types or pastes more, **Then** the field takes none of it and the line says that none are left.
5. **Given** a form drawn with an initial or submitted value within `show_from` of the limit, **When** the page has loaded, **Then** the line is shown with the number left before anything is typed.
6. **Given** a field holding a value longer than its limit, **When** the page has loaded, **Then** the line says how many characters remain as a negative number, such as "-24 characters remaining", in the error colour, and the value is not cut. **Given** the value is then shortened to the limit or below, **When** the line follows, **Then** it loses the error colour.
7. **Given** a person typing characters made of two code units, such as an emoji, **When** the field fills, **Then** the line counts as the browser's limit counts and says none are left exactly when the field stops taking characters.
8. **Given** a textarea with the line, **When** a person writes text holding line breaks until the line says none are left and submits, **Then** the field accepts the text.
9. **Given** a field with the line in a formset row added in the browser, in a `Modal`, or in a form that htmx swaps into the page, **When** a person types into it, **Then** the line works as on a page loaded in full, with no script written by the developer, and a field added with a value near its limit shows the line before anything is typed.
10. **Given** a page that holds the script more than once, or two fields with the line in one joined group, **When** a person types into a field, **Then** there is one line under each field, and each follows its own field.
11. **Given** a page that does not load the script, **When** a person types into the field, **Then** the field still stops at its limit, no line is shown and no error is raised.
12. **Given** a line that says how many characters are left, with the value within its limit, **When** it is shown under any daisyUI theme the pack's legibility check covers, **Then** it can be read against the page.

### US-3 — A person using a screen reader hears the count at a few moments — **delivered**

Delivered before this spec was written; described from the code in https://github.com/django-mvp/django-mvp-forms/pull/368

**Acceptance scenarios**

1. **Given** a person typing into a field with the line, **When** the line first appears from their typing, **Then** the number left is announced politely. **When** they stop typing for a moment, **Then** it is announced again. **When** no characters are left, **Then** it is announced at once.
2. **Given** the same person, **When** they press one key after another without stopping, **Then** the number is not announced for each key.
3. **Given** a value drawn near or over its limit, **When** the page has loaded, **Then** nothing is announced until the person types.
4. **Given** a field with `show_from`, **When** the line hides again, **Then** what is announced is cleared.
5. **Given** a field with the line, **When** a person using assistive technology reaches it, **Then** the visible line is not read with it, and its help text, and its errors when it is in error, are read with it as for any field.

## Behaviour

### Turning it on

- `CharactersLeft` (`mvp_forms/widgets/counting.py`, `mvp_forms/options.py`) is a mixin that goes before `forms.TextInput` or `forms.Textarea`; `CharactersLeftInput` and `CharactersLeftTextarea` are those two. Each takes `attrs=None, *, show_from=None`. `show_from` is checked with `Check.whole_number` and must be above zero, and a `maxlength` in `attrs` is refused, each with a `ValueError` naming it when the widget is made, which for a form class is when it is defined (ADR 0071).
- The limit is the `maxlength` Django writes on the control from the field's `max_length`. `CharactersLeft.get_context` raises a `ValueError` naming the field when the control has none, writes `data-characters-left-from` when `show_from` is stated, and writes `data-characters-left-words`, a JSON list holding `ngettext("%(n)s character remaining", "%(n)s characters remaining", n)` for each count from 0 up to the smaller of the limit and `CharactersLeft.WORDS_UP_TO` (199), in the language the page is drawn in. The words are the package's, in its catalogue; a project changes them through its own translation catalogue, and there is no setting for other words. A count of 200 or more is said with the sentence for 100 plus its last two digits, which every plural formula puts in the same form (ADR 0071).
- The attributes are written by the widget, so every renderer draws them: the pack's filter, tag and `|as_crispy_field`, another template pack, and Django's own form rendering.
- The widget's media names `mvp_forms/characters-left.js`. `{% crispy form %}` writes the form's media inside the form; `{{ form|crispy }}`, `{{ field|as_crispy_field }}` and Django's own form rendering write none, so the page renders `{{ form.media }}` or loads the script itself.

### Line breaks and what is counted

- `CharactersLeft.value_from_datadict` returns the submitted text through Django's `normalize_newlines`, so every `\r\n` and `\r` is read as `\n` and the field counts a line break as one character, as the browser's `maxlength` does. The text is stored with `\n`, and a value saved earlier with `\r\n` reads as changed on its form until it is saved once (ADR 0072).
- The script counts `input.value.length`, in UTF-16 code units, as the browser's `maxlength` does. That is never fewer than Django's count by code point, so a text the line says fits is accepted; a value drawn with characters outside the Basic Multilingual Plane can be within `max_length` by Django's count and shown as over by the line.

### The line

- `mvp_forms/static/mvp_forms/characters-left.js` acts on every `input` and `textarea` carrying `data-characters-left-words`, and reads the limit from its `maxLength`. It puts after the control, or after the join or label around it, whichever is outermost, one `div` marked `data-characters-left-line` with the name of the control it serves (its `id`, its `name`, or a key it gives it), holding the visible line, a `p` with `label text-base-content text-wrap` hidden from assistive technology, and a visually hidden `p` with `sr-only` and `role="status"`. It never changes the value.
- The line is shown from the start, or with `show_from` hidden while more characters than that are left. Over the limit it says the count with a minus before it and takes `text-error` in place of `text-base-content`. The legibility catalogue (FS-026) draws no characters-left line, so neither colour is measured. A disabled or read-only control is counted like any other.
- The status region is written when the line first appears from typing, one second after the last key, and at once when none are left; it is cleared when the line hides, never written for a value drawn with the page, and written as text, never as markup.
- A text changed by a script rather than by typing is brought up to date the next time the person types or the field takes focus. A limit lowered below `show_from` shows the line from the first character.

### Where the script acts

- The script acts once however often the page includes it (a flag on `window`), listens on the document for `input` and `focusin`, and watches the document for added content, so a formset row (FS-007), a `Modal` (FS-005) or content swapped in by htmx is covered with nothing to call. It leaves alone every control the widgets did not draw, including a Tom Select control's typing box, and uses no inline script and no inline event handler.
- Without the script, the control has its `maxlength`, the `data-` attributes and nothing else.
- The line is drawn with daisyUI's `label` and Tailwind's `sr-only`, as the field's help text is, and the package adds no stylesheet, dependency, field, model, view or URL for it. The frame around the control, its label, help text and errors, is FS-001's and is drawn as for any text input.
- The demo project shows the line on its Characters left page, under Custom widgets (FS-028).

## Decisions

Full reasoning, rejected alternatives and history: [decisions.md](decisions.md).

- **The limit is the field's `max_length` and nothing else**, so the line can never promise more or less than the field accepts (ADR 0071).
- **The line is shown from the start**, because a line that appears only near the limit gives no sign a limit exists; `show_from` makes it appear near the limit for one field (ADR 0071).
- **Widgets of the package's own, sharing a mixin**, because only a widget can put the script in the form's media, and Django's `TextInput` and `Textarea` are not the package's to change.
- **The textarea reads line breaks as the browser counts them**, so the browser, the line and the field agree (ADR 0072).
- **The line counts in UTF-16 code units**, as the browser's `maxlength` does, so it says none are left exactly when the field stops.
- **One sentence for each count up to 199**, translated with the language's plural forms, which repeat every hundred (ADR 0071).
- **Announced politely at a few moments**, never on every key, as WCAG's guidance on status messages asks.
- **A value over the limit is reported, not cut.**
- **No wording setting, and not offered on Tom Select controls or masked inputs.**

## Out of scope

- The text input and the textarea themselves: FS-002. The field frame, its label, help text and errors: FS-001.
- Tom Select controls, whose typing box only searches the field's choices: FS-019; django-tomselect's controls: FS-021. The line belongs on a Tom Select control only with a setting that lets a person create an option, if one is ever specified.
- Masked inputs, whose mask already fixes what can be typed: FS-016. Number inputs and every other widget.
- Formsets: FS-007. `Modal`: FS-005. Legibility under every theme and the check that measures it: FS-026. The demo project's Characters left page: FS-028.
- Counting words, lines or bytes; a lower limit; a count of characters typed rather than left; wording a developer states; any change to what the field's validation accepts beyond line breaks.

## Code

- `mvp_forms/widgets/counting.py`, `mvp_forms/options.py` (`CharactersLeft`, `CharactersLeft.WORDS_UP_TO`, `CharactersLeft.get_context`, `CharactersLeft.value_from_datadict`, `CharactersLeftInput`, `CharactersLeftTextarea`; `Check.whole_number`)
- `mvp_forms/static/mvp_forms/characters-left.js`
- Tests: `tests/test_widgets.py` (`TestCharactersLeft`, `TestCharactersLeftTextarea`, `TestCharactersLeftInput`), `tests/test_pack/test_characters_left.py` (`TestCharactersLeft`, `TestTheLineFromTheStart`, `TestPluralFormsOfEveryLocale`), `tests/test_characters_left_e2e.py` (`TestTheLine`, `TestTheStatusRegion`, `TestFieldsAddedLater`, `TestOneLineForEachInput`, `TestWithoutTheScript`), `tests/test_pack/test_independence.py` (`test_the_package_static_directory_holds_its_own_files_and_tom_select`); fixtures `tests/forms.py` (`CharactersLeftPageForm`, `CharactersLeftLineForm`, `CharactersLeftDialogForm`), `tests/templates/tests/characters_left_page.html`
- Demo: `demo/docs/custom-widgets/characters-left.md`, `demo/examples/custom_widgets/characters_left.py`
- README: "Characters left"; `CONTEXT.md`: "Characters-left line", "Limit"
- ADRs: `docs/adr/0071-the-characters-left-line-follows-max-length-and-appears-near-the-limit.md`, `0072-a-textarea-with-the-characters-left-line-counts-line-breaks-as-the-browser-does.md`
