# ADR 0076 — The toolbar dropdown's rules are one stylesheet, linked after the first dropdown

**Status:** accepted

## Decision

The rules a toolbar dropdown needs and no daisyUI component class or documented Tailwind utility
carries are one stylesheet the package ships, `mvp_forms/static/mvp_forms/toolbar-dropdown.css`:
anchoring the popover panel to its button, turning it into a sheet across the foot of the screen
below daisyUI's `sm` width, the sheet's `::backdrop`, and keeping the button's text on one line.

- Every class it defines begins `mvp-toolbar-dropdown`.
- It names no colour of its own. Each colour is a daisyUI theme variable.
- It styles the dropdown's own parts and restyles no daisyUI component.
- The first dropdown a page render draws writes the link straight after itself, and a later dropdown
  in the same render writes none. A page with no dropdown gets no link. The mark that the link has
  been written is kept at the bottom scope of the render context, so it holds across the templates
  a page renders, including a Cotton component's own.
- The rule that lets an open Tom Select list out of the panel's scrolling body is a rule about Tom
  Select, so it sits in `tomselect.css` with the rules for a modal box and a table's scroller.

A developer adds no stylesheet and no script to a page that draws a dropdown.

## Why

Article XIV allows one stylesheet for the package's own interactive layout objects and components,
for what daisyUI and Tailwind cannot express, linked after the first control it styles and on no
page without one. The popover, anchored to its button and turned into a sheet on a phone, needs
properties no prebuilt stylesheet carries. The first version of the dropdown wrote these rules
inside every dropdown, so a row of ten buttons carried ten copies.

Linking from the template means a page needs nothing added, whether the dropdown comes from a layout
or from the component. A browser fetches the file once.

## Revisit if

daisyUI ships a popover or dropdown component that anchors to its button and becomes a sheet on a
narrow screen, or Tailwind documents utilities for anchor positioning.
