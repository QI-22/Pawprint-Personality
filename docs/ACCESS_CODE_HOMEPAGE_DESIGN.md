# HeadTilt — Access-Code Homepage Design

## Status
Approved visual direction for Page A (access-code entry). This is a static HTML/CSS visual prototype; server-side code validation is not connected.

## Brand-name scope
- The Page A wordmark is **HeadTilt**.
- Keep the existing Page A composition and copy otherwise unchanged.
- This decision applies to Page A only. It does not rename the repository, scoring documents, questionnaire, or report brand architecture.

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
- Main headline: **Every pawprint tells a story.**
- Field label: **YOUR ACCESS CODE**
- Placeholder: **Enter your code...**
- Primary action: **UNLOCK YOUR ASSESSMENT →**
- Helper text: **Purchased on Etsy? Your unique access code is included with your order.**
- Footer wordmark: **HeadTilt.**
- Footer tagline: **A LITTLE DISCOVERY, A LOT OF WAGGING.**

The headline intentionally retains the word “pawprint”; only the brand wordmark changes from Pawprint to HeadTilt.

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
- Prototype: `design/access-code-homepage.html`
- This specification: `docs/ACCESS_CODE_HOMEPAGE_DESIGN.md`
