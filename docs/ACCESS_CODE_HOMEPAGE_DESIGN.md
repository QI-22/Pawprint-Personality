# Page A — Editable HTML / SVG version

## Implementation
Page A is now built from editable HTML, CSS and inline SVG. It does not use a screenshot, flattened background image, raster page mockup, or external image asset.

## Editable elements
- Kraft envelope: CSS layers and independent flap elements.
- Insert letter: HTML container, border and paper gradients.
- Paper / fabric appearance: CSS gradients, repeating texture and a small SVG turbulence filter.
- Binder clip: inline vector SVG.
- Puppy paw: separate inline vector SVG with editable paths, gradients, nails, highlights and fur strokes.
- Campaign headline, description, access-code field, button and helper text: native HTML elements.

## Visual direction
Warm vintage stationery, walnut-brown envelope, parchment paper, muted brass details and a golden puppy paw. The page retains the original concept while using scalable vector artwork and editable layout elements.

## Responsive behaviour
The scene scales proportionally and the form remains a real keyboard-accessible HTML form on desktop and mobile.

## Customer flow
Etsy purchase → receive code → enter code on Page A → secure server-side validation → start the full assessment → reveal the complete report without a second payment.

## Integration status
The current submit handler is a visual prototype placeholder. Connect it to the secure server-side entitlement validation endpoint before production. Do not put valid access codes in frontend JavaScript.
