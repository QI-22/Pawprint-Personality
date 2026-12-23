# Pawprint Personality — Page A: Access-Code Entry

## Status
Approved visual direction and responsive static HTML/CSS prototype. This is a visual prototype only; access-code validation is not connected to a backend.

## Art direction
The user's BONDIR stationery reference is the visual source:
- Deep chocolate-brown textile background with subtle tactile texture.
- A large kraft-paper envelope as the central focal point.
- Warm cream serif typography for the campaign line.
- A dog's paw entering from the lower-left edge and resting on the envelope.
- Muted rust-brown primary button, cream access-code field, and restrained brass-like accents.
- Quiet editorial spacing and minimal navigation.

The intended feeling is a personal invitation letter for the customer's dog: warm, thoughtful, tactile, and premium rather than a generic quiz login screen.

## Page A copy
- Wordmark: **pawprint.**
- Main campaign line: **Every pawprint tells a story.**
- Access field label: **YOUR ACCESS CODE**
- Placeholder: **Enter your code...**
- Primary action: **UNLOCK YOUR ASSESSMENT →**
- Helper text: **Purchased on Etsy? Your unique access code is included with your order.**
- Footer wordmark: **pawprint.**
- Footer tagline: **A LITTLE DISCOVERY, A LOT OF WAGGING.**

## Layout
1. Slim header with Pawprint wordmark and restrained About / FAQ navigation.
2. Dark textile-like page background.
3. Centered envelope with the campaign line, paw-print divider, access-code field, and primary action.
4. Dog paw overlapping the lower-left edge of the envelope.
5. Small brand footer and tagline.

## Responsive behaviour
- Single-file HTML/CSS with no build step or external frontend dependency.
- Responsive viewport and mobile breakpoint included.
- Can be opened directly as a static HTML page on desktop and mobile browsers.
- Root-level `index.html` mirrors `design/access-code-homepage.html` for GitHub Pages hosting.

## Customer journey
1. Customer purchases the assessment on Etsy.
2. Customer receives a unique access code.
3. Customer enters the code on Page A before starting the assessment.
4. The server validates the code.
5. A valid code creates or restores the customer's assessment record and unlocks the full questionnaire.
6. The customer completes the questionnaire and receives the full report directly, with no second payment or second unlock step.

## Behaviour and security requirements
- Validation must happen server-side. Do not hardcode valid codes in frontend source.
- Invalid codes must show a clear, non-destructive error and must not create an assessment entitlement.
- A redeemed code should restore the same assessment/report rather than consume a second entitlement.
- Save progress so a customer can resume after closing or refreshing the browser.
- After completion, show the full report directly.
- The prototype button is intentionally not connected to a backend and must not be presented as a working validator.

## Related design direction
The final dog-personality report will use a matching tactile archive / kraft-folder presentation. The folder-and-paper format is reserved for the dog's profile and characteristic summary; it is not part of the Page A access-code interaction.

## Files
- Browser entry point: `index.html`
- Design prototype: `design/access-code-homepage.html`
- This specification: `docs/ACCESS_CODE_HOMEPAGE_DESIGN.md`
