### Changed

- The range input, the image input and the toolbar dropdown write no `style` attribute, so they work under a Content Security Policy that blocks inline styles. The range's proportions are Tailwind classes, the image input's script sets the thumbnail's height and aspect ratio from `data-height` and `data-ratio`, and a toolbar dropdown's panel is anchored to the button that opens it through the popover's implicit anchor. A browser without anchor positioning draws the panel unanchored, as it did before.
