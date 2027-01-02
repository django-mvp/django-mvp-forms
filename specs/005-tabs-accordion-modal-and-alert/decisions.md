# FS-005 decisions

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/005-container-layout-objects/decisions.md (all of it but D13 and D16, which are about the demo project alone and are FS-028's; D8, D15 and D18 are also FS-028's for their demo parts)
- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/005-container-layout-objects/spec.md (Clarifications, every question of both sessions)

Each section below keeps its own R-numbers, D-numbers and FR, US and SC numbers, which refer to the old 005 files linked above. A D-number in research.md refers to the decisions section of the same topic in [decisions.md](decisions.md). The old specification is named by its number: 005 (tabs, accordion, modal and alert in a layout). Its sections about the demo project alone (decisions D13 and D16) are in FS-028 (the demo project and its documentation pages). Within these sections FS-001, FS-002 and FS-003 name the specifications that are now FS-001 (the template pack: the field frame, the form element and the form wrapper), FS-002 (Django's own fields drawn as daisyUI) and FS-003 (arranging a form). Numbers such as #9, #46 and #47 are this repository's issues and pull requests.

## The reading of the request

From 005. Decisions taken while specifying this feature. The maintainer handed the specification over on 2026-10-03, so each reading below was settled from the repository's documents, django-crispy-forms' own code and the sibling feature requests, without a question being put to him. Each one is open to veto on the pull request.

### Agreed statement

A developer who writes a `Layout` can group parts of a form behind tabs or an accordion, hold part of it in a modal, and place a notice among the fields, using the six layout objects django-crispy-forms ships for this: `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal` and `Alert`. The pack draws each with daisyUI's own tabs, collapse, modal and alert. When a submitted form comes back with a field error, the tab, accordion group or modal holding that field is already open. An alert can be dismissed unless the developer says otherwise. All of it works on a page that loads daisyUI's CDN build and nothing else, and none of it changes what the form submits. The feature adds a demo page for each of the four and their README entries. How fields, rows, fieldsets and buttons are drawn stays with #5 and #7. Colour, size and variant chosen from Python stay with #11.

### Clarifications (005, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 005 files linked above.

- Q: Which Python classes does a developer use? → A: django-crispy-forms' own `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal` and `Alert`, imported from where django-crispy-forms provides them, with the arguments it documents. This feature adds no layout object names of its own.

### D1. Layouts use django-crispy-forms' own six classes

**Ambiguous:** django-crispy-forms keeps these classes in a module named after Bootstrap, and some of their defaults are Bootstrap class names. The request does not say whether a developer imports them from there or from this package.

**Chosen:** from django-crispy-forms, with the arguments it documents. The pack supplies templates and adds no layout object names in this feature.

**Why defensible:** G2 is that every layout object django-crispy-forms ships can be used. Article XIV says the pack matches documented behaviour, and the specification for #7 takes the same line for the structural objects. A second set of classes would be a wrapper with no second use (Article III).

**ADR:** none from this feature. The rule is the same one #7's specification records for all layout objects, and it should graduate once, from there.

### D7. Arguments with no daisyUI counterpart are accepted

**Ambiguous:** `Alert` takes `block`, and several of these classes carry Bootstrap class names as defaults. daisyUI has no equivalent.

**Chosen:** such arguments are accepted and do not raise. What, if anything, they change in the markup is left to planning.

**Why defensible:** a layout copied from django-crispy-forms' documentation should draw. Raising on a documented argument would break that for no gain. Class names inside the markup are outside the public surface (Article XI), so planning is free to drop the Bootstrap defaults.

**ADR:** none. Local detail.

### D8. Four demo pages, and no prototype before the build

**Ambiguous:** the roadmap says "a demo page for each".

**Chosen:** one page each for tabs, accordion, modal and alert. Three of them can be submitted with invalid data to show the error case. No prototype stage: the markup is stock daisyUI and its structure is the documented one, so there is no new design to judge by eye.

**ADR:** none — a choice about the demo project and the order of work, which nothing downstream inherits.

## Which tab, group or modal opens, and the marks

From 005.

### Clarifications (005, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 005 files linked above.

- Q: When several tabs or accordion groups hold a field with an error, which one opens? → A: The first one in layout order. This is the rule django-crispy-forms already applies, and the pack draws the state it is given.
- Q: Does a modal holding a field with an error open too? → A: Yes. The request names tabs and accordion groups, but its stated purpose is that nobody submits a form and sees nothing wrong, and a closed modal hides an error just as well as a closed tab does.

### Clarifications (005, session 2026-10-18)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 005 files linked above.

- Q: Should every tab and accordion group holding an error be marked, and is it part of the default drawing or something a developer turns on? (issue #46) → A: Every one is marked, as the pack's default drawing, with nothing to turn on. The mark reaches assistive technology as well as sighted people. The rule that the first tab or group holding an error is the one that opens stays as it is.

### D2. The first tab or group holding an error opens, and only that one

**Ambiguous:** the request says the tab or group holding a field with an error "should be the one that opens". It does not say what happens when several do.

**Chosen:** the first in layout order, which is what django-crispy-forms' holder classes already compute. With no errors, the open one is whichever those classes pick, including the developer's own choice where the class lets them make one. Errors that belong to the form and to no field do not move anything.

**Why defensible:** the rule already exists in the Python the developer is using, and the pack draws the state it is handed. Writing a second rule in templates would make the pack disagree with the library it plugs into. Marking every tab or group with an error would be new behaviour, so it is put as a question in #46 and kept out of this feature.

**ADR:** none. The behaviour is django-crispy-forms' own and the pack inherits it.

### D3. A modal holding a field with an error is drawn open

**Ambiguous:** the request names tabs and accordion groups for the error handling and says nothing of the modal. django-crispy-forms has no rule for it.

**Chosen:** a modal holding a field with an error is drawn already open, and can still be closed.

**Why defensible:** the request gives its reason, "so nobody submits a form and sees nothing wrong". A modal is closed when a page arrives, so a field error inside one is the clearest case of that failure. This is the one place the feature adds behaviour django-crispy-forms does not have, and the README's tie-break (match documented behaviour) is not in play because there is no documented behaviour to match.

**ADR:** docs/adr/0016-a-modal-holding-an-invalid-field-is-drawn-open.md

## daisyUI alone, and nothing submitted

From 005.

### Clarifications (005, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 005 files linked above.

- Q: What may the host project be asked to load for any of this to work? → A: daisyUI and nothing else. No script file, no stylesheet and no build step.

### D5. daisyUI alone is enough, and the containers never touch submitted data

**Ambiguous:** the maintainer's ruling is that the pack keeps to daisyUI's standard classes so a page loading the CDN build needs no build step. It does not mention scripts. daisyUI's tabs and collapse are usually built on radio inputs, which would be submitted with the form.

**Chosen:** two requirements. The host project loads daisyUI and nothing else: no script file, no stylesheet, no build step (FR-018). The controls these layout objects draw add nothing to what the form submits and never submit it (FR-019).

**Why defensible:** a script file the host project must load would break the "daisyUI alone" promise as surely as a stylesheet would. An extra key in the submitted data is harmless to Django on a POST but pollutes the query string of a search or filter form, and can collide with a field name. Both are behaviours a developer would report as defects.

**ADR:** docs/adr/0014-interactive-layout-objects-need-only-daisyui.md

## Tabs

From 005.

### D9. A tab's radio is drawn with its pane, and the holder names the group

**Ambiguous:** daisyUI's script-free tabs need each radio directly before its content, and radios
form a group by a shared name. django-crispy-forms draws all panes, then all links, and hands a
pane's template nothing but its own `Tab`.

**Chosen:** the pane template draws the radio and then the content, with a fixed placeholder for
the group name. The holder's template passes the drawn panes through `daisyui_tab_group`, which
swaps the placeholder for a random name made for that drawing. The link template is empty.

**Why defensible:** the alternatives were tabs switched by an inline script, which the planning
notes rule out where a script-free mechanism exists; drawing each pane twice, which
django-crispy-forms reports as an error; and keeping each drawn pane on its `Tab`, which would let
one request read another's fields from a shared layout. A random name keeps two forms drawn from
one class apart without asking anything of the developer (research R3, R4).

**ADR:** docs/adr/0015-a-tabs-radio-is-drawn-with-its-pane.md

### D14. When django-crispy-forms marks no tab active, the first is open

**Ambiguous:** FR-002 says exactly one tab is marked open. The specification also assumes the
pack adds no rule of its own for tabs. django-crispy-forms marks no tab active when the first
`Tab` was given `active=` and no tab holds an error, which the review of the plan found by running it.

**Chosen:** the holder's filter checks the first radio when none of that holder's radios is
checked.

**Why defensible:** with no radio checked every pane is hidden until a person picks a tab, which
FR-002 exists to prevent. The fallback only acts where django-crispy-forms picked nothing, so it
never disagrees with a choice the library made, and it is the same tab the library opens by
default.

**ADR:** docs/adr/0015-a-tabs-radio-is-drawn-with-its-pane.md

## Accordion

From 005.

### D10. An accordion group is a `details` element with no group name

**Ambiguous:** daisyUI's accordion examples give the groups a shared name so only one is open at
a time. django-crispy-forms can mark more than one group active.

**Chosen:** each group is a `details` element drawn open when django-crispy-forms marks it
active, with no shared name. Groups open and close on their own.

**Why defensible:** with a shared name the browser keeps only the first open group. When a
developer's own open group comes before the group holding an error, the browser would close the
one with the error, which is the failure this feature exists to prevent (research R6). FR-007
asks that the groups django-crispy-forms picks are the ones open.

**ADR:** docs/adr/0014-interactive-layout-objects-need-only-daisyui.md

## Modal

From 005.

### Clarifications (005, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 005 files linked above.

- Q: Who opens the modal in the first place? → A: The host project. The pack draws the modal with the id the developer gave it and draws no control to open it, which matches django-crispy-forms. The Modal page's example shows one way of opening it.

### D4. The pack draws no control that opens a modal

**Ambiguous:** the request says "a form shown in a modal" and does not say what opens it.

**Chosen:** the pack draws the modal with the developer's id. The host project opens it in any way daisyUI documents. The demo page and the README show one.

**Why defensible:** this is what django-crispy-forms' `Modal` does, and the control that opens a modal usually sits somewhere the layout does not reach, such as a toolbar or a table row. The modal stays inside the form it was laid out in, so its fields submit with the rest. A modal that wraps a whole form, with the form fetched and submitted in place, is a form view and page template concern and belongs to django-mvp (Article XII).

**ADR:** none. It follows the library and is local to one layout object.

### D11. The modal is a `dialog`, found open by Django's own mark on an invalid input

**Ambiguous:** FR-012 needs the modal drawn open when it holds a field with an error.
django-crispy-forms hands the modal's template the drawn fields and no form.

**Chosen:** the template asks the form whether a field the modal holds has an error: the pack's
`Modal` knows its form, and django-crispy-forms' own `Modal` asks the form whose fields it has just
drawn (ADR 0085). The drawn fields are not searched, since `aria-invalid` is removed when errors
are off.
The modal is a `dialog` element drawn with the `open` attribute, and its close control is a
button with a one-line inline handler.

**Why defensible:** the specification rules out a `Modal` class of the pack's own, so the drawn
fields are the only evidence the template has. A person's input cannot forge the attribute
because Django escapes it. daisyUI's checkbox modal needs no script, but its close control is a
label the keyboard cannot reach, which fails FR-010. A hidden field's error does not open the
modal; nothing draws that error yet, and FS-002's FR-013 owns it (research R7, R8).

**ADR:** docs/adr/0016-a-modal-holding-an-invalid-field-is-drawn-open.md

## Alert

From 005.

### Clarifications (005, session 2026-10-03)

Questions taken from the old specification's clarifications. FR, US and D numbers in them refer to the old 005 files linked above.

- Q: Is a dismissed alert remembered? → A: No. Dismissing hides it on the page in front of the person. A reload or the next response draws it again.

### D6. A dismissed alert is not remembered, and alert content is trusted

**Ambiguous:** the roadmap says "dismissible or not". Nothing says whether dismissal lasts, or how content is treated.

**Chosen:** dismissing hides the alert on the page in front of the person and nothing more. Content is drawn as the developer wrote it, markup included. The README says it is trusted and must not carry unescaped input from a person.

**Why defensible:** remembering a dismissal needs storage, which means a view, a session or a script, none of which this package has. Drawing content as markup is django-crispy-forms' documented behaviour and matches its `HTML` layout object. Article V is met because the content is written by the developer in Python, and the documentation says where the line is.

**ADR:** none. Both are local to the alert.

### D12. Dismissing an alert removes it, by an inline handler

**Ambiguous:** daisyUI has nothing for dismissing an alert.

**Chosen:** the dismiss control is a `type="button"` button whose inline handler removes the
alert from the page.

**Why defensible:** there is no script-free mechanism to use, and the planning notes allow an
inline handler in exactly that case. Removing the element needs no class to win against the
alert's own display rule. Issue #47 asked whether a strict Content Security Policy must be
supported, and ADR 0041 answers that it need not be (research R9).

**ADR:** docs/adr/0014-interactive-layout-objects-need-only-daisyui.md

## What the build should not rediscover

From 005.

### Notes for planning

These are observations, not requirements. They are here so the build does not rediscover them.

- django-crispy-forms decides which tab or group is active in Python and hands the template an `active` flag. `TabHolder` resets every tab before picking one, so a developer's `active` on a later `Tab` has no effect there. (Corrected at the review of the plan: `active=` on the first `Tab` leaves no tab active. See D14.) `Accordion` does not reset, so it does.
- The modal sits inside the form. daisyUI's usual close button is a form of its own with the dialog method, and a form nested in a form is not valid HTML. The close control needs another route.
- A modal drawn open for an error must still close. daisyUI's class that forces a modal open keeps it open until the class is removed.
- Radio inputs that drive tabs or a collapse are submitted unless they are detached from the form, and their group name has to be unique per holder for FR-020.
- daisyUI has nothing for dismissing an alert.
- #16 asks which Tailwind utilities the CDN build really includes. Its answer bounds what these templates may use.
- "Container layout object" is the roadmap's term for these six. It is not in `CONTEXT.md` yet. If the build needs the term in code or documentation, add it to the glossary in the same pull request.

## Review of the plan and of the code

From 005.

### D15. Review of the plan, 2026-10-03: approve, findings applied

One review, from three angles, of the plan before any code. No critical or high finding.

- DR-001 (medium): no tab open when the first `Tab` is given `active=`. Applied: D14.
- DR-002 (medium): the first translatable strings need the base English catalogue Article VIII
  asks for. Applied: `mvp_forms/locale/en/LC_MESSAGES/django.po` is part of the changes that build the
  modal and the alert. (The catalogue itself arrived on main with FS-002 before the build began, so
  those two changes add to it.)
- DR-003 (low): `daisyui_invalid` had one caller. Applied: the modal template tests with `in`
  and the filter is dropped.
- DR-004 (low): `daisyui_tab_group` must not mark its input safe. Applied: `is_safe=True`.
- DR-005 (low): no test for a hidden field's error opening a tab or group. Applied: the tests of the tabs and of the accordion cover it.
- DR-006 (low): SC-005 traced nowhere. Applied: one sentence in the plan.
- DR-007 (low): the demo's posting forms need `novalidate` for the error case to be produced by
  hand. Applied: the plan and the change that adds the tabs demo page.
- DR-008 (low): invoker commands not weighed for closing a modal. Applied: research R8.

Watch items for the build: `Tab.render` strips the substring `active` from an inactive tab's
classes, so a test must not use a developer class containing it; a developer's own `active`
class is dropped from buttons and a `MultiField` as well, and the README says so.

**ADR:** none — a record of the review, not a decision. Its findings are in D14 and the records above.

### D17. The record of dropped class names is left as it landed

**Decision**: three more names join `UPSTREAM_ONLY_CLASSES` (`tab-pane`, `active`, `alert-block`)
and ADR 0010 is not edited to list them. Two stories had edited it in place; that was undone
before the pull request was marked ready.

**Why**: the repository's rule is that a landed record is never rewritten. ADR 0010 already says
a later feature adds its names to the constant, so adding them follows the record and does not
overturn it. The current list is the constant in the code and the sentence in the README.

**ADR:** none — it follows ADR 0010 as written.

### D18. Code review, 2026-10-03: approve, findings closed

One review read the whole diff against the specification. No critical or high finding.

- CR-001 (medium): a modal drawn open for an error is not modal to the browser, so the Escape
  key does not close it and the keyboard starts outside it, and the README did not say so.
  Closed by a code change and a README sentence: the dialog is drawn with `autofocus` when it is
  drawn open, so the keyboard starts inside it, and the README says the modal is closed with its
  close button and that Escape applies only to one opened with `showModal()`. Both were checked
  in a browser. US3 scenario 7 holds: the close button closes it either way.
- CR-002 (low): two modals left on the default `title_id` share a title id. Closed: the README
  says to give each its own.
- CR-003 (low): a `Tab` outside a `TabHolder` has no group. Closed: the README says a `Tab` is
  drawn only inside a holder.
- Notes applied: the CHANGELOG's accordion line, the alert page's description, and a clause in
  ADR 0015 on the group name differing between drawings.

The fixes were made directly: one attribute, two tests and a few sentences.

**ADR:** none — a record of the review. The `autofocus` rule is written into ADR 0016.

## Where the code differs

Checked against the code at the source commit. Each item names the material above that no longer matches, what the code does instead, and why where a later record shows it.

- **The six classes are imported from `mvp_forms.layout`** (Clarification Q1: "imported from where django-crispy-forms provides them"; D1: "from django-crispy-forms, with the arguments it documents"). `mvp_forms/layout.py` imports `TabHolder`, `Tab`, `Accordion`, `AccordionGroup`, `Modal` and `Alert` from `crispy_forms.bootstrap` and lists them in its `__all__`, and the README's "Layout objects" tells a developer to import them from `mvp_forms.layout`. They are the same classes, passed through unchanged, so D1's substance holds: the package adds no class of its own for these six. The pass-through came with commit `a1ab9f7` (issue #224), when the package's own layout objects joined the same module.
- **Every tab and accordion group holding an error is marked** (planning note "Marking every tab or group with an error stays out"; research, the answer to it: "Nothing else is marked. Issue #46 stays open."; D2: "Marking every tab or group with an error would be new behaviour, so it is put as a question in #46 and kept out of this feature"). The maintainer answered #46 (Clarification, session 2026-10-18), and the issue was closed on 2026-10-19 with ADR 0059. `layout/tab-pane.html` and `accordion-group.html` draw daisyUI's `status status-error` dot as the `indicator-item` of an `indicator`, `aria-hidden`, and a `hidden` element holding "Contains a field with an error" that the tab's radio or the group's `<summary>` names with `aria-describedby`. The test is the one the modal uses: the form has an error in a field the container holds (ADR 0085). Which tab or group opens did not change.
- **A hidden field's error is drawn above the form** (R7: "Nothing draws that error today either: FS-002's FR-013 owns it. When it lands, the modal template is the one place to extend."; D11: "nothing draws that error yet"). `daisyui/errors.html` draws `form.get_context.errors`, which Django fills with the form-wide errors and with each hidden field's errors, as "(Hidden field …) …" (FS-002). The modal template was not extended: an error on a hidden field alone opens no modal (ADR 0016) and marks no tab or group (ADR 0059), while it still opens the tab or group that holds the field, by django-crispy-forms' rule (R2).
- **The pack writes three strings here, not two** (R12: "Two translatable strings"; D15, DR-002: "the first translatable strings"). `mvp_forms/locale/en/LC_MESSAGES/django.po` holds "Close" (`layout/modal.html`), "Dismiss" (`layout/alert.html`) and "Contains a field with an error" (`layout/tab-pane.html`, `accordion-group.html`, and the collapsible fieldset of FS-003).
- **The close and dismiss buttons take the form's size** (Agreed statement: "Colour, size and variant chosen from Python stay with #11"; R8 and D11 describe the close control as a `<button type="button">` with no size; R9). Issue #77 asked, and ADR 0039 (pull request #128) decided that both take the size stated for the form, or the size of a `Choice` around the container, and no colour or variant. `layout/alert.html` writes the dismiss button's size with `{% daisyui_button_size "btn-sm" %}`, `btn-sm` when none is stated. `layout/modal.html` writes `class="btn daisyui-size"` on its close button, because django-crispy-forms draws a `Modal` with no context; `Choice` replaces it in what it holds and `{% daisyui_sized %}` in `daisyui/display_form.html` writes the form's size or removes it, both through `write_size` in `mvp_forms/choices.py` (FS-006). An alert's colour is still a daisyUI modifier in `css_class`, as the old assumptions say.
- **Five Tailwind utilities, not four** (research, the answer to "daisyUI classes for everything daisyUI has, Tailwind layout utilities for the rest": "four Tailwind layout utilities … No utility is added to that set."). The dismiss button carries `ms-auto`, so it sits at the end of the alert (ADR 0052, issue #166, commit `63fca27`), and `LAYOUT_UTILITIES` in `tests/test_pack/test_independence.py` names it. The class list the answer names, `tests/data/daisyui-classes.txt`, is now one file per checked daisyUI release, `tests/data/daisyui-classes-5.0.txt` and `tests/data/daisyui-classes-5.8.txt` (FS-001). The templates are seven, not six: `layout/tab.html`, `layout/tab-link.html`, `layout/tab-pane.html`, `accordion.html`, `accordion-group.html`, `layout/modal.html` and `layout/alert.html`, with `layout/div.html` handing a `Tab` to `layout/tab-pane.html` (ADR 0015).
- **Issue #47 is answered** (planning note "Script-free mechanisms first, an inline handler only where there is none": "This is the working answer to issue #47, which stays open for the maintainer to confirm."; the research answer to it; R8: "This bears on issue #47, which stays open."). ADR 0041 (pull request #137) closed #47 on 2026-10-09: the pack need not work in full under a Content Security Policy that forbids inline handlers, the two handlers stay, and the README gives a host project two routes, allowing the two handlers by hash with `'unsafe-hashes'` or replacing the template. ADR 0014's status line names the amendment. D12 already says so.
- **Issues #16 and #18 are closed** (planning note "daisyUI classes for everything daisyUI has, Tailwind layout utilities for the rest": "This is the working answer to issues #16 and #18"; Notes for planning: "#16 asks which Tailwind utilities the CDN build really includes. Its answer bounds what these templates may use."). Both were closed on 2026-10-18: #18 confirmed Tailwind utilities where daisyUI has no component, and #16 was closed because daisyUI's documented CDN install loads Tailwind's browser build beside its stylesheet, so those utilities are there with no build step.
- **There is no standalone demo page** (R11: "One standalone page drawing all four with daisyUI's CDN install and nothing else"). The old demo pages were removed on 2026-10-16 (commit `9ef9db5`) when the demo became Markdown pages with live examples. The Tabs, Accordion, Modal and Alert pages are in `demo/docs/crispy-forms/layout-objects/`, and the Tabs page also holds the form that arrives with errors in two tabs and two groups (`demo/examples/layout_objects/marked_errors.py`) (FS-028).
