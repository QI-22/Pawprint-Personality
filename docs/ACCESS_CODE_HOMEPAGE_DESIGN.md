# Page A — Access-code landing page

## Approved visual reference

The approved visual target is the **left-hand page** in the Pawprint stationery mockup: a warm cream header above a dark walnut woven-fabric scene, a large brown envelope, a centered cream headline, the access-code field and terracotta action button on the envelope, a golden puppy paw entering from the lower-left corner, and a small Pawprint signature near the bottom.

The page copy is:
- Headline: **Every pawprint tells a story.**
- Field label: **YOUR ACCESS CODE**
- Input placeholder: **Enter your code...**
- Primary action: **UNLOCK YOUR ASSESSMENT**
- Helper: **Your unique code is included with your Etsy purchase.**
- Brand line: **A little discovery, a lot of wagging.**

## Source files

- `index.html` — current root landing page.
- `design/access-code-homepage.html` — standalone editable design prototype. It intentionally mirrors the root page so the design can be opened independently.

## Implementation

The page is composed from editable HTML, CSS and inline SVG. It is not a flattened screenshot.

### Editable elements

- Header, Pawprint wordmark and navigation: HTML and inline SVG.
- Dark woven-fabric background: layered CSS gradients and SVG turbulence texture.
- Envelope body and folded flap: CSS gradients, layers, shadows and clip-path geometry.
- Main campaign headline, access-code label, input, action button and helper message: native HTML.
- Puppy paw: inline SVG paths, gradients, fur strokes and shadow.
- Bottom Pawprint signature and footer: HTML and inline SVG.
- Responsive layout: CSS breakpoints for desktop, tablet and narrow mobile screens.

## Responsive behaviour

The envelope scene scales with the viewport. The access-code form remains a real, keyboard-accessible HTML form. The page includes visible focus styling, a screen-reader label, a live status message and reduced-motion support.

## Interaction and security status

The submit handler is **preview-only**. It does not validate, consume, or unlock a real access code. Before production, connect the form to a server-side entitlement-validation endpoint. Never store valid codes or validation secrets in frontend JavaScript.

The production flow remains:

Etsy purchase → receive code → enter code on Page A → server validates or restores the existing assessment → start/resume questionnaire → full report appears after completion without a second payment or second code entry.

## Visual fidelity note

The HTML/CSS/SVG implementation is designed to closely reproduce the approved mockup while keeping text, layout, shapes and controls editable. Exact pixel parity cannot be guaranteed across all browsers, operating systems, font installations and viewport sizes. The puppy paw is editable vector artwork rather than a photograph; this preserves scalability and editability but is not a literal photographic cutout.
