# FS-008 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/008-boolean-toggle-switch/decisions.md (all of it but D17, the demo's choices page, which is FS-028's)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/008-boolean-toggle-switch/spec.md (Clarifications: the lead paragraph and every question)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 008 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 008 (booleans drawn as a checkbox, toggle or switch). Its section about the demo project alone (decisions D17) is in FS-028 (the demo project and its documentation pages). Within these sections FS-006 names the specification of size, colour and variant chosen from Python, which the old text called FS-007, and FS-007 the formsets, which it called FS-006; FS-001, FS-002, FS-003, FS-004 and FS-005 keep their meaning: the template pack, Django's own fields, arranging a form, the layout objects that decorate one field, and tabs, accordion, modal and alert. Numbers such as #6, #11, #12 and #17 are this repository's issues and pull requests.

## The reading of the issue

From 008. Rationale too long to inline in `spec.md`, and the ambiguities resolved while specifying. The
maintainer was not available for questions on this feature, so every reading of the issue below was
made without him and is his to overturn when he reviews the specification.

Records under `docs/adr/` are written when the feature is built, alongside the code they explain.
Each decision says here whether it is expected to earn one.

### Clarifications (008, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 008 files linked above.

Reading the request for gaps found five ambiguities. The maintainer was not available to answer, so each was
resolved from the issue, the roadmap item, the goals and the constitution. Longer rationale is in
the decisions below.

### D1. The reading of the issue was confirmed without the maintainer

**Chosen:** the feature is read as follows. A developer says in Python, for one boolean field at a
time, whether it is drawn as a checkbox, a toggle or a switch. Checkbox is the default, so nothing
changes for a form that says nothing. A toggle or a switch keeps the label, required marker, help
text, errors and disabled state of a checkbox, submits the same data, and takes the size and colour
choices FS-006 introduces. The feature serves G4, sits in R5, and depends on #11. Everything about
sizes, colours and variants themselves stays with #11, and the checkbox itself stays with #6.

**Why:** the issue is one sentence and the roadmap deliverable is one line, and neither conflicts
with this reading. Each gap it fills is recorded as its own decision below.

**ADR:** none. This is the record of how the specification was written, not a constraint on the
code.

### D9. No sketch before the build

**Chosen:** the feature is built without a prototype stage.

**Why:** it places stock daisyUI components in a form and adds one page to the demo project. There
is no new page design and no flow to judge.

**ADR:** none — a choice about how this feature was built, not about the code.

## A toggle and a switch

From 008.

### Clarifications (008, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 008 files linked above.

- **Q: daisyUI has a checkbox and a toggle and nothing called a switch. What sets a switch apart
  from a toggle?**
  A: What a person using assistive technology hears. A toggle is still a checkbox to a screen
  reader, announced as checked or not checked. A switch is announced as a switch that is on or off.
  Both are built from the same daisyUI toggle, so the pack defines no classes of its own
  (Article XIV). Recorded as FR-004 and FR-005, and raised with the maintainer in #17.

### D2. A switch is a toggle that assistive technology announces as a switch

**Chosen:** a toggle and a switch are both built from daisyUI's toggle. They differ in what a
screen reader says: a toggle is a checkbox that is checked or not, and a switch is a switch that is
on or off (FR-004, FR-005).

**Rejected:**

- Treating the two words as one drawing with two names. The issue, the roadmap and G4 all list
  them separately, so the maintainer means two things.
- Giving the switch a look of its own. daisyUI has a checkbox and a toggle and nothing else for a
  boolean. A third look would need classes the pack defines itself, which Article XIV rules out,
  and it would not work on the CDN build without a stylesheet from the pack.
- Setting them apart by where the label sits, with a switch laid out as a settings row. That is
  appearance. It cannot be stated as a requirement or tested, and it would leave the two
  indistinguishable to anyone not looking at the page.

**Why defensible:** it is the only difference between the two that is behaviour, that needs
nothing beyond stock daisyUI, and that matters to someone. An on/off setting that takes effect as
a state reads more naturally as a switch to a screen-reader user, and a field that records consent
or agreement reads more naturally as a checkbox. The developer knows which one a field is.

**Open with the maintainer:** #17 asks whether this is the distinction he had in mind. If he
answers differently, FR-004 and FR-005 change and nothing else in the specification does.

**ADR:** docs/adr/0022-a-switch-is-a-toggle-announced-as-a-switch.md

### D12. A toggle is a component of its own in the tables, not a modifier of the checkbox

**Decision:** a field drawn as a toggle or a switch has the component `toggle`, with its own rows
for size and colour and its own error modifier. It is still counted as a single checkbox by the
frame, so the label is drawn the same way.

**Why:** daisyUI's toggle replaces the `checkbox` class and has modifiers of its own
(`toggle-sm`, `toggle-primary`). Writing `checkbox toggle` or `checkbox-sm` on a toggle would
mix two components on one input. ADR 0020 says a new kind of input adds a row.

**Revisit if:** daisyUI folds the toggle into the checkbox.

**ADR:** none — it applies ADR 0020's "a new kind of input adds a row" and is sealed inside
`Modifiers` and `FieldInput`.

### D13. No template in the pack changes

**Decision:** the frame, the label and the widget templates are untouched. The drawing changes
only the class and, for a switch, the role that `FieldInput` hands to the widget for one render.

**Why:** everything FR-009 lists is drawn by the frame around the input and does not depend on
the component. Keeping it there is what makes "keeps everything a checkbox has" true by
construction, not by a second copy of the markup.

**Revisit if:** a drawing needs the label arranged differently.

**ADR:** none — local to this feature; it follows ADR 0004 and ADR 0006 and adds no rule.

### D14. The pack adds no text for a toggle or a switch

**Decision:** neither drawing adds a word to the page, so FR-015 is met with nothing to translate
and no test is written for it.

**Why:** the on and off state is announced by assistive technology from the role and the checked
state. Visible "On" and "Off" words would be text the developer did not ask for.

**Revisit if:** a drawing gains visible state text.

**ADR:** none — nothing is decided that constrains later work.

### D18. A switch's role replaces a role the developer wrote on the widget

**Decision:** when a field is drawn as a switch, the pack's `role="switch"` wins over a `role` in
the widget's own attributes.

**Why:** the developer asked for a switch by name, and every other attribute the pack adds for a
render already wins over the widget's own in the same way. Keeping the developer's role would
draw a switch that is not announced as one.

**Revisit if:** a real form needs a different role on an input it also asks to be a switch.

**ADR:** none — a detail of one attribute, covered by ADR 0022's statement that a switch carries
the role.

## Which fields take a drawing, and where it is stated

From 008. D10 is also FS-006's: it records how a drawing is stated through `Choice`.

### Clarifications (008, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 008 files linked above.

- **Q: How is a boolean field drawn when the developer makes no choice?**
  A: As a checkbox, exactly as FS-002 draws it. A form that never mentions this feature is drawn
  the same before and after it lands. Recorded as FR-002.

- **Q: Which fields can take the choice?**
  A: A field whose widget is Django's single checkbox. A null-boolean field, which Django draws as
  a select, and a checkbox group, which is a multiple-choice field, are not boolean fields in this
  sense and keep the drawing FS-002 gives them. Recorded as FR-003.

- **Q: Can the drawing be set once for every boolean field in a form?**
  A: No. The issue and the roadmap both say the drawing is chosen per field, and this feature stops
  there. Size and colour can still be set once for the form, because FS-006 provides that.
  Recorded as FR-001 and in the assumptions.

### D3. Checkbox is the default and existing forms do not change

**Chosen:** a boolean field with no drawing chosen is the checkbox FS-002 draws (FR-002).

**Rejected:** making the toggle the default for the pack. R1 promises that a plain Django form
looks right with no per-form work, and a checkbox is what Django and every other pack draw for a
boolean. Changing it would also alter forms that never asked for this feature.

**ADR:** none. It follows from R1 and nobody would expect otherwise.

### D4. The drawing is chosen per field only

**Chosen:** there is no way to set the drawing once for a whole form (FR-001).

**Rejected:** a form-wide drawing beside FS-006's form-wide size and colour. The issue and the
roadmap both say "chosen per field". Unlike a size, a drawing is rarely right for every boolean in
a form: a settings form may want toggles while its "I agree to the terms" field wants a checkbox.
Article II says to build what is needed now.

**Revisit if:** forms with many toggles make the repetition a nuisance in a real project.

**ADR:** none. It is a boundary of this feature, not a constraint on later ones.

### D5. Only a field drawn by Django's single checkbox is a boolean field

**Chosen:** the choice applies to a field whose widget is Django's single checkbox or a subclass
of it (FR-003). A null-boolean field, which is a select with three states, and a checkbox group
are outside it.

**Why:** a toggle has two states, so it cannot stand in for a three-state select. A checkbox group
is a multiple-choice field that FS-002 owns, and drawing its options as toggles is a separate
want nobody has asked for.

**ADR:** none. Local to this feature.

### D7. The drawing is chosen where FS-006's per-field choices are made

**Chosen:** the specification does not invent a place for the choice. It goes wherever FS-006
puts a field's own size and colour, and is honoured wherever those are (FR-006).

**Why:** a developer should set a field's drawing, size and colour in one statement. Two
mechanisms for per-field choices in one pack would need a justification under Article III, and
there is none. FS-006 is being specified at the same time, so this specification names the
dependency and leaves the mechanism to it.

**ADR:** none from this feature. The mechanism is FS-006's decision to record.

### D10. The drawing is a fourth argument of `Choice`, and the form's statement has none

**Decision:** `Choice(drawing="toggle")`, beside `size`, `color` and `variant`. It is stated in a
layout or by name in `FormChoices(fields=...)`, and merged the way the other three are.
`FormChoices` gains no `drawing`.

**Why:** ADR 0019 already rules that a later feature needing a statement for one field adds an
argument to `Choice`. FR-006 asks for the same place and manner as a field's size and colour, and
FR-001 and D4 keep the drawing per field.

**Revisit if:** a form-wide drawing is asked for (D4).

**ADR:** none — ADR 0019 already states the rule this follows, and the missing form-wide drawing
is a boundary of this feature that D4 records.

## Mistakes

From 008. D11, D15 and D19 are also FS-006's: they record how a drawing is refused.

### Clarifications (008, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 008 files linked above.

- **Q: What happens when the choice cannot be honoured: an unknown name, or a toggle asked for on a
  field that is not a boolean field?**
  A: The pack raises an error that names the field, no later than when the form is drawn. It never
  falls back to another drawing without saying so. Recorded as FR-012.

### D6. A choice the pack cannot honour raises an error

**Chosen:** an unknown drawing name, or a toggle or switch on a field that is not a boolean field,
raises an error naming the field (FR-012).

**Rejected:** drawing the default and carrying on. The repository's own notes on the demo project
describe how costly quiet failures are there: a missing component, an unknown class and an
unresolved menu entry all draw nothing and raise nothing. A misspelt drawing name that silently
gives a checkbox would be the same trap in the pack itself.

**ADR:** none here. If FS-006 settles how the pack treats a mistaken size or colour, this follows
the same rule and that record covers both.

### D11. A mistaken drawing raises `InvalidChoice` with the kind `drawing`

**Decision:** an unknown name raises `InvalidChoice` with the three names as `allowed`. Any
drawing stated on a field whose widget is not Django's single checkbox raises it with nothing
allowed, `checkbox` included. `None` and `INHERIT` state nothing and never raise.

**Why:** D6 said this would follow FS-006's rule once it existed. ADR 0020 is that rule: a choice
stated on one field that its input cannot take is a mistake. A second error class for one more
kind would be a second mechanism for the same thing.

**Revisit if:** developers need to tell a mistaken drawing from a mistaken size without reading
`kind`.

**ADR:** none — ADR 0020 covers it; the drawing is one more kind under the same rule.

### D15. A drawing stated around a button is refused

**Decision:** a `Choice` in a layout that states a drawing and holds a button raises
`InvalidChoice` with the kind `drawing`, nothing allowed and the button as `target`.

**Why:** the review of the plan found that the plan passed it over in silence. SC-006 says every
choice the pack cannot honour is reported, and ADR 0020 already refuses a choice stated on one
thing that cannot take it.

**Revisit if:** wrapping a whole button bar and its fields in one `Choice` with a drawing turns
out to be something forms want.

**ADR:** none — ADR 0020's rule applied to one more kind.

### D19. A drawing stated by name is checked when its field is drawn

**Decision:** a drawing in `FormChoices(fields=...)` for a field the layout leaves out is not
checked. The README says so.

**Why:** the code review raised it as a reading of FR-012. Nothing is drawn some other way,
because the field is not drawn at all, and a size or a colour stated by name has behaved the
same way since FS-006. Checking it early would need the form's statement to know each field's
widget before any field is drawn, which is a second mechanism for no one's benefit.

**Revisit if:** a mistake of this kind costs someone time in a real project.

**ADR:** none — ADR 0020 already says a field's own choice is checked when it is resolved.

## Size, colour and variant

From 008.

### D8. A variant does to a toggle whatever it does to a checkbox

**Chosen:** the issue asks for "size and colour" and leaves out variant. This specification says
only that a toggle or a switch treats a variant as a checkbox does under FS-006.

**Why:** daisyUI's checkbox and toggle have sizes and colours and no variants such as ghost. Whether
a form-wide variant is ignored by inputs that have none is a question about every such input, so it
is FS-006's to answer once.

**ADR:** none. Nothing is decided here.

## Review of the plan

From 008.

### D16. What the review of the plan found, and what was done

**Decision:** one review read the plan from three angles and approved it with one medium and
four low findings. All five were applied to the plan and the tasks before any code.

- DR-001 (medium): size and colour reach a toggle only in the third story, so the README example
  and the demo form state a drawing only until then. Applied to the plan, to the change for forms drawn
  through the pack and the README, and to the demo page's.
- DR-002 (low): the submission test builds its posted data from the drawn inputs. Applied to the change for forms drawn through the pack.
- DR-003 (low): a drawing around a button. Decided as D15, applied to plan, research and the change that
  states a drawing with `Choice`.
- DR-004 (low): CONTEXT's Choice and Variant entries are amended with the new term. Applied to the change for forms drawn
  through the pack.
- DR-005 (low): the widget is checked before the name, and the name against a tuple. Applied to
  plan and the change that states a drawing with `Choice`.

**Why:** each costs a sentence now and a rework later.

**ADR:** none — a record of the review, not a constraint on the code.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **A drawing refused for a field names the drawings that field takes** (R5: "a drawing on a field that is not a boolean field: `kind="drawing"`, `allowed` empty"; D11: "Any drawing stated on a field whose widget is not Django's single checkbox raises it with nothing allowed, `checkbox` included"). Since pull request #96, which added the rating and the range (FS-009, ADR 0030, which amends ADR 0022), `FieldInput.drawings_of` gives each widget its drawings and `FieldInput.resolve_drawing` raises with them as `allowed`: `("rating",)` for a select or a radio group that holds one choice, `("range",)` for a number input, and nothing for any other widget. A drawing around a button is still refused with nothing allowed (D15; `DrawnButton.resolve_modifiers`).
- **Issue #17 is closed** (D2: "Open with the maintainer: #17 asks whether this is the distinction he had in mind"; the Clarifications' "raised with the maintainer in #17"). ADR 0022 records the distinction as accepted.
- **The line numbers have moved** (R1: `daisyui.py:77`, `:249`, `:88`, `:100`; R2: `mvp_forms/choices.py:297`; R3: `tests/data/daisyui-classes.txt:2900-2913`). At the source commit `forms.CheckboxInput: "checkbox"` is line 140 of `mvp_forms/templatetags/daisyui.py`, `is_single_checkbox` line 892, `fixed_size` line 156 and `error_modifiers` line 186, and `class Choice` is line 436 of `mvp_forms/choices.py`. The single class list is now two, `tests/data/daisyui-classes-5.0.txt` and `tests/data/daisyui-classes-5.8.txt` (FS-001), and each holds `toggle`, its five sizes and eight colours, and no `toggle-ghost`.
- **The two choices are merged in `FieldInput.own_choice`** (R2: "`FieldInput.resolve_modifiers` merges the two (`placed.over(named)`)"). `FieldInput.own_choice` merges the `Choice` placed around the field over the one named in `fields`, once, and both `resolve_drawing` and `resolve_modifiers` read the result.
- **A hidden field can reach `FieldInput`, and resolves no drawing there** (R4: "A hidden field never reaches `FieldInput`: `field.html` draws it before the tag is called"). Since pull request #27, `FieldInput.__init__` sets the drawing to None for a hidden field, so a drawing stated for one is never resolved wherever the field is drawn from; `TestHiddenFieldChoices` in `tests/test_pack/test_choices.py` pins it.
- **A toggle is never widened, and neither is a rating** (R1: "`fixed_size` keeps `w-full` off a checkbox and a radio"). `FieldInput.fixed_size` is `{"checkbox", "radio", "toggle", "rating"}`; this feature added `toggle` and FS-009 `rating`.
