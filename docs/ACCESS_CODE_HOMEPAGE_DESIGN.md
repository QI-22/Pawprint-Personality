# Page A — Access-code landing page

## Approved visual direction

The Page A reference is the lower envelope photograph supplied by the user: a warm brown envelope on dark woven fabric, with a puppy paw resting on the lower-left edge. The page uses the same tactile stationery mood as the BONDIR reference, adapted to Pawprint Personality.

## Approved copy

- Campaign headline: **Every pawprint tells a story.**
- Supporting line: **Discover the little things that make your dog wonderfully unique.**
- Field label: **YOUR ACCESS CODE**
- Input placeholder: **Enter your code...**
- Primary action: **UNLOCK YOUR ASSESSMENT**
- Helper: **Your unique code is included with your Etsy purchase.**

## Files

- `index.html` — root entry page.
- `design/access-code-homepage.html` — standalone editable prototype.
- `assets/pawprint-envelope-photo.b64` — photographic envelope-and-paw visual asset (base64-encoded JPEG).

## Implementation rules

- The envelope, fabric texture, paw and stationery appearance must come from image assets.
- Do not recreate photographic texture, envelope folds, paper grain, shadows or the paw with CSS gradients, pseudo-elements, SVG drawings or CSS effects.
- HTML owns all copy, form labels, input controls, buttons and status messages, so these remain editable.
- CSS is limited to page layout, positioning, responsive sizing, typography and accessible focus states. It is not used to draw the scene.
- The photo asset is loaded from the separate `assets/pawprint-envelope-photo.b64` file and can be replaced independently of the HTML.

## Responsive layout

Desktop keeps the envelope photograph at its original landscape ratio. On narrow screens, the photo is cropped around the envelope and paw and the editable text/form overlays are enlarged for touch input.

## Validation and security

The current submit handler is preview-only. It does not validate, consume or unlock a real access code. Production must call a server-side validation endpoint; valid codes and validation secrets must never be embedded in frontend JavaScript.

The agreed customer flow remains: Etsy purchase → receive one access code → validate before the questionnaire → save and restore progress → show the complete report immediately after the final answer. No second code entry or additional payment is required.

## Fidelity note

The supplied photograph is used as the visual asset rather than being redrawn in CSS. HTML text and controls remain editable. Exact pixel parity can vary with browser fonts and viewport dimensions; the layout preserves the photographic composition and adapts the overlay positions for mobile.
