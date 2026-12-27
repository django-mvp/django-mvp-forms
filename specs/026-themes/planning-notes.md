# FS-026 planning notes

Built from:

- https://github.com/django-mvp/django-mvp-forms/blob/be3648a894b0c061cc93084e26eb5108e6dfbcb7/specs/012-legible-under-every-theme/planning-notes.md (all of it; the note that a feature adds its own demo page is also FS-028's)

The maintainer's rulings for research and planning, in his words, grouped by topic. The sentence that opened them is kept first. "The plan" is the old folder's `plan.md`, which stays there at the source commit and is not carried over.

## From 012, 2026-10-03

Rulings the maintainer gave for this repository on 2026-10-03. They bear on how the feature is
built. The plan answers each one by name.

### Classes and stylesheets

Every input, button and component is built from daisyUI's component classes and modifiers. Plain
Tailwind layout utilities are used only where daisyUI has no component for the job (ADR 0003). The
package ships no stylesheet and defines no classes. A host page on daisyUI's documented CDN
install needs no build step.

### Templates and dependencies

Pack templates are plain Django templates. They never use django-cotton or daisy-cotton. Cotton is
for the demo project's own pages only. `{% include %}` is fine inside the pack.

This package never depends on django-mvp at runtime and never imports from it.

### Size, colour and variant

Size, colour and variant are stated through `FormChoices` on `helper.daisyui` and the `Choice`
layout object (ADRs 0019 to 0022). A new kind of input takes them by adding its rows to
`Modifiers`.

### Other packs

There is no support for carrying layouts over from other packs.

### The demo page and the README

A feature adds its own demo page where it changes what a person sees, and its entry in the
README's public surface.

### Workflows and decision records

Nothing under `.github/` is changed by this work. If the check turns out to need a workflow
change, such as another entry in the test matrix, everything else is built and the workflow part
is filed as a separate request for the maintainer.

A decision that is durable, architectural and non-obvious is recorded under `docs/adr/` as well as
in `decisions.md`.
