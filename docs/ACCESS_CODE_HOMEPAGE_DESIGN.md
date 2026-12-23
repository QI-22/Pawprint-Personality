# Page A — Access-code landing page

## Visual reference
The page follows the user's BONDIR stationery reference: a warm brown envelope on dark woven fabric, with a puppy paw resting over the lower-left edge. The scene is supplied by a real photographic asset. The page copy and access form are HTML elements layered over the photo.

## Approved copy
- Headline: **Every pawprint tells a story.**
- Supporting line: **Discover the little things that make your dog wonderfully unique.**
- Field label: **YOUR ACCESS CODE**
- Placeholder: **Enter your code...**
- Button: **UNLOCK YOUR ASSESSMENT**
- Helper: **Your unique code is included with your Etsy purchase.**

## Files
- `index.html` — root entry page.
- `design/access-code-homepage.html` — standalone editable prototype.
- `assets/pawprint-envelope-photo.jpg` — photographic envelope-and-paw scene.

## Implementation rules
- The photo asset supplies the envelope, paper, fabric, paw, folds, texture and shadows.
- Do not draw photographic materials or the paw with CSS gradients, pseudo-elements, SVG drawings or CSS effects.
- HTML owns all text, input, button and status elements; these remain editable.
- CSS is limited to responsive layout, positioning, typography and accessible control states. It does not create the photographic artwork.
- The JPEG is stored in the repository and loaded directly by the HTML; no external image host or runtime base64 fetch is required.

## Responsive behaviour
Desktop preserves the wide photographic composition. Mobile uses a deliberate crop and enlarges the access controls for touch input. Exact pixel parity across every browser and screen is not guaranteed because fonts and viewport ratios vary.

## Validation and security
The current submit handler is preview-only. It does not validate, consume or unlock a real access code. Production must call a server-side validation endpoint; valid codes and secrets must never be embedded in frontend JavaScript.

The agreed flow remains: Etsy purchase → receive one code → validate before the questionnaire → save and restore progress → display the full report immediately after the final answer. No second code entry or additional payment is required.
