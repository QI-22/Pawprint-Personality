# Page A — Access Code Entry (Reference-Matched Version)

## Visual source
This page uses a crop of the user's uploaded BONDIR stationery reference (the lower envelope-and-paw composition) as its actual photographic background, rather than recreating the envelope with CSS gradients or geometric shapes.

Asset: `assets/pawprint-envelope-photo.b64`  
Source crop: lower panel of the supplied 800 × 1000 reference image, resized to 640 × 376 and JPEG-compressed for web delivery. The photo is loaded by the page and displayed behind live HTML text and form controls.

## Composition
- Dark chocolate textile background surrounding the photographic panel.
- Original kraft envelope, folded paper, textile grain, natural shadows and dog's paw are retained from the reference image.
- A parchment-coloured HTML panel covers the original printed message area on the insert and carries the Pawprint campaign copy.
- A small dark kraft label covers the original envelope wordmark and carries the Pawprint brand.
- Responsive sizing preserves the source image's 640:376 aspect ratio.

## Page copy
- Campaign line: **Every pawprint tells a story.**
- Supporting line: **Discover the little habits, hidden quirks and unique traits that make your dog wonderfully them.**
- Field label / placeholder: **YOUR ACCESS CODE**
- Action: **UNLOCK →**
- Helper: **Your Etsy purchase includes a unique access code.**
- Footer: **PERSONALITY, SEALED WITH LOVE**

## Customer flow
Etsy purchase → receive unique code → enter code here → server validates code → start full questionnaire → complete report is shown without another payment or unlock.

## Implementation status
This is a static visual prototype. The input is live and responsive, but the submit handler is a placeholder; secure server-side code validation, entitlement creation, progress recovery and report restoration are not connected yet. Never hardcode redeemable codes in frontend source.

## Files
- `index.html`: GitHub Pages entry point.
- `design/access-code-homepage.html`: same standalone prototype.
- `assets/pawprint-envelope-photo.b64`: cropped photographic reference asset encoded as base64 text for static hosting.
