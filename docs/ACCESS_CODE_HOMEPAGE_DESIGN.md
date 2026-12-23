# HeadTilt — Access-Code Homepage Design

## Status
Approved visual direction for Page A (access-code entry). This is a responsive static HTML/CSS visual prototype; server-side code validation is not connected.

## Brand-name scope
- The Page A wordmark is **HeadTilt.**
- Main headline: **Every HeadTilt tells a story.**
- Keep the existing Page A composition and all other copy and visual details unchanged.
- This decision applies to Page A only. It does not rename the repository, questionnaire, scoring documents, or future report architecture.

## Visual reference
Use the user's supplied BONDIR stationery reference as the art-direction source:
- Deep chocolate-brown textile / paper background.
- Large tactile kraft envelope as the central focal object.
- Warm cream serif headline.
- A dog's paw entering from the lower-left edge and resting over the envelope.
- Muted rust-brown button, cream code field, subtle brass-like warmth.
- Quiet editorial spacing and restrained navigation.

## Page A copy
- Wordmark: **HeadTilt.**
- Main headline: **Every HeadTilt tells a story.**
- Field label: **YOUR ACCESS CODE**
- Placeholder: **Enter your code...**
- Primary action: **UNLOCK YOUR ASSESSMENT →**
- Helper text: **Purchased on Etsy? Your unique access code is included with your order.**
- Footer wordmark: **HeadTilt.**
- Footer tagline: **A LITTLE DISCOVERY, A LOT OF WAGGING.**

Only the brand wordmark and main headline use HeadTilt; the remaining copy and layout are unchanged.

## Responsive behaviour
- Single-file HTML/CSS with no build step or external frontend dependency.
- Responsive viewport and mobile breakpoint included.
- Can be opened directly as a static HTML page on desktop and mobile browsers.
- A root-level `index.html` mirrors the design file for GitHub Pages hosting.

## User journey
1. Customer purchases the assessment on Etsy.
2. Customer receives a unique access code.
3. Customer enters the code on Page A before starting the assessment.
4. The server validates the code.
5. A valid code creates or restores the customer's assessment record and unlocks the full questionnaire.
6. The customer completes the questionnaire and receives the full report directly, with no second payment or second unlock step.

## Behaviour and security requirements for implementation
- Validation must happen server-side. Do not hardcode valid codes in frontend source.
- Invalid codes must show a clear, non-destructive error and must not create an assessment entitlement.
- A redeemed code should restore the same assessment/report rather than consume a second entitlement.
- Save progress so a customer can resume after closing or refreshing the browser.
- After completion, show the full report directly.
- This static prototype's button is intentionally not connected to a backend and must not be presented as a working validator.

## Files
- Browser entry point: `index.html`
- Design prototype: `design/access-code-homepage.html`
- This specification: `docs/ACCESS_CODE_HOMEPAGE_DESIGN.md`
