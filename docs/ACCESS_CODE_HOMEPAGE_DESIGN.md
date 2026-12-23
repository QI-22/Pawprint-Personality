# Pawprint Personality — Page A: Access-Code Entry

## Visual reference and composition
This page follows the approved Pawprint mockup: a warm cream stationery-style header above a deep chocolate textile-like stage, with a large kraft-brown envelope centered in the composition and a golden dog's paw overlapping its lower-left edge. The envelope has a prominent folded triangular flap, tactile paper grain, subtle edge highlights and a soft cast shadow. The page should feel like a photographed, handcrafted stationery scene rather than a generic dark login screen.

## Approved copy
- Wordmark: **pawprint.**
- Campaign headline: **Every pawprint tells a story.**
- Supporting line: **Discover the little things that make your dog wonderfully unique.**
- Field label: **YOUR ACCESS CODE**
- Placeholder: **Enter your code...**
- Button: **UNLOCK YOUR ASSESSMENT →**
- Helper: **Purchased on Etsy? Your unique access code is included with your order.**
- Footer: **A LITTLE DISCOVERY, A LOT OF WAGGING.**

## Layout
1. Warm cream header strip with Pawprint wordmark and minimal About / FAQ links.
2. Deep chocolate-brown, subtly textured backdrop.
3. Large centered kraft-paper envelope with a folded triangular flap and tactile grain.
4. Campaign headline and short supporting copy printed on the envelope.
5. Cream access-code panel and muted terracotta action button.
6. Golden dog paw overlapping the lower-left edge of the envelope.
7. Small brand footer.

## Responsive behaviour
Single-file HTML/CSS, no build step or external frontend dependency. The layout adapts to narrow mobile screens while preserving the envelope-and-paw composition. Root `index.html` mirrors this prototype for GitHub Pages.

## Customer journey and implementation rules
1. Customer purchases the assessment on Etsy and receives a unique code.
2. Customer enters the code here before starting the assessment.
3. The server validates the code; valid codes create or restore one assessment record.
4. The customer completes the full questionnaire and sees the full report directly, with no second payment or second unlock.
5. Save progress and allow the customer to resume. A redeemed code must restore its existing assessment/report rather than create another entitlement.

## Security
Code validation must be server-side. Never hardcode valid codes in frontend source. Invalid codes must show a clear error. The current button is a visual prototype and is not connected to a validator.

## Related report direction
The final dog profile will use a matching kraft-folder / clipped-paper archive. That folder format belongs to the final personality report, not the access-code page.
